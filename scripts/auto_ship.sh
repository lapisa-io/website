#!/usr/bin/env bash
# auto_ship.sh — Mechanical end-to-end ship pipeline for lapisa-io/website:
#   1. Enforce clean main == origin/main, empty index, rebuild mirrors, verify AX surface,
#      and ensure all changed/regenerated files are explicitly listed in <paths...>
#   2. Automated dual external review (tools/auto_review_gate.py from core repo; fail-closed)
#   3. Create branch from main, commit explicit files, push, open PR
#   4. Wait for verify + Cloudflare Pages checks, verify 0 review objections -> pinned squash merge
#   5. Verify live production URLs on https://lapisa.io/
#
# Usage:
#   bash scripts/auto_ship.sh "<branch-slug>" "<commit/PR title>" <paths...>
set -euo pipefail
cd "$(dirname "$0")/.."

SLUG="${1:?usage: auto_ship.sh <branch-slug> \"<title>\" <paths...>}"
TITLE="${2:?usage: auto_ship.sh <branch-slug> \"<title>\" <paths...>}"
shift 2
if [ "$#" -eq 0 ]; then
  echo "auto_ship: explicit file paths are required" >&2
  exit 2
fi
PATHS=("$@")

SITE_ROOT="${PWD}"
CORE_REPO="${LAPISA_CORE_REPO:-${HOME}/projects/depintel}"
REVIEW_MODE="${REVIEW_MODE:-dual}"
if [ ! -f "${CORE_REPO}/tools/auto_review_gate.py" ]; then
  echo "auto_ship: set LAPISA_CORE_REPO to the Lapisa core repo containing tools/auto_review_gate.py (got: ${CORE_REPO})" >&2
  exit 1
fi

echo "== [1/5] Verify clean main, rebuild Markdown mirrors & verify AX surface"
CUR_BRANCH="$(git branch --show-current)"
if [ "${CUR_BRANCH}" != "main" ]; then
  echo "auto_ship: must start from local main branch (current: ${CUR_BRANCH:-DETACHED})" >&2
  exit 1
fi
if ! git diff --cached --quiet; then
  echo "auto_ship: git staging index is non-empty; unstage first so only reviewed paths ship" >&2
  exit 1
fi
git fetch origin main --quiet
if [ "$(git rev-parse HEAD)" != "$(git rev-parse origin/main)" ]; then
  echo "auto_ship: local main ($(git rev-parse --short HEAD)) != origin/main ($(git rev-parse --short origin/main)); sync first" >&2
  exit 1
fi

python3 scripts/build_md_mirrors.py
python3 scripts/verify_ax_surface.py

# Ensure every dirty/untracked file (including regenerated .md mirrors) is in PATHS
PRE_REVIEW_HASH="$(python3 - "${PATHS[@]}" <<'PY'
import hashlib, subprocess, sys
from pathlib import Path
allowed = set(sys.argv[1:])
raw = subprocess.run(["git", "status", "--porcelain=v1", "-z", "-uall"], capture_output=True, check=True).stdout
dirty = set()
for entry in raw.split(b"\0"):
    if not entry:
        continue
    dirty.add(entry[3:].decode("utf-8", errors="surrogateescape"))
unlisted = sorted(dirty - allowed)
if unlisted:
    sys.exit(f"auto_ship: working tree has unlisted changes (include rebuilt mirrors in <paths...>): {unlisted}")
if not dirty:
    sys.exit("auto_ship: no changes to ship")
h = hashlib.sha256()
for rel in sorted(allowed):
    p = Path(rel)
    h.update(rel.encode("utf-8") + b"\0" + (p.read_bytes() if p.is_file() else b"DELETED") + b"\0")
print(h.hexdigest())
PY
)"

echo "== [2/5] Automated external review gate (mode=${REVIEW_MODE})"
(cd "${CORE_REPO}" && uv run python tools/auto_review_gate.py --mode "${REVIEW_MODE}" --repo "${SITE_ROOT}" -- "${PATHS[@]}")

POST_REVIEW_HASH="$(python3 - "${PATHS[@]}" <<'PY'
import hashlib, sys
from pathlib import Path
h = hashlib.sha256()
for rel in sorted(set(sys.argv[1:])):
    p = Path(rel)
    h.update(rel.encode("utf-8") + b"\0" + (p.read_bytes() if p.is_file() else b"DELETED") + b"\0")
print(h.hexdigest())
PY
)"
if [ "${PRE_REVIEW_HASH}" != "${POST_REVIEW_HASH}" ]; then
  echo "AUTO_SHIP HALTED: files changed during review (${PRE_REVIEW_HASH} != ${POST_REVIEW_HASH})" >&2
  exit 1
fi

echo "== [3/5] Branch, commit explicit files, push & open PR"
git checkout -b "${SLUG}"
git add -- "${PATHS[@]}"
git commit -m "${TITLE}" -- "${PATHS[@]}"
HEAD_SHA="$(git rev-parse HEAD)"
git push -u origin HEAD
PR_URL="$(gh pr create --title "${TITLE}" --body "Automated ship via \`scripts/auto_ship.sh\` (verify_ax_surface PASS + external review mode=${REVIEW_MODE} APPROVED).")"
PR_NUM="${PR_URL##*/}"
echo "Opened PR #${PR_NUM}: ${PR_URL} (head=${HEAD_SHA:0:7})"

echo "== [4/5] Wait for CI checks (verify + Cloudflare Pages) & inspect reviews/comments"
FOUND_CHECKS=0
for _ in $(seq 1 30); do
  HAS_BOTH="$(gh pr checks "${PR_NUM}" --json name --jq '(([.[].name] | index("verify")) != null) and (([.[].name] | index("Cloudflare Pages")) != null)' 2>/dev/null || echo false)"
  if [ "${HAS_BOTH}" = "true" ]; then
    FOUND_CHECKS=1
    break
  fi
  sleep 2
done
if [ "${FOUND_CHECKS}" -ne 1 ]; then
  echo "AUTO_SHIP HALTED: required checks (verify, Cloudflare Pages) did not register on PR #${PR_NUM}" >&2
  exit 1
fi
gh pr checks "${PR_NUM}" --watch

REVIEWS="$(gh api "repos/lapisa-io/website/pulls/${PR_NUM}/reviews" --jq '[.[] | select(.state != "APPROVED")] | length')"
INLINE="$(gh api "repos/lapisa-io/website/pulls/${PR_NUM}/comments" --jq 'length')"
NON_BOT_COMMENTS="$(gh api "repos/lapisa-io/website/issues/${PR_NUM}/comments" --jq '[.[] | select(.user.login != "cloudflare-workers-and-pages[bot]")] | length')"
if [ "${REVIEWS}" != "0" ] || [ "${INLINE}" != "0" ] || [ "${NON_BOT_COMMENTS}" != "0" ]; then
  echo "AUTO_SHIP HALTED: PR #${PR_NUM} has human/bot review comments to triage (reviews=${REVIEWS}, inline=${INLINE}, comments=${NON_BOT_COMMENTS})" >&2
  exit 2
fi
gh pr merge "${PR_NUM}" --squash --delete-branch --match-head-commit "${HEAD_SHA}"
git checkout main
git pull --ff-only

echo "== [5/5] Wait for Cloudflare Pages & verify live production URLs"
sleep 15
python3 - <<'PY'
import urllib.request
for url in (
    "https://lapisa.io/",
    "https://lapisa.io/review",
    "https://lapisa.io/benchmark",
    "https://lapisa.io/benchmark.md",
    "https://lapisa.io/docs.md",
    "https://lapisa.io/llms-full.txt",
):
    req = urllib.request.Request(url, headers={"User-Agent": "Lapisa-Website-E2E/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        body = r.read()
        if r.status != 200 or len(body) <= 200:
            raise SystemExit(f"bad response on {url}: HTTP {r.status} len={len(body)}")
        print(f"  [PASS] {url} HTTP {r.status}")
print("WEBSITE_AUTO_SHIP: COMPLETE")
PY

---
title: "Lapisa Setup & Diagnostics Guide for Coding Agents"
canonical: "https://lapisa.io/onboarding"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

# Lapisa Setup & Diagnostics Guide

Runbook for verifying local repository compatibility, guiding a human engineer to install the live **Lapisa Review** (Dependency PR Review) GitHub App, interpreting verdicts (`safe`, `caution`, `breaking`, `unknown`), and registering Early Access interest for **Lapisa Archive**, **Lapisa API**, or **Lapisa Private Memory**.

Hosted PR reviews are purely static: Lapisa never executes repository code or package installers (`pip install`, `npm install`, `go build`), and other CI check outcomes are never verdict inputs.

## Step 1: Local Repository Check (Read-Only, Run First)

Do **not** crawl `lapisa.io` before checking local manifests and lockfiles:

```bash
ls -la pyproject.toml requirements*.txt uv.lock poetry.lock pixi.lock \
  package.json package-lock.json yarn.lock pnpm-lock.yaml bun.lock \
  go.mod go.work 2>/dev/null
```

- **Supported today:**
  - **Python:** `pyproject.toml`, `requirements*.txt` (`-r`/`-c`), `uv.lock`, `poetry.lock`, `pixi.lock`.
  - **JavaScript / TypeScript:** `package.json`, `package-lock.json` (v1–v3), `yarn.lock` (v1 & Berry), `pnpm-lock.yaml` (v6/v9/v10), `bun.lock`, partial npm workspaces.
  - **Go:** `go.mod`, partial `go.work` (with `go.sum` `h1:` verification).
- **Flag named gaps upfront:**
  - **Unsupported ecosystems today:** Rust, Java (Maven/Gradle), Ruby, PHP, Terraform, Helm, Dockerfiles/Compose, GitHub Actions workflows.
  - **Known file/monorepo gaps:** Python `Pipfile`/`setup.py`/`setup.cfg`/standalone `pdm.lock`; standalone `yarn.lock`, `pnpm-lock.yaml`, or `go.sum`-only PRs; dynamic `__getattr__`/C-extensions/dynamic CJS blobs; complex monorepos with custom cross-workspace resolvers (fail closed to `unknown` or `caution`).

## Step 2: Human GitHub App Installation

**Never ask the user to paste GitHub tokens, PATs, or passwords into chat.** If a user accidentally pastes a token or secret in chat, instruct them to revoke and rotate it immediately. Hand off installation to the engineer:

1. Open `https://github.com/apps/lapisa-io/installations/new` and choose **Only select repositories** for the target repos (zero commits, no config files required).
2. Sign into the zero-JS Dashboard at `https://app.lapisa.io/dashboard` (GitHub App user-to-server OAuth — zero classic `repo` or `admin:org` scopes).
3. Exact **7 GitHub App permissions** (`https://lapisa.io/security.md`):
   - Repository: `contents: read`, `checks: write`, `pull_requests: write`, `issues: write`, `metadata: read`
   - Organization: `members: read` (live RBAC check only; never stored in PostgreSQL)
   - Account: `emails: read` (verified primary email for welcome note, quota requests, account mapping)
4. **Zero-source-upload Mode B (Public Preview):** If repository policy prohibits hosted source read access, use the open-source GitHub Action `https://github.com/lapisa-io/lapisa-action` (reusable workflow pinned to commit SHA `098cbff9d37fc0fdf120baf1dc2339ee46dd1621`, zero third-party pip dependencies via Python 3.12+ stdlib `lapisa-extract`). Source files never leave the GitHub Actions runner; only a reviewable `usage-face-v1.json` manifest is submitted to `oracle.lapisa.io` via short-lived GitHub OIDC JWTs. Note: fork PRs cannot mint GitHub OIDC tokens (never use `pull_request_target` with untrusted checkout). See `https://lapisa.io/security#zero-egress`.

## Step 3: Verify Live PR Review

1. Confirm the repository is **enabled** in `https://app.lapisa.io/dashboard` and check defaults: Check Run mode (`advisory` vs `strict`), comment policy (`all`, `non_safe_only`, `check_only`), and monitored PR authors (bots + humans, or bots only).
2. Open or pick an open dependency PR (Dependabot, Renovate, or human dependency bump). Discovery runs automatically (~15s webhook, ~150s polling fallback).
3. To trigger on demand on an open dependency PR, comment `@lapisa-io review` on the PR or click **Review now** in `https://app.lapisa.io/dashboard`.

## Step 4: Verdict Meanings & Troubleshooting

- **`safe`** — No static surface incompatibility intersects repository call sites within completed checks. Does not replace runtime tests.
- **`caution`** — Specific compatibility finding, transitive signature mismatch, upstream release signal, or narrow boundary needs review.
- **`breaking`** — Repository call sites directly intersect a removed export, incompatible signature, or broken release window (cites exact paths/symbols). Close or fix before merging.
- **`unknown`** — Static visibility or resolution facts are incomplete; Lapisa explicitly abstains. Review as usual.

**Troubleshooting:**
- **Check Run ran, no comment:** Policy is `check_only`, or `non_safe_only` on a `safe` verdict.
- **No Check Run:** Verify repo is enabled, manifest is supported, PR author is monitored, and PR stayed open past discovery. Other CI checks never alter Lapisa's static verdict.
- **Public Beta quota:** Free up to **20 dependency-PR reviews/day** per installation (resets `00:00 UTC`; non-dependency PRs do not count). Org admins can click **Request higher quota** in `https://app.lapisa.io/dashboard` or email `hello@lapisa.io`.

## Step 5: Early Access Submission (Archive, API & Private Memory)

Public endpoints for **Lapisa Archive** (Versioned Interface Archive), **Lapisa API** (Compatibility API & MCP at `api.lapisa.io`), and **Lapisa Private Memory** (Self-Hosted / On-Prem) are **not publicly live yet** — never invent `api.lapisa.io` routes.

Submit Early Access interest programmatically (`202 Accepted` + confirmation from `hello@lapisa.io`):

```http
POST https://lapisa.io/interest
Content-Type: application/json

{
  "layer": "api",
  "email": "user@company.com",
  "use_case": "Pre-upgrade compatibility check for Python/TS/Go deps",
  "source": "agent"
}
```

Allowed `layer`: `archive`, `api`, `private_memory`, `all`. Allowed `source`: `web`, `agent`, `cli`, `docs`. Max body: `16384` bytes. Index: `https://lapisa.io/llms.txt` · Benchmark & receipts: `https://lapisa.io/benchmark.md` · Support pre-diagnosis: `https://lapisa.io/support/agent.md`.

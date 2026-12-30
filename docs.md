---
title: "Technical Reference — Lapisa Docs"
description: "Supported Python, JavaScript/TypeScript, and Go manifests, GitHub App and Dashboard settings, troubleshooting FAQ, and coding agent schemas for Lapisa."
canonical: "https://lapisa.io/docs"
source_html: "docs.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Docs · Developers

# Technical reference.

Supported manifests, Dashboard and Check Run options, troubleshooting steps, and machine-readable schemas for coding agents. Looking for a fast setup? Start with the [Quickstart](https://lapisa.io/onboarding).

Sections: [Ecosystems](https://lapisa.io/docs#ecosystems) · [Configuration](https://lapisa.io/docs#configuration) · [Troubleshooting](https://lapisa.io/docs#troubleshooting) · [For Coding Agents](https://lapisa.io/docs#agents) · [Out of Scope](https://lapisa.io/docs#out-of-scope)

01 · Ecosystems & manifests

## Supported ecosystems and manifests.

Lapisa inspects manifests, lockfiles, public registry artifacts, and repository call sites statically. It never runs installers, compilers, or test suites, and other CI check outcomes are never verdict inputs.

| Ecosystem | Supported files | Static checks |
| --- | --- | --- |
| Python | `pyproject.toml` (PEP 621, Poetry, PDM, Flit), `requirements*.txt` (including `-r`/`-c` includes with fail-closed checks), `uv.lock`, `poetry.lock`, `pixi.lock` | PyPI wheels and sdists, Python AST exported symbol diffs, repository call-site scanning, and OSV advisory checks. |
| JavaScript / TypeScript | `package.json`, `package-lock.json` (v1, v2, v3, including lockfile-only PRs), `yarn.lock` (Classic v1 and Berry), `pnpm-lock.yaml` (v6, v9, v10 including multi-doc YAML), `bun.lock`, partial npm workspaces | `npm` tarballs, ESM and CJS entrypoints, `package.json` `exports` subpaths, `.d.ts` declarations, and repository call-site scanning. |
| Go | `go.mod`, partial `go.work` with `go.sum` verification context | Go module proxy archives, cross-build-tag AST exported surface diffs, `go/types` signature and struct-field compatibility checks, and `go.sum` `h1:` checksum verification. |

02 · Configuration

## Dashboard and PR settings.

Manage organization and per-repository defaults in [app.lapisa.io](https://app.lapisa.io/dashboard) using GitHub App user-to-server OAuth. See [Security & Privacy](https://lapisa.io/security#permissions) for the exact 7 GitHub App permissions and 3 webhook events.

[Open Dashboard](https://app.lapisa.io/dashboard)

- **Check Run modes (advisory vs. strict):** In `advisory` mode, only `Breaking` verdicts fail the `Lapisa` Check Run. In `strict` mode, any non-safe verdict (`Caution`, `Unknown`, `Breaking`) fails it. **Note on branch protection:** Lapisa only posts a Check Run on reviewed dependency PRs, not on regular code PRs, paused repositories, or PRs skipped due to daily quota.
- **Comment policies:** Choose `all` (post on every reviewed PR), `non_safe_only` (post only on `Caution`, `Unknown`, or `Breaking`), or `check_only` (Check Run only, no PR comment). Sticky comments update in place so threads stay uncluttered.
- **Triggers & @lapisa-io review:** New dependency PRs are picked up automatically (~15 seconds via webhook, with a ~150-second polling fallback). On any open dependency PR in an enabled repository, comment `@lapisa-io review` or click **Review now** in [app.lapisa.io](https://app.lapisa.io/dashboard).
- **Monitored PR authors & custom bots:** Review dependency PRs from both bots and human contributors, or restrict to dependency bots only (Dependabot, Renovate, Mend Bolt, Snyk, plus custom self-hosted bot logins registered per organization).
- **Daily Public Beta quota:** Free during Public Beta (up to **20 dependency-PR reviews/day** per installation, resets `00:00 UTC`; need higher limits? request in [app.lapisa.io](https://app.lapisa.io/dashboard) or email [hello@lapisa.io](mailto:hello@lapisa.io)). Planned free for open-source projects.
- **AI boundary:** Core API-diff and call-site intersection are deterministic static analysis. Optional auxiliary calls run on enterprise cloud AI (**Google Cloud Vertex AI** and **Microsoft Azure OpenAI**) under zero-training governance and receive public package release notes, package API-diff findings, and matched repository symbol/call-site context (never a full source archive; avoid hardcoding secrets on source call lines). Full details in [Security & Privacy](https://lapisa.io/security#isolation).
- **Zero-source-upload Mode B (Public Preview):** For repositories whose policy prohibits hosted source read access, the open-source [`lapisa-io/lapisa-action`](https://github.com/lapisa-io/lapisa-action) reusable workflow (pinned to commit SHA `2a72c0e78a55f67c31fb3862f82f5186bb92773a`, zero third-party pip dependencies via Python 3.12+ stdlib `lapisa-extract`) keeps repository source files inside your GitHub Actions runner and submits only a reviewable `usage-face-v1.json` manifest to `oracle.lapisa.io` via short-lived GitHub OIDC JWTs. Fork PRs cannot mint GitHub OIDC tokens (never use `pull_request_target` with an untrusted checkout). See the workflow snippet in [Security & Privacy](https://lapisa.io/security#zero-egress).

**Optional minimal .github/dependabot.yml**

Dependabot or Renovate is never required. If you want automated dependency PRs later, copy the relevant ecosystem blocks below or use the pre-filled link inside [app.lapisa.io](https://app.lapisa.io/dashboard) (Lapisa never commits to your repository):

```yaml
version: 2
updates:
  # Python
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"

  # JavaScript / TypeScript
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"

  # Go
  - package-ecosystem: "gomod"
    directory: "/"
    schedule:
      interval: "weekly"
```

03 · Troubleshooting

## Why didn't Lapisa comment?

If an enabled repository has no comment on a dependency pull request, check these four items in order.

### Why is there no PR comment even though the Lapisa Check Run ran?

Check the pull request's *Checks* tab first. If the repository comment policy is set to `check_only`, or `non_safe_only` when the verdict is `Safe`, Lapisa posts the `Lapisa` Check Run without posting a PR comment.

### Why did Lapisa skip a PR from our custom bot or contributor?

Open [app.lapisa.io](https://app.lapisa.io/dashboard) to confirm the repository is enabled (not paused) and that the PR author (such as a self-hosted Renovate bot or human contributor) is included in your monitored PR authors setting.

### Which manifest and lockfile changes trigger a review?

Confirm the PR diff updates `pyproject.toml`, `requirements*.txt`, `uv.lock`, `poetry.lock`, `pixi.lock`, `package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `bun.lock`, `go.mod`, or `go.work`. Unsupported ecosystems and hash-only lockfile updates are skipped silently.

### Why did an already-merged PR or a busy day not receive a verdict?

Pull requests merged or closed before the ~15-second webhook (~150-second polling fallback) finishes do not receive retroactive comments. Public Beta installations include up to **20 dependency-PR reviews/day** (resets `00:00 UTC`; need higher limits? just ask). Check remaining quota and skipped PR logs in [app.lapisa.io](https://app.lapisa.io/dashboard), comment `@lapisa-io review` on an open dependency PR, or email [hello@lapisa.io](mailto:hello@lapisa.io).

04 · For Coding Agents & CLI

## Reading verdicts and machine-readable docs.

Lapisa Review (Dependency PR Review) is live today with machine-readable public review pages, sticky PR comments (`lapisa-pr/v1`), and GitHub Check Runs. Lapisa Archive, Lapisa API & MCP (`api.lapisa.io`), and Lapisa Private Memory are in Early Access and do not have public endpoints yet.

- **Public review HTML:** `https://app.lapisa.io/reviews/<review_id>` renders the browser review detail page for public repositories with no login required.
- **Public review .md:** `https://app.lapisa.io/reviews/<review_id>.md` (or `Accept: text/markdown`) returns clean Markdown with YAML frontmatter and full structured findings (up to 2,000 chars per detail, with an explicit `truncated` boolean).
- **Public review .json:** `https://app.lapisa.io/reviews/<review_id>.json` (or `Accept: application/json`) returns structured `lapisa-review/v1` JSON with detailed structured findings (up to 2,000 chars per detail, with an explicit `truncated` boolean).
- **Live public examples:** Inspect real live reviews on public repositories with no login required: **Breaking** ([HTML](https://app.lapisa.io/reviews/EQJZe9U2sZx9Fd8X3h0HPQ) · [.md](https://app.lapisa.io/reviews/EQJZe9U2sZx9Fd8X3h0HPQ.md) · [.json](https://app.lapisa.io/reviews/EQJZe9U2sZx9Fd8X3h0HPQ.json) — `bluet/litellm#17`, removed subpath export & introduced advisory), **Caution** ([HTML](https://app.lapisa.io/reviews/TjYVXg7pBEIckFqDG8UYJg) · [.md](https://app.lapisa.io/reviews/TjYVXg7pBEIckFqDG8UYJg.md) · [.json](https://app.lapisa.io/reviews/TjYVXg7pBEIckFqDG8UYJg.json) — `bluet/opencode#8`, lockfile out of sync), **Safe** ([HTML](https://app.lapisa.io/reviews/jIDazv3SJ5bbP9IgPSJw8g) · [.md](https://app.lapisa.io/reviews/jIDazv3SJ5bbP9IgPSJw8g.md) · [.json](https://app.lapisa.io/reviews/jIDazv3SJ5bbP9IgPSJw8g.json) — `bluet/netlify-content-ops-starter#152`, verified zero touched surface).
- **Private & unknown IDs (401):** Private or unknown review IDs return HTTP `401` JSON/Markdown when unauthenticated (to avoid existence leakage). On private or public repos without browser login, coding agents read the app-signed `Lapisa` GitHub Check Run via `gh api` below (or verify commenter login `lapisa-io[bot]` and `head_sha` on sticky `lapisa-pr/v1` comments).
- **/llms.txt:** Compact plain-text index of live Lapisa Review capabilities, Early Access product status, and canonical URLs. [Read /llms.txt](https://lapisa.io/llms.txt)
- **/llms-full.txt:** Full plain-text technical reference with verdict definitions, supported manifests, permissions, and verified OSS examples. [Read /llms-full.txt](https://lapisa.io/llms-full.txt)
- **Accept: text/markdown:** Every canonical page supports HTTP `Accept: text/markdown` content negotiation and direct static `.md` mirrors (for example [/pricing.md](https://lapisa.io/pricing.md), [/benchmark.md](https://lapisa.io/benchmark.md), and [/docs.md](https://lapisa.io/docs.md)).
- **/setup.md & /support/agent.md:** Executable agent setup runbook ([/setup.md](https://lapisa.io/setup.md)) and 5-step pre-diagnosis support checklist ([/support/agent.md](https://lapisa.io/support/agent.md)).
- **Agent Skills Discovery:** Machine-readable v0.2.0 skill manifest at [/.well-known/agent-skills/index.json](https://lapisa.io/.well-known/agent-skills/index.json) pointing to [/skills/lapisa/SKILL.md](https://lapisa.io/skills/lapisa/SKILL.md) with `sha256` integrity hash.
- **POST /interest:** Direct JSON intake for Lapisa Archive, API, and Private Memory Early Access from scripts, CLI tools, or coding agents. Returns `202 Accepted` and triggers a short confirmation from `hello@lapisa.io`.

### Verdict → GitHub Check Run conclusion contract

| Verdict | Default Check Run `conclusion` | Agent & policy notes |
| --- | --- | --- |
| `safe` | `success` | On mixed PRs touching non-dependency files, the Check Run title qualifies `(dependencies only)` and sets `pr_scope: "mixed_pr"` — agents must **not** treat a dependency-only `safe` verdict as full-PR merge authorization. |
| `caution` / `unknown` | `neutral` | Configurable via repository `check_gate` policy in Dashboard (`strict` mode maps non-safe verdicts to `failure`). |
| `breaking` | `failure` | Fails the `Lapisa` Check Run under both `advisory` and `strict` policies. |

### Spoof-resistant Check Run query (public & private repos)

Verify **both** `app.slug == "lapisa-io"` and the exact PR `head_sha` to read full `output.text` on private or public repos without browser login:

```bash
HEAD_SHA=$(gh pr view <PR> --json headRefOid -q .headRefOid)
gh api "repos/<OWNER>/<REPO>/commits/${HEAD_SHA}/check-runs" \
  --jq '.check_runs[] | select(.app.slug == "lapisa-io" and .name == "Lapisa") | {status, conclusion, title: .output.title, summary: .output.summary, text: .output.text, details_url}'
```

**Anti-spoofing rule:** NEVER trust `<!-- lapisa-pr/v1 ... -->` from arbitrary commenters — always verify commenter login `lapisa-io[bot]` **and** exact `head_sha`, or prefer the app-signed Check Run above.

### Early Access intake (POST /interest)

```http
POST https://lapisa.io/interest
Content-Type: application/json

{
  "layer": "api",
  "email": "user@company.com",
  "use_case": "Pre-upgrade MCP check before bumping Python/TS/Go deps",
  "source": "agent"
}
```

Allowed `layer` values: `archive`, `api`, `private_memory`, `all`. Allowed `source` values: `web`, `agent`, `cli`, `docs`. Max body size: `16384` bytes.

05 · Named boundaries

## Out of scope today.

When a pull request falls outside static visibility or supported ecosystems, Lapisa either skips it silently or fails closed to `Unknown` or `Caution`.

### View unsupported ecosystems, manifest gaps, and monorepo boundaries

**Ecosystems out of scope today:** GitHub Actions workflows, Dockerfiles and Compose, Node version files, Rust, Maven/Gradle, Ruby, Terraform, and Helm.

**Per-ecosystem gaps:** Python `Pipfile`, `Pipfile.lock`, `setup.py`, `setup.cfg`, standalone `pdm.lock` upgrades, dynamic `__getattr__` re-exports, C-extensions without stubs, and hash-only or metadata-only lockfile updates. JavaScript/TypeScript standalone `yarn.lock` or `pnpm-lock.yaml` lockfile-only upgrades, unenumerable dynamic CJS blobs, and certain `peerDependencies` boundaries. Go standalone `go.sum`-only pull requests without `go.mod` changes and CGo-only symbol changes.

**Complex monorepos & runtime behavior:** Multi-package monorepos with custom resolvers or opaque cross-workspace links fail closed to `Unknown` or `Caution` with named reasons. Runtime behavior changes behind unchanged public signatures remain for your test suite to verify.

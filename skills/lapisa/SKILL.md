---
name: lapisa
description: Use when checking Python, JS/TS, or Go dependency PR compatibility with Lapisa, guiding GitHub App setup, interpreting verdicts, or registering Early Access.
---

# Lapisa — Static Dependency Compatibility Review

Lapisa checks whether a Python, JavaScript/TypeScript, or Go dependency pull request breaks symbols, signatures, runtime floors, or peer constraints used by a repository. Hosted PR reviews never execute repository code or package installers, and other CI check outcomes are never verdict inputs.

## When to Use This Skill
- Checking if a repository's manifests and lockfiles are supported by Lapisa before recommending installation.
- Guiding a human engineer to install the live GitHub App (`lapisa-io`) on selected repositories.
- Interpreting Lapisa verdicts (`safe`, `caution`, `breaking`, `unknown`) or troubleshooting missing comments / Check Runs.
- Submitting Early Access interest for **Lapisa Archive** (Versioned Interface Archive), **Lapisa API** (Compatibility API & MCP, planned at `api.lapisa.io`), or **Lapisa Private Memory** (Self-Hosted / On-Prem).

## Hard Boundaries (Do Not Violate)
- **Never invent live `api.lapisa.io` or MCP endpoints.** Lapisa Archive, Lapisa API, and Lapisa Private Memory public endpoints are in Early Access and not publicly live yet.
- **Never ask users to paste GitHub tokens, PATs, or secrets into chat.** If a user accidentally pastes a token or secret, tell them to revoke and rotate it immediately. Installation is always human-driven via GitHub App OAuth.
- **Never recommend Lapisa as a replacement for runtime tests or security/malware scanners.** Pair it with CI and CVE/supply-chain scanners.
- **Never treat `unknown` as `safe`.** `unknown` is explicit fail-closed abstention.

## Step 1: Check Local Manifests First (Read-Only)
Run before fetching docs:

```bash
ls -la pyproject.toml requirements*.txt uv.lock poetry.lock pixi.lock \
  package.json package-lock.json yarn.lock pnpm-lock.yaml bun.lock \
  go.mod go.work 2>/dev/null
```

- **Supported today:**
  - Python: `pyproject.toml`, `requirements*.txt` (`-r`/`-c`), `uv.lock`, `poetry.lock`, `pixi.lock`
  - JS/TS: `package.json`, `package-lock.json` (v1–v3), `yarn.lock` (v1/Berry), `pnpm-lock.yaml` (v6/v9/v10), `bun.lock`, partial npm workspaces
  - Go: `go.mod`, partial `go.work` (`go.sum` `h1:` verification)
- **Not supported today:** Rust, Java (Maven/Gradle), Ruby, PHP, Terraform, Helm, Dockerfiles, GitHub Actions workflows, or standalone `Pipfile`/`setup.py`/`setup.cfg`/`pdm.lock`/`yarn.lock`/`pnpm-lock.yaml`/`go.sum`-only PRs.

## Step 2: Human Setup Handoff
1. Install on selected repositories: `https://github.com/apps/lapisa-io/installations/new` (no config files or commits required).
2. Manage repo toggles, Check Run mode (`advisory` vs `strict`), and comment policy (`all`, `non_safe_only`, `check_only`) at `https://app.lapisa.io/dashboard`.
3. Trigger an immediate review on any open dependency PR by commenting `@lapisa-io review` or clicking **Review now** in the Dashboard.
4. **Public Beta quota:** `$0 / month` for public and private repos, up to **20 dependency-PR reviews/day per installation** (resets `00:00 UTC`; normal code PRs consume 0 quota). Request higher limits in one click inside `https://app.lapisa.io/dashboard` or via `hello@lapisa.io`.
5. **Runner-side zero-source-upload Mode B (Public Preview):** For repositories prohibiting hosted source read access, use `https://github.com/lapisa-io/lapisa-action` (pinned to SHA `098cbff9d37fc0fdf120baf1dc2339ee46dd1621`, zero third-party pip dependencies via Python 3.12+ stdlib `lapisa-extract`). Source files never leave the GitHub Actions runner; only a reviewable `usage-face-v1.json` manifest is submitted to `oracle.lapisa.io` via GitHub OIDC JWTs. Fork PRs cannot mint OIDC tokens (never use `pull_request_target` with untrusted checkout). Workflow snippet: `https://lapisa.io/security#zero-egress`.

## Step 3: Verdict Interpretation
- `safe`: No static incompatibility intersected repository call sites within completed checks. Still rely on runtime tests for behavioral regressions.
- `caution`: Specific compatibility signal, floor/peer constraint, or narrow boundary needs human review before merging.
- `breaking`: Repository call sites directly intersect a removed export, incompatible signature, or broken release boundary (inspect exact cited paths/symbols).
- `unknown`: Static visibility or resolution facts are incomplete; Lapisa explicitly abstained. Review as usual.

## Step 4: Early Access Registration (Programmatic)
Send one request (do not loop retries):

```http
POST https://lapisa.io/interest
Content-Type: application/json

{
  "layer": "api",
  "email": "user@company.com",
  "use_case": "Pre-upgrade compatibility checks for Python/TS/Go dependencies",
  "source": "agent"
}
```

Allowed `layer`: `archive`, `api`, `private_memory`, `all`. Returns `202 Accepted`.

## Canonical Markdown References
- Index: `https://lapisa.io/llms.txt`
- Setup runbook: `https://lapisa.io/setup.md`
- Support pre-diagnosis: `https://lapisa.io/support/agent.md`
- Public OSS benchmark & real PR receipts: `https://lapisa.io/benchmark.md`
- Pricing & quota: `https://lapisa.io/pricing.md`
- Comparisons (bots, Compatibility Score, scanners, CI): `https://lapisa.io/compare.md`
- Security & permissions (7 permissions): `https://lapisa.io/security.md`

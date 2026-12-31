---
title: "Lapisa Review — Dependency PR Review"
description: "Lapisa Review (Dependency PR Review) statically compares exported package surfaces against repository call sites for Python, JavaScript/TypeScript, and Go. Free during Public Beta (up to 20 dependency-PR reviews/day per installation)."
canonical: "https://lapisa.io/review"
source_html: "review.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Lapisa Review · Dependency PR Review · Live Public Beta

# Quiet verdicts for dependency pull requests.

Lapisa compares what changed in a package against the symbols your repository actually calls, then posts a GitHub Check Run and a plain verdict. Hosted PR reviews never run your code or package installers, and other CI check outcomes are never verdict inputs.

[Install on GitHub](https://lapisa.io/go/install?src=review_hero) · [Read quickstart](https://lapisa.io/onboarding)

Sections: [Verdicts](https://lapisa.io/review#verdicts) · [Public PRs](https://lapisa.io/review#examples) · [Ecosystems](https://lapisa.io/review#ecosystems) · [Beta Quota](https://lapisa.io/review#quota) · [FAQ](https://lapisa.io/review#faq)

Four-state verdict contract

## Fail closed instead of guessing safe.

Each reviewed dependency PR gets a `Lapisa` Check Run in `advisory` or `strict` mode, paired with your comment policy (`all`, `non_safe_only`, or `check_only`).

Want to check an open dependency PR right away? Comment `@lapisa-io review` on the PR or click **Review now** in [app.lapisa.io](https://app.lapisa.io/dashboard).

### Lapisa Review · four-state verdict contract · fail-closed

- ✓ **Safe — Dependency changes look safe** — Repository usage does not intersect changed exported APIs within completed static checks. Does not replace runtime tests.
- − **Caution — Review one behavior** — A specific compatibility finding, transitive signature mismatch, upstream release signal, or narrow boundary needs a human look.
- ? **Unknown — Review as usual** — Required resolution facts or static visibility are incomplete. Lapisa abstains explicitly instead of guessing.
- × **Breaking — Needs work before merging** — Repository call sites directly intersect a removed export or incompatible signature change, citing the exact affected paths and symbols so you know what to migrate.

**Check Run modes & sticky comments**

In `advisory` mode, only `Breaking` verdicts fail the Check Run. In `strict` mode, any non-safe verdict (`Caution`, `Unknown`, `Breaking`) fails it. Sticky comments update in place so threads stay short.

Public pull requests

## Concrete evidence on real updates.

Four high-star public open-source pull requests evaluated strictly from static package surfaces and repository usage. GitHub CI and merge state are recorded separately afterward.

Daily public audit: balanced wildhunt rounds `r101–r103` (2026-12-30, 237 public OSS cards across 165 PRs and 130 repos in Python, npm, and Go) measured `0` false-safe escapes, `7.59%` over-strict across three consecutive rounds (`8.75%`, `6.25%`, `7.79%`), and `60.3%` safe auto-triage. [See full benchmark & 12 clickable PR receipts →](https://lapisa.io/benchmark) · Inspect live review pages (no login): [Breaking](https://app.lapisa.io/reviews/EQJZe9U2sZx9Fd8X3h0HPQ) · [Caution](https://app.lapisa.io/reviews/TjYVXg7pBEIckFqDG8UYJg) · [Safe](https://app.lapisa.io/reviews/jIDazv3SJ5bbP9IgPSJw8g).

### [openai/openai-agents-python#6750](https://github.com/openai/openai-agents-python/pull/6750) · 31.7k★ · Python · daytona 0.226.1 → 2.9.0

- × **Breaking — Needs work before merging** — Removed and changed public symbols directly intersect active repository call sites.

**Static evidence and observed outcome**

Static package-surface diff matched removed and modified `daytona` symbols against repository call sites without relying on version numbers.

Observed outcome (independent, not a verdict input): `mypy` failed; maintainers rolled back and closed unmerged.

### [TriliumNext/Trilium#13320](https://github.com/TriliumNext/Trilium/pull/13320) · 39.8k★ · TypeScript · mermaid 12.4.1 → 13.0.0

- − **Caution — Review before merging** — Removed package exports intersect workspace usage across `apps/client`.

**Static evidence and observed outcome**

Static tarball and `.d.ts` surface diff flagged removed `mermaid` exports touching repository frontend imports.

Observed outcome (independent, not a verdict input): 5 E2E checks failed on Linux x64 and arm64.

### [gardener/gardener#16683](https://github.com/gardener/gardener/pull/16683) · 3.5k★ · Go · securego/gosec/v2 v2.30.0 → v2.31.0

- − **Caution — Review before merging** — Raises required Go toolchain floor in `hack/tools/go.mod` from `1.26.0` to `1.26.7`.

**Static evidence and observed outcome**

Static module check caught the toolchain floor bump so maintainers can verify build environments are Go 1.26.7+ before merging, while sibling `aws-sdk-go-v2` in the same PR cleared `Safe`.

Observed outcome (independent, not a verdict input): builds on Go toolchains older than 1.26.7 fail unless `GOTOOLCHAIN=auto` is enabled.

### [goauthentik/authentik#27002](https://github.com/goauthentik/authentik/pull/27002) · 26.9k★ · Python · django-postgres-extra 2.0.9 → 3.0.0

- ✓ **Safe — Dependency changes look safe** — 6 upstream symbol changes proved completely disjoint from repository usage.

**Static evidence and observed outcome**

Static API diff enumerated 6 symbol-bearing changes in `3.0.0` and confirmed zero intersection with `authentik`'s call sites.

Observed outcome (independent, not a verdict input): 30 CI checks passed and the pull request merged cleanly.

Ecosystems & named boundaries

## What Lapisa parses, and where it abstains.

Every language has dynamic corners where static analysis stops. Lapisa names those limits openly. See the [manifest reference in Docs](https://lapisa.io/docs#ecosystems) for full details.

### Python

**Parsed statically:** PyPI wheels and sdists, Python AST exported symbol diffs, OSV advisory context, and repository call-site scanning across `pyproject.toml`, `requirements*.txt`, `uv.lock`, `poetry.lock`, and `pixi.lock`.

**Stays Caution / Unknown:** Dynamic `__getattr__` re-exports, C-extension internals without stubs, and unsupported formats like `Pipfile` or `setup.py`.

### JavaScript / TypeScript

**Parsed statically:** `npm` tarballs, ESM/CJS entrypoints, `package.json` `exports` subpaths, and `.d.ts` declarations across `package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, and `bun.lock`.

**Stays Caution / Unknown:** Unenumerable dynamic CJS blobs, certain `peerDependencies` boundaries, and standalone `yarn.lock` or `pnpm-lock.yaml` lockfile-only upgrades.

### Go

**Parsed statically:** Go module proxy archives, AST exported surface diffs across build tags, `go/types` signature and struct-field compatibility checks, and `go.sum` `h1:` verification across `go.mod` and partial `go.work`.

**Stays Caution / Unknown:** Standalone `go.sum`-only pull requests without `go.mod` changes, CGo-only symbol changes, and custom cross-workspace resolvers.

Public Beta · Quota

## Free during Public Beta, plain limits.

No credit card is required on public or private repositories. Need higher daily limits for an active repository or monorepo? Just email [hello@lapisa.io](mailto:hello@lapisa.io).

- **Public Beta price:** **$0 / month.** Free for both public and private repositories during Public Beta, with no seat limits or per-repo fees.
- **Daily quota:** **Up to 20 dependency-PR reviews / day** per GitHub App installation, resetting daily at `00:00 UTC` (need higher limits? just ask). Unrelated code PRs do not count toward quota. Remaining quota is visible in [app.lapisa.io](https://app.lapisa.io/dashboard).
- **Open source:** **Planned free for open-source projects** after Public Beta graduates.
- **On-demand trigger:** Comment `@lapisa-io review` on any open dependency PR in an enabled repository, or click **Review now** in the Dashboard.

Questions

## Before you install.

Looking for the exact GitHub App permissions, AI boundaries, or data deletion policy? Read [Security & Privacy](https://lapisa.io/security).

### Does Lapisa execute my repository code or package installers?

No. Hosted PR reviews never execute repository code or packages. Lapisa statically parses dependency manifests, lockfiles, public package artifacts, and source files. It never runs `pip install`, `npm install`, `go build`, or test commands.

### Does Lapisa depend on my CI checks or GitHub Actions outcomes?

No. Other CI check outcomes are never verdict inputs. Even when CI checks pass, Lapisa checks static package surface changes against your repository call sites independently, which helps catch unexercised code paths and missing test coverage.

### What if my repository does not use Dependabot or Renovate yet?

You do not need Dependabot or Renovate installed beforehand. Lapisa also reviews dependency PRs from human contributors, supports `@lapisa-io review` on open PRs, and includes an opt-in Dependabot setup link in [app.lapisa.io](https://app.lapisa.io/dashboard) if you want automated updates later.

### How do I pause reviews or uninstall Lapisa?

Toggle any repository off in [app.lapisa.io](https://app.lapisa.io/dashboard) to pause reviews right away. To revoke GitHub access, remove repositories from your selected-repository scope or uninstall the GitHub App on GitHub. Email [hello@lapisa.io](mailto:hello@lapisa.io) anytime to delete stored installation records.

## Install on selected repositories — no config files required.

Start with GitHub's selected-repository scope. Interested in Lapisa Archive, Lapisa API & MCP, or Lapisa Private Memory beyond PR review? See the [Lapisa Platform](https://lapisa.io/platform).

[Install on GitHub](https://lapisa.io/go/install?src=review_closing) · [Read quickstart](https://lapisa.io/onboarding)

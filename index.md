---
title: "Lapisa — Software changes. Lapisa remembers."
description: "Lapisa tracks versioned software interfaces and turns package history into plain compatibility evidence for engineers and coding agents across Python, JavaScript/TypeScript, and Go."
canonical: "https://lapisa.io/"
source_html: "index.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

A living memory of software interfaces

# Software changes. Lapisa remembers.

Every release leaves a trace. Lapisa records what packages export, follows how those surfaces change over time, and checks whether an update touches code your repository actually calls.

[Install on GitHub](https://lapisa.io/go/install?src=home_hero) · [Read quickstart](https://lapisa.io/onboarding)

Free during **Public Beta** (up to 20 dependency-PR reviews/day per installation, resets 00:00 UTC; need higher limits? just ask). Planned free for open-source projects.

Quiet decisions

## Let safe updates move quietly.

Most dependency PRs do not touch anything your code calls. Lapisa checks the diff statically, shows the next action clearly, and keeps the supporting details collapsed until you need them.

Lapisa preserves the surfaces and delivers one of four fail-closed verdicts: Safe, Caution, Unknown, or Breaking.

[Read the full review rubric & FAQ](https://lapisa.io/review)

### dependency update · current head

- ✓ **Safe — Dependency changes look safe** — No affected usage found in the measured boundary.
- − **Caution — Review one behavior** — One specific decision remains.
- ? **Unknown — Review as usual** — Evidence is incomplete, so Lapisa abstains.
- × **Breaking — Needs work before merging** — An interface your code uses was removed or changed.

**View evidence for this decision**

Surface change, repository exposure, coverage boundary, and provenance stay available without crowding the summary.

- **Python:** `pyproject.toml`, `requirements*.txt`, `uv.lock`, `poetry.lock`, and `pixi.lock`.
- **JavaScript / TypeScript:** `package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, and `bun.lock`.
- **Go:** `go.mod`, `go.work`, and `go/types` signature and struct-field analysis.

Purely static analysis. Hosted PR reviews never execute repository code or third-party packages, and other CI check outcomes are never verdict inputs.

Public pull requests

## Static evidence on real updates.

Four public open-source dependency pull requests (1.4k★ to 39.7k★) evaluated strictly from package surfaces and repository usage — never from version numbers, builds, or CI checks.

Balanced wildhunt audits `r96–r98` (2026-12-22, 235 unique public OSS cards across Python, npm, and Go): `66.0%` safe auto-triage and `4.9%` over-strict upper bound across three consecutive independent rounds. [Read the full benchmark & receipts →](https://lapisa.io/benchmark)

### [uxlfoundation/scikit-learn-intelex#3632](https://github.com/uxlfoundation/scikit-learn-intelex/pull/3632) · 1.4k★ · Python · xgboost 3.4.1 → 3.5.0

- × **Breaking — Needs work before merging** — Minor update changes public symbols directly intersected by 2 repository call sites.

**Static evidence and observed outcome**

Without relying on semver numbers, static package-surface diff matched changed `xgboost` symbols against 2 active repository call sites.

Observed outcome: `CI (LinuxCondaRecipe Python3.12)` failed on the update before maintainers addressed the breakage.

### [TriliumNext/Trilium#13320](https://github.com/TriliumNext/Trilium/pull/13320) · 39.7k★ · TypeScript · mermaid 12.4.1 → 13.0.0

- − **Caution — Review before merging** — Removed package exports intersect workspace usage across `apps/client`.

**Static evidence and observed outcome**

Static tarball and `.d.ts` surface diff flagged removed `mermaid` exports touching client workspace imports.

Observed outcome: 5 E2E checks failed on Linux x64 and arm64.

### [goauthentik/authentik#27002](https://github.com/goauthentik/authentik/pull/27002) · 26.8k★ · Python · django-postgres-extra 2.0.9 → 3.0.0

- ✓ **Safe — Dependency changes look safe** — 6 upstream symbol changes proved completely disjoint from repository usage.

**Static evidence and observed outcome**

Static API diff enumerated 6 symbol-bearing changes in `3.0.0` and verified zero intersection with `authentik`'s call sites.

Observed outcome: 30 CI checks passed and the pull request merged cleanly.

### [open-telemetry/opentelemetry-collector#15871](https://github.com/open-telemetry/opentelemetry-collector/pull/15871) · 7.9k★ · Go · golangci-lint/v2 v2.13.1 → v2.13.2

- ✓ **Safe — Dependency changes look safe** — Upstream symbol removals proved completely disjoint from the collector's Go import graph.

**Static evidence and observed outcome**

Static module-surface diff verified that symbols removed upstream in `golangci-lint/v2` were never imported anywhere in the repository.

Observed outcome: 29 CI checks passed and the pull request merged cleanly.

Versioned surfaces

## A memory of software, not merely a diff.

- `surface.symbol` — addressable names and exports
- `surface.signature` — parameters, returns, and types
- `change.relation` — appeared, moved, renamed, removed
- `evidence.origin` — release, source, tool, and coverage

- v1.0 · release — **Appeared**
- v2.1 · release — **Renamed**
- v3.9 · release — **Moved**
- v4.7 · release — **Removed**

The Lapisa horizon

## One memory. Four ways to use it.

Today Lapisa reviews Python, JavaScript/TypeScript, and Go dependency PRs. Over time, the same records power a public archive, a queryable API and MCP server, and private self-hosted memory.

[Explore the platform](https://lapisa.io/platform) · [Request Early Access](https://lapisa.io/platform#early-access)

1. **Lapisa Review · Live — Quiet dependency decisions:** Short verdicts on pull requests, with supporting detail kept out of the way until needed.
2. **Lapisa Archive · Early Access — Public interface archive:** Versioned package surfaces you can look up and compare across releases.
3. **Lapisa API · Early Access — Compatibility intelligence:** Static diffs and usage checks that people, CLI tools, and coding agents can query.
4. **Lapisa Private Memory · Early Access — Private organizational memory:** Self-hosted indexing for internal packages, registries, and private codebases.

Public Beta · Free

## Built for teams working alongside AI.

Free during Public Beta (up to 20 dependency-PR reviews/day per installation, resets 00:00 UTC; need higher limits? just ask). Planned free for open-source projects.

Dependency bots and coding agents open more update pull requests than most teams have time to inspect by hand. Lapisa gives both maintainers and agents plain static facts on what changed and whether your repository calls it.

### Fit 01: Active Python, JS/TS, or Go repos.

Your repositories receive regular dependency updates across supported manifests and lockfiles.

### Fit 02: Busy dependency queues.

You want to merge safe bumps quickly and spend review time on the few updates that actually break callers.

### Fit 03: Honest about coverage limits.

You would rather see an explicit Unknown verdict than a confident guess when static proof ends.

[Install on GitHub](https://lapisa.io/go/install?src=home_closing) · [Read quickstart](https://lapisa.io/onboarding)

## Leave better evidence for the software that comes next.

Software changes. Its observable history should not disappear with the release that replaced it.

[Install on GitHub](https://lapisa.io/go/install?src=home_closing) · [Contact · hello@lapisa.io](mailto:hello@lapisa.io)

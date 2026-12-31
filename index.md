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

Four high-star public open-source dependency pull requests (3.5k★ to 45.7k★) evaluated strictly from package surfaces and repository usage — never from version numbers, builds, or CI checks.

Latest balanced wildhunt audit `r101–r103` (2026-12-30, 237 live public OSS cards across Python, npm, and Go): `0` false-safe escapes, `7.59%` over-strict across three consecutive independent rounds, and `60.3%` safe auto-triage. [Read the full benchmark & 12 PR receipts →](https://lapisa.io/benchmark)

### [openai/openai-agents-python#6750](https://github.com/openai/openai-agents-python/pull/6750) · 31.7k★ · Python · daytona 0.226.1 → 2.9.0

- × **Breaking — Needs work before merging** — Removed and changed public symbols directly intersect active repository call sites.

**Static evidence and observed outcome**

Static package-surface diff matched removed and modified `daytona` symbols directly against repository imports so maintainers know updating requires code changes.

Observed outcome: `mypy` failed; maintainers rolled back and closed unmerged.

### [TriliumNext/Trilium#13320](https://github.com/TriliumNext/Trilium/pull/13320) · 39.8k★ · TypeScript · mermaid 12.4.1 → 13.0.0

- − **Caution — Review before merging** — Removed package exports intersect workspace usage across `apps/client`.

**Static evidence and observed outcome**

Static tarball and `.d.ts` surface diff flagged removed `mermaid` exports touching client workspace imports.

Observed outcome: 5 E2E checks failed on Linux x64 and arm64.

### [gardener/gardener#16683](https://github.com/gardener/gardener/pull/16683) · 3.5k★ · Go · securego/gosec/v2 v2.30.0 → v2.31.0

- − **Caution — Review before merging** — Raises required Go toolchain floor in `hack/tools/go.mod` from `1.26.0` to `1.26.7`.

**Static evidence and observed outcome**

Static module inspection flagged the Go toolchain floor bump for build environments older than `1.26.7`, while clearing sibling `aws-sdk-go-v2` in the same PR as `Safe`.

Decision clarity: upgrade only after verifying contributor and CI toolchains are on Go 1.26.7+ (or `GOTOOLCHAIN=auto`).

### [SunshineStream/Sunshine#6428](https://github.com/SunshineStream/Sunshine/pull/6428) · 45.7k★ · TypeScript · @lucide/vue 1.96.0 → 1.97.0

- ✓ **Safe — Dependency changes look safe** — Upstream removals proved completely disjoint from repository usage (0 imports, 0 dynamic calls).

**Static evidence and observed outcome**

Rather than blocking on upstream removals alone, static call-site intersection verified that no file in the repository imports the removed symbols.

Observed outcome: all CI checks passed cleanly.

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

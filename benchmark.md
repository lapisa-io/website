---
title: "Public OSS Benchmark & Real PR Receipts — Lapisa"
description: "Verifiable public open-source benchmark for Lapisa static dependency compatibility review across Python, JavaScript/TypeScript, and Go: balanced wildhunt audits, clickable PR receipts, and explicit failure boundaries."
canonical: "https://lapisa.io/benchmark"
source_html: "benchmark.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Public OSS Benchmark · Updated 2026-12-31

# Measured on live public PRs, not synthetic demos.

Every engine release is audited against fresh public GitHub dependency pull requests across Python, JavaScript/TypeScript, and Go. Lapisa computes every verdict strictly statically without reading CI; we then open the real PR logs afterward to audit false-safe escapes, over-strict cautions, and scope boundaries.

[Install on GitHub](https://lapisa.io/go/install?src=benchmark) · [Compare vs. bots & CI](https://lapisa.io/compare)

Sections: [Latest 3-round audit (r101–r103)](https://lapisa.io/benchmark#scorecard) · [High-star PR receipts](https://lapisa.io/benchmark#receipts) · [vs. Compatibility Score](https://lapisa.io/benchmark#compat-score) · [Honest limits & fixes](https://lapisa.io/benchmark#limits) · [FAQ](https://lapisa.io/benchmark#faq)

01 · Latest balanced wildhunt audit

## Zero false-safe escapes and under 10% over-strict across 3 consecutive rounds.

Rounds `r101–r103` (2026-12-30, engine `3354497f1`) audited **237 dependency cards** across **165 live public PRs** and **130 unique OSS repositories** (`0` lane errors). Sampling strata are balanced across ecosystems: Python (Dependabot, Renovate, web, data science), npm/TypeScript (Dependabot, Renovate, TS apps), and Go (Renovate, cloud/infra).

| Ecosystem (r101–r103) | Cards | Safe | Breaking | Caution | Unknown |
| --- | --- | --- | --- | --- | --- |
| Python | 89 | **55 (61.8%)** | 3 | 29 | 2 |
| npm / TypeScript | 87 | **32 (36.8%)** | 1 | 38 | 16 |
| Go | 61 | **56 (91.8%)** | 0 | 5 | 0 |
| Total (r101–r103) | **237** | **143 (60.3%)** | **4 (1.7%)** | **72 (30.4%)** | **18 (7.6%)** |

### False-safe escapes: 0 / 237 (0.0%)

Every single `safe` card whose PR had a failing CI job was opened and inspected in the raw GitHub Actions logs. Zero static API breakages escaped across `r101`, `r102`, and `r103`.

### Instrument over-strict: 7.59% (3 rounds < 10%)

Counting every over-strict instrument hold on CI-passing PRs: `r101` measured `7/80 (8.75%)`, `r102` measured `5/80 (6.25%)`, and `r103` measured `6/77 (7.79%)` — `18/237 (7.59%)` combined across three consecutive independent rounds under our 10% ceiling.

### 60.3% safe auto-triage across all 3 ecosystems

Across live Dependabot and Renovate queues in Go (`91.8%`), Python (`61.8%`), and npm/TypeScript (`36.8%`, with `18.4%` honest `unknown` abstentions on opaque installs), maintainers clear safe bumps quietly while focusing attention on real symbol, lockfile, or toolchain hazards.

### Zero CI leakage by construction

Lapisa never calls the GitHub Checks API during review. Every verdict in the table below was produced purely from unpacked package distributions, lockfiles, manifests, and repository source trees — before inspecting CI outcomes.

02 · Clickable high-star OSS PR receipts

## Inspect the actual pull requests yourself.

Twelve real public dependency PRs from well-known open-source repositories (1.4k★ to 93.5k★), spanning Python, JavaScript/TypeScript, and Go — showing both catching real compatibility hazards before merge and clearing safe updates without noise.

Want to inspect live Lapisa Review pages with zero login? Open real public snapshots in HTML, Markdown, and JSON: **Breaking** ([HTML](https://app.lapisa.io/reviews/EQJZe9U2sZx9Fd8X3h0HPQ) · [.md](https://app.lapisa.io/reviews/EQJZe9U2sZx9Fd8X3h0HPQ.md) · [.json](https://app.lapisa.io/reviews/EQJZe9U2sZx9Fd8X3h0HPQ.json)), **Caution** ([HTML](https://app.lapisa.io/reviews/TjYVXg7pBEIckFqDG8UYJg) · [.md](https://app.lapisa.io/reviews/TjYVXg7pBEIckFqDG8UYJg.md) · [.json](https://app.lapisa.io/reviews/TjYVXg7pBEIckFqDG8UYJg.json)), and **Safe** ([HTML](https://app.lapisa.io/reviews/jIDazv3SJ5bbP9IgPSJw8g) · [.md](https://app.lapisa.io/reviews/jIDazv3SJ5bbP9IgPSJw8g.md) · [.json](https://app.lapisa.io/reviews/jIDazv3SJ5bbP9IgPSJw8g.json)).

| Repository & PR | Package bump | Verdict | Static evidence & observed GitHub outcome |
| --- | --- | --- | --- |
| [openai/openai-agents-python#6750](https://github.com/openai/openai-agents-python/pull/6750)31.7k stars · Python | `daytona` 
`0.226.1 → 2.9.0` | Breaking | Removed and changed public symbols intersected repository calls. **Observed:** `mypy` failed; maintainers rolled back and closed unmerged. |
| [TriliumNext/Trilium#13320](https://github.com/TriliumNext/Trilium/pull/13320)39.8k stars · TypeScript | `mermaid` 
`12.4.1 → 13.0.0` | Caution | Removed package surface intersected workspace usage across `apps/client`. **Observed:** 5 E2E checks failed on Linux x64/arm64. |
| [gardener/gardener#16683](https://github.com/gardener/gardener/pull/16683)3.5k stars · Go · r102 | `securego/gosec/v2` 
`v2.30.0 → v2.31.0` | Caution | Raises Go toolchain floor in `hack/tools/go.mod` from `1.26.0` to `1.26.7` (builds on older toolchains fail without `GOTOOLCHAIN=auto`); sibling `aws-sdk-go-v2` in the same PR cleared `Safe`. |
| [npmx-dev/npmx.dev#3612](https://github.com/npmx-dev/npmx.dev/pull/3612)3.7k stars · TypeScript · r101 | `@atcute/*` 
`29 root deps` | Caution | Caught `pnpm-lock.yaml` out of sync across 29 root specifiers (`pnpm install --frozen-lockfile` stops). **Observed:** 5 CI checks failed (unit, browser, i18n, unused-code, accessibility). |
| [facebook/react-strict-dom#574](https://github.com/facebook/react-strict-dom/pull/574)3.6k stars · JavaScript · r103 | `terser` 
`5.3.0 → 5.51.4` | Caution | Package flipped dual CJS/ESM to **ESM-only** while `packages/benchmarks/size/helpers.js:12` loads it via CommonJS `require()` (`ERR_REQUIRE_ESM` hazard); closed unmerged. |
| [camunda/camunda#71742](https://github.com/camunda/camunda/pull/71742)4.4k stars · TypeScript | `react-router` 
`5 → 7.18.5` | Caution | Removed router exports intersected Optimize client usage face. **Observed:** 4 frontend build/unit checks failed (`Header.tsx` TS2345); closed unmerged. |
| [uxlfoundation/scikit-learn-intelex#3632](https://github.com/uxlfoundation/scikit-learn-intelex/pull/3632)1.4k stars · Python | `xgboost` 
`3.4.1 → 3.5.0` | Breaking | Changed public symbols intersected 2 repository call sites. **Observed:** `CI (LinuxCondaRecipe Python3.12)` failed. |
| [home-assistant/core#197820](https://github.com/home-assistant/core/pull/197820)93.5k stars · Python | `types-*` 
`type stubs` | Safe | Static stub-only shape (`.pyi` only, zero runtime surface). **Observed:** 51/51 CI checks passed and merged cleanly. |
| [apache/superset#46070](https://github.com/apache/superset/pull/46070)76.2k stars · Python | `xlsxwriter` 
`3.2.9 → 3.3.1` | Safe | Zero touched surface changes across repository imports. **Observed:** 80/80 CI checks passed and merged cleanly. |
| [SunshineStream/Sunshine#6428](https://github.com/SunshineStream/Sunshine/pull/6428)45.7k stars · TypeScript · r103 | `@lucide/vue` 
`1.96.0 → 1.97.0` | Safe | Upstream surface removals existed, yet static usage scan proved zero imports and zero dynamic references in the repo. **Observed:** all CI checks passed. |
| [goauthentik/authentik#27002](https://github.com/goauthentik/authentik/pull/27002)26.9k stars · Python | `django-postgres-extra` 
`2.0.9 → 3.0.0` | Safe | 6 upstream symbol changes proved completely disjoint from repository usage. **Observed:** 30/30 CI checks passed and merged cleanly. |
| [open-telemetry/opentelemetry-collector#15871](https://github.com/open-telemetry/opentelemetry-collector/pull/15871)7.9k stars · Go | `golangci-lint/v2` 
`v2.13.1 → v2.13.2` | Safe | Upstream removals present but disjoint from repository imports. **Observed:** 50/50 CI checks passed and merged cleanly. |

03 · Repo-specific proof vs. crowd averages

## Lapisa vs. Dependabot Compatibility Score.

GitHub's Dependabot Compatibility Score badge is a useful crowd signal — it shows what percentage of *other* public repositories passed CI on the same bump. It answers "did this bump go well for other people?" Lapisa answers "does this bump break *your* repository?"

| Dimension | Dependabot Compatibility Score | Lapisa Review (Static) |
| --- | --- | --- |
| Signal source | Aggregate CI pass rate across other public GitHub repos bumping the same pair. | Static diff of actual package wheels/tarballs/modules intersected with *your* repo's call sites. |
| Brand-new or minor versions | Frequently shows `unknown` until enough public repos merge and run CI. | **Day-zero verdict** the minute the version lands on PyPI, npm, or the Go module proxy. |
| 98% crowd pass, 1% rare API | Badge stays green even if your repo calls the one removed or changed function. | Flags `breaking` or `caution` with the exact symbol and file path in your repo. |
| Private / internal usage patterns | Cannot inspect private repositories' call graphs or toolchain floors. | Inspects your repository's own imports, `requires-python`, `engines.node`, and `go.mod` floors. |

04 · Radical honesty & what wildhunt taught us

## Every audit surfaces edge cases — we publish and fix them too.

Benchmarks that hide edge cases are marketing, not engineering. We open the real GitHub Actions logs for every `safe` card that has a failing CI job; every real static gap caught during `r94–r98` received a same-day deterministic engine fix:

### Caught & fixed: Python subclass method overrides (`cc7c09c35`)

In `r95`, [disafronov/skilled#207](https://github.com/disafronov/skilled/pull/207) (`django-telegram-q2 1.1.2 → 2.0.1`) subclassed `BaseWorker` and overrode `def process(...)`, whose upstream signature changed (`raw_input → updates`). Our usage collector lacked `ClassDef` override tracking. Fixed the same day via `UsageScan.subclass_overrides` intersecting `signature_change` findings — flipping the live replay from `safe` to `breaking`.

### Caught & fixed: dev-manifest sibling pin conflicts (`35825a31e`)

In `r98`, [madcowGit/evohome-gui#19](https://github.com/madcowGit/evohome-gui/pull/19) bumped `pytest 9.0.3 → 9.1.1` inside `requirements_dev.txt` while sibling pin `pytest-homeassistant-custom-component==0.13.375` in the same file required `pytest==9.0.3` (`pip ResolutionImpossible`). Fixed the same day by checking exact sibling pins in the edited requirements manifest for unconditional `Requires-Dist` exclusions (`PARENT-RANGE-EXCLUDES`).

### Caught & fixed: compiled-CLI launcher shims (`c16c204df`)

In `r94`, [LedFx/LedFx#2376](https://github.com/LedFx/LedFx/pull/2376) (`pyrefly 1.3.2 → 1.5.2`) shipped a 2-file Python launcher shim in front of a 34 MB binary in `*.data/scripts/`, bypassing our compiled-tool gate. Fixed generically by detecting `[tool.maturin] bindings = "bin"` and native binaries in `*.data/scripts/` and routing them into our compiled-tool rule (C20-B).

### Explicit static boundary: wire-protocol behavior changes (`undici 6 → 8`)

In [trailhq/coffeehouse#279](https://github.com/trailhq/coffeehouse/pull/279) (`undici 6.29.2 → 8.14.1`), `ProxyAgent` and `fetch` kept identical signatures and still returned `"hello"`, but switched plain HTTP proxy framing from `CONNECT` to standard proxy `GET` — failing a unit test asserting exact `CONNECT` count. Lapisa disclosed the internal body change in notes, and this remains an explicit static-analysis boundary: runtime wire behavior belongs to your test suite.

05 · Methodology FAQ

## How we run and audit benchmarks.

See [Compare](https://lapisa.io/compare) for how Lapisa fits alongside Dependabot, Renovate, security scanners, and CI, or [Security & Privacy](https://lapisa.io/security) for our execution boundary.

### How are Lapisa wildhunt benchmark pull requests selected?

Every wildhunt round samples live public GitHub dependency PRs across balanced strata: 30 Python (Dependabot, Renovate, web frameworks, data science), 30 JavaScript/TypeScript (Dependabot, Renovate, TypeScript apps), and 20 Go (Renovate, cloud/infra). Lapisa never reads CI status when computing verdicts; CI outcomes are inspected afterward solely to audit accuracy.

### How does Lapisa differ from Dependabot's Compatibility Score?

Dependabot's Compatibility Score aggregates whether other public repositories passed CI for the same version jump, without inspecting your code. Lapisa statically compares exported package APIs, type definitions, runtime floors, and peer constraints against your own repository's call sites.

### What classes of breakage are outside Lapisa Review's static scope?

Lapisa Review never executes repository or package code. Pure runtime or wire-protocol behavior changes where exported function names and signatures remain identical — such as an HTTP client switching proxy request framing — belong to your runtime test suite and are disclosed rather than simulated.

## Verify Lapisa on your own repositories.

Install the GitHub App on two or three repositories first. Free during Public Beta ($0, up to 20 dependency-PR reviews/day per installation, resetting `00:00 UTC`).

[Install on GitHub](https://lapisa.io/go/install?src=benchmark_closing) · [Compare Lapisa vs. other tools](https://lapisa.io/compare)

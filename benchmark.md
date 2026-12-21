---
title: "Public OSS Benchmark & Real PR Receipts — Lapisa"
description: "Verifiable public open-source benchmark for Lapisa static dependency compatibility review across Python, JavaScript/TypeScript, and Go: balanced wildhunt audits, clickable PR receipts, and explicit failure boundaries."
canonical: "https://lapisa.io/benchmark"
source_html: "benchmark.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Public OSS Benchmark · Updated 2026-12-22

# Measured on live public PRs, not synthetic demos.

Every engine release is audited against fresh public GitHub dependency pull requests across Python, JavaScript/TypeScript, and Go. Lapisa computes every verdict strictly statically without reading CI; we then open the real PR logs afterward to audit false-safe escapes, over-strict cautions, and scope boundaries.

[Install on GitHub](https://lapisa.io/go/install?src=benchmark) · [Compare vs. bots & CI](https://lapisa.io/compare)

Sections: [Latest balanced audit (r93–r94)](https://lapisa.io/benchmark#scorecard) · [High-star PR receipts](https://lapisa.io/benchmark#receipts) · [vs. Compatibility Score](https://lapisa.io/benchmark#compat-score) · [Honest limits & fixes](https://lapisa.io/benchmark#limits)

01 · Latest balanced wildhunt audit

## Two consecutive independent rounds under 10% over-strict.

Round `r94` (2026-12-22, engine `c0db1474e`) audited **81 dependency cards** across **58 live public PRs** and **49 repositories** with **0 overlap** with round `r93` (80 cards, 2026-12-22). Sampling strata are balanced across ecosystems: 30 Python (Dependabot, Renovate, web, data science), 30 npm/TypeScript (Dependabot, Renovate, TS apps), and 20 Go (Renovate, cloud/infra).

| Ecosystem (r94) | Cards | Safe | Breaking | Caution | Unknown |
| --- | --- | --- | --- | --- | --- |
| Python | 29 | **19 (65.5%)** | 2 | 7 | 1 |
| npm / TypeScript | 31 | **20 (64.5%)** | 0 | 7 | 4 |
| Go | 21 | **14 (66.7%)** | 0 | 7 | 0 |
| Total (r94) | **81** | **53 (65.4%)** | **2 (2.5%)** | **21 (25.9%)** | **5 (6.2%)** |

### Over-strict rate: 4.9%–7.4%

Across the 81 cards in `r94`, 4 to 6 cautions (`4.9%–7.4%`) were over-strict on clean merges; the remaining 15–17 cautions flagged genuine compile breaks, failing CI suites, Go toolchain floor jumps, or unpinned binary linters. Paired with `r93` (`5.0%` across 80 cards), that is two independent rounds below our 10% ceiling.

### 65% safe auto-triage across all 3 ecosystems

Roughly two-thirds of real Dependabot and Renovate bumps across Python (`65.5%`), npm/TypeScript (`64.5%`), and Go (`66.7%`) clear static surface checks cleanly, letting maintainers focus manual review on the minority that touch changed symbols, types, or floors.

### 0 new pathology classes

Our automated pathology registry tracks 114 known static-analysis failure shapes. Round `r94` produced `0` new unmodeled pathology classes across 49 previously unseen repositories.

### Zero CI leakage by construction

Lapisa never calls the GitHub Checks API during review. Every verdict in the table below was produced purely from unpacked package distributions, lockfiles, manifests, and repository source trees — before inspecting CI outcomes.

02 · Clickable high-star OSS PR receipts

## Inspect the actual pull requests yourself.

Eight real public dependency PRs from well-known open-source repositories (1.4k★ to 93.1k★), spanning all three ecosystems and both sides of Lapisa's value: catching real breaks before merge and clearing safe updates without noise.

| Repository & PR | Package bump | Verdict | Static evidence & observed GitHub outcome |
| --- | --- | --- | --- |
| [openai/openai-agents-python#6750](https://github.com/openai/openai-agents-python/pull/6750)31.5k stars · Python | `daytona` 
`0.226.1 → 2.9.0` | Breaking | Major `0.x → 2.x` symbol removals intersected repo calls (+ yanked `1.0.1` / `2.0.0rc1` in window). **Observed:** `mypy` failed; maintainers rolled back and closed unmerged. |
| [TriliumNext/Trilium#13320](https://github.com/TriliumNext/Trilium/pull/13320)39.6k stars · TypeScript | `mermaid` 
`12.4.1 → 13.0.0` | Caution | Removed package surface intersected workspace usage across `apps/client`. **Observed:** 5 E2E checks failed on Linux x64/arm64. |
| [camunda/camunda#71742](https://github.com/camunda/camunda/pull/71742)4.4k stars · TypeScript | `react-router` 
`5 → 7.18.5` | Caution | Major router exports removed across Optimize client usage face. **Observed:** 4 frontend build/unit checks failed (`Header.tsx` TS2345); closed unmerged. |
| [uxlfoundation/scikit-learn-intelex#3632](https://github.com/uxlfoundation/scikit-learn-intelex/pull/3632)1.4k stars · Python | `xgboost` 
`3.4.1 → 3.5.0` | Breaking | Changed symbols intersected 2 repository call sites (`intersect-v2: MATCH=2`). **Observed:** `CI (LinuxCondaRecipe Python3.12)` failed. |
| [home-assistant/core#197820](https://github.com/home-assistant/core/pull/197820)93.1k stars · Python | `types-*` 
`type stubs` | Safe | Static stub-only shape (`.pyi` only, zero runtime surface). **Observed:** 51/51 CI checks passed and merged cleanly. |
| [apache/superset#46070](https://github.com/apache/superset/pull/46070)76.1k stars · Python | `xlsxwriter` 
`3.2.9 → 3.3.1` | Safe | Zero touched surface changes across repository imports. **Observed:** 80/80 CI checks passed and merged cleanly. |
| [authelia/authelia#14206](https://github.com/authelia/authelia/pull/14206)30.0k stars · TypeScript | `@tanstack/react-table` 
`9.3.1 → 9.3.3` | Safe | Exported contract face intact and unchanged across `web/` workspace. **Observed:** 24/24 CI checks passed and merged cleanly. |
| [open-telemetry/opentelemetry-collector#15871](https://github.com/open-telemetry/opentelemetry-collector/pull/15871)7.9k stars · Go | `golangci-lint/v2` 
`v2.13.1 → v2.13.2` | Safe | Upstream removals present but disjoint from repository imports. **Observed:** 50/50 CI checks passed and merged cleanly. |

03 · Repo-specific proof vs. crowd averages

## Lapisa vs. Dependabot Compatibility Score.

GitHub's Dependabot Compatibility Score badge is a useful crowd signal — it shows what percentage of *other* public repositories passed CI on the same bump. It answers "did this bump go well for other people?" Lapisa answers "does this bump break *your* repository?"

| Dimension | Dependabot Compatibility Score | Lapisa L0 Static Review |
| --- | --- | --- |
| Signal source | Aggregate CI pass rate across other public GitHub repos bumping the same pair. | Static diff of actual package wheels/tarballs/modules intersected with *your* repo's call sites. |
| Brand-new or minor versions | Frequently shows `unknown` until enough public repos merge and run CI. | **Day-zero verdict** the minute the version lands on PyPI, npm, or the Go module proxy. |
| 98% crowd pass, 1% rare API | Badge stays green even if your repo calls the one removed or changed function. | Flags `breaking` or `caution` with the exact symbol and file path in your repo. |
| Private / internal usage patterns | Cannot inspect private repositories' call graphs or toolchain floors. | Inspects your repository's own imports, `requires-python`, `engines.node`, and `go.mod` floors. |

04 · Radical honesty & what r94 taught us

## Every audit surfaces edge cases — we publish them too.

Benchmarks that hide edge cases are marketing, not engineering. When we opened the real GitHub Actions logs for every `safe` card in round `r94` that had a red CI job, we found two instructive cases:

### Caught & fixed: compiled-CLI launcher shims (`pyrefly`, `ty`)

In [LedFx/LedFx#2376](https://github.com/LedFx/LedFx/pull/2376) (`pyrefly 1.3.2 → 1.5.2`), Meta's Rust type checker shipped a 2-file Python launcher shim (`__init__.py` / `__main__.py`) in front of a 34 MB binary in `*.data/scripts/`. That bypassed our compiled-tool gate while `pyrefly check` reported 61 new type errors. We fixed the entire class generically by detecting `[tool.maturin] bindings = "bin"` and native binaries in `*.data/scripts/` and routing them into our compiled-tool rule (C20-B).

### Explicit L0 boundary: wire-protocol behavior changes (`undici 6 → 8`)

In [trailhq/coffeehouse#279](https://github.com/trailhq/coffeehouse/pull/279) (`undici 6.29.2 → 8.14.1`), `ProxyAgent` and `fetch` kept identical signatures and still returned `"hello"`, but switched plain HTTP proxy framing from `CONNECT` to standard proxy `GET` — failing a unit test asserting exact `CONNECT` count. Lapisa disclosed the internal body change in notes, and this remains an explicit static-analysis boundary: runtime wire behavior belongs to your test suite.

## Verify Lapisa on your own repositories.

Install the GitHub App on two or three repositories first. Free during Public Beta ($0, up to 20 dependency-PR reviews/day per installation, resetting `00:00 UTC`).

[Install on GitHub](https://lapisa.io/go/install?src=benchmark_closing) · [Compare Lapisa vs. other tools](https://lapisa.io/compare)

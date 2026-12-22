---
title: "Platform & Roadmap — Lapisa"
description: "Lapisa builds versioned static compatibility memory across four products: Lapisa Review (Live Beta), Lapisa Archive, Lapisa API & MCP (api.lapisa.io), and Lapisa Private Memory (Early Access)."
canonical: "https://lapisa.io/platform"
source_html: "platform.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

The Lapisa platform

# One memory. Four ways to use it.

Lapisa Review (Dependency PR Review) is live today in free Public Beta. Under the hood sits our static extractor and versioned surface archive, which we are opening up as Lapisa Archive, Lapisa API (Compatibility API & MCP), and Lapisa Private Memory. Archive, API, and Private Memory public endpoints are not live yet.

[Request Early Access](https://lapisa.io/platform#early-access) · [Install Lapisa Review on GitHub](https://lapisa.io/go/install?src=platform)

Sections: [Overview](https://lapisa.io/platform#overview) · [Review](https://lapisa.io/platform#review) · [Archive](https://lapisa.io/platform#archive) · [API](https://lapisa.io/platform#api) · [Private Memory](https://lapisa.io/platform#private-memory) · [Early Access](https://lapisa.io/platform#early-access)

Current availability

## What is live today, and what is in Early Access.

Lapisa Review is ready to install right now. Lapisa Archive, Lapisa API, and Lapisa Private Memory are in active development with early users and do not have public endpoints yet.

1. **Lapisa Review:** **Live today · Free Public Beta.** Dependency PR Review GitHub App for Python, JavaScript/TypeScript, and Go (up to 20 dependency-PR reviews/day per installation, resets `00:00 UTC`; need higher limits? just ask).
2. **Lapisa Archive:** **Early Access (not publicly live yet).** Versioned Interface Archive with addressable static surface snapshots across package releases. Currently 214 `npm` and `Go` records are archived, with `PyPI` archival planned.
3. **Lapisa API:** **Early Access (not publicly live yet).** Compatibility API & MCP at planned host `api.lapisa.io` for deterministic diffs, usage checks, and MCP tools for engineers and coding agents.
4. **Lapisa Private Memory:** **Early Access (not publicly live yet).** Self-hosted / on-prem private compatibility memory for private package registries, internal SDKs, monorepos, and restricted networks.

*Lapisa Review · Live today · Public Beta free*

## Dependency PR Review

Our live GitHub App for Python, JavaScript/TypeScript, and Go. Lapisa reviews dependency pull requests in enabled repositories based on your author policy, supported manifests, and daily installation quota.

[Install on GitHub](https://lapisa.io/go/install?src=platform) · [Read full Review rubric](https://lapisa.io/review)

- **Zero code execution:** Hosted PR reviews never execute repository code or packages. Lapisa only parses manifests, lockfiles, public package artifacts, and source files statically.
- **Independent of CI:** Other CI check outcomes are never verdict inputs. Four fail-closed verdicts: `Safe`, `Caution`, `Breaking`, and `Unknown`.
- **Public Beta quota:** Free during Public Beta (up to 20 dependency-PR reviews/day per installation, resets `00:00 UTC`; need higher limits? just ask). Planned free for open-source projects.

*Lapisa Archive · Early Access · Public archive not live yet*

## Versioned Interface Archive

Lapisa extracts and stores public package interfaces across historical and current releases. Each record captures exported symbols, TypeScript declaration trees, `exports` subpaths, and Go build-tag surfaces.

Our internal archive currently holds **214 `npm` and `Go` records**, with **`PyPI` archival planned** alongside our existing Python analyzer in Lapisa Review. Here are two real records from the archive.

### npm:@algolia/client-search (5.45.0 → 5.57.0)

- `grammar`: npm-lexer-v8-tsc
- `dts_symbols`: 252 → 267
- `exports_subpaths`: 2 → 3
- `entrypoints`: 5
- `cjs_blob_unenumerated`: false

Lapisa internal static surface archive · harvested 2026-08-29

### go:cuelang.org/go (v0.0.15 → v0.17.1)

- `grammar`: go-parser-v2
- `files_parsed`: 160 → 297
- `build_tag_files`: 0 → 3

Lapisa internal static surface archive · harvested 2026-08-29

*Lapisa API · Early Access · api.lapisa.io not publicly live yet*

## Compatibility API & MCP

Planned dedicated host `api.lapisa.io` for engineers, CLI tools, and coding agents. The static engine and archive already run internally. We are finalizing query shapes and MCP tool signatures with early users before opening public access.

[Request Early Access](https://lapisa.io/platform#early-access)

- **Package-pair surface diff · planned:** Query deterministic surface diffs between two archived versions of a Python, npm, or Go package, including removed symbols, changed parameter signatures, subpath export changes, and static coverage flags.
- **Repo-usage intersection check · planned:** Send an extracted list of imported symbols and call-site signatures (without uploading full repository source) to get a deterministic `Safe`, `Caution`, `Breaking`, or `Unknown` verdict before opening a pull request.
- **MCP tool for human & agent workflows · planned:** Expose a Model Context Protocol tool so engineers and coding agents can check whether bumping a dependency breaks called APIs directly from the editor or terminal.

*Lapisa Private Memory · Early Access · Self-hosted*

## Private Compatibility Memory

Self-hosted / on-prem deployment for teams running private package registries, internal SDKs, large monorepos, or restricted networks where source code and internal packages must stay inside your perimeter.

- **Private registries & internal packages:** Index internal Python wheels, scoped private npm packages, and private Go modules alongside public upstream dependencies.
- **Strict network boundary:** Run static extraction, interface archiving, and compatibility queries inside your own VPC or cluster with zero outbound source egress.
- **Unified Review, Archive, and API stack internally:** Run internal PR reviews, upgrade checks, and internal coding agents against one private versioned interface store.

Early Access · Design Partners

## Early Access.

Let us know which product you'd like to try. Submitting records your note and sends a short confirmation from [hello@lapisa.io](mailto:hello@lapisa.io).

**Programmatic submission for coding agents & CLI tools**

Lapisa Archive, Lapisa API (`api.lapisa.io`), and Lapisa Private Memory endpoints are in Early Access and are not publicly live yet. Humans, scripts, and coding agents can submit Early Access interest directly via HTTP JSON and receive a `202 Accepted` confirmation:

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

Allowed `layer` values: `archive`, `api`, `private_memory`, `all`. Allowed `source` values: `web`, `agent`, `cli`, `docs`. Machine-readable index: [/llms.txt](https://lapisa.io/llms.txt) and [/llms-full.txt](https://lapisa.io/llms-full.txt).

### intake · design partners · POST /interest

**Form:** `POST https://lapisa.io/interest`

- `source` (hidden, value: `web`)
- `layer` (Product of interest): `api` — Lapisa API — Compatibility API & MCP (api.lapisa.io) (default); `archive` — Lapisa Archive — Versioned Interface Archive; `private_memory` — Lapisa Private Memory — Self-Hosted / On-Prem; `all` — Multiple / Design Partner
- `email` (Email address, type: `email`, required, maxlength: 254)
- `use_case` (Use case or packages (optional), textarea, maxlength: 1000)

Submit: **Request Early Access**

We store your note only to share Early Access updates and follow up from hello@lapisa.io. Never sold or shared with ad networks. Read our [Privacy Policy](https://lapisa.io/privacy).

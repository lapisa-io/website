---
title: "Platform & Roadmap (L0–L3) — Lapisa"
description: "Lapisa builds versioned static compatibility memory across four layers: L0 Dependency PR Review (Live Beta), L1 Versioned Interface Archive, L2 Compatibility API & MCP (api.lapisa.io), and L3 On-Prem Private Memory (Early Access)."
canonical: "https://lapisa.io/platform"
source_html: "platform.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

The Lapisa platform · L0–L3

# One memory. Four ways to use it.

L0 Dependency PR Review is live today in free Public Beta. Under the hood sits our static extractor and versioned surface archive, which we are opening up as L1 Archive, L2 Compatibility API & MCP, and L3 On-Prem Private Memory. L1–L3 public endpoints are not live yet.

[Request Early Access](https://lapisa.io/platform#early-access) · [Install L0 on GitHub](https://lapisa.io/go/install?src=platform)

Sections: [Overview](https://lapisa.io/platform#overview) · [L0 Review](https://lapisa.io/platform#l0) · [L1 Archive](https://lapisa.io/platform#l1) · [L2 API & MCP](https://lapisa.io/platform#l2) · [L3 On-Prem](https://lapisa.io/platform#l3) · [Early Access](https://lapisa.io/platform#early-access)

Current availability

## What is live today, and what is in Early Access.

L0 is ready to install right now. L1 through L3 are in active development with early users and do not have public endpoints yet.

1. **Dependency PR Review:** **Live today · Free Public Beta.** GitHub App for Python, JavaScript/TypeScript, and Go (up to 20 dependency-PR reviews/day per installation, resets `00:00 UTC`; need higher limits? just ask).
2. **Versioned Interface Archive:** **Early Access (not publicly live yet).** Addressable static surface snapshots across package releases. Currently 214 `npm` and `Go` records are archived, with `PyPI` archival planned.
3. **Compatibility API & MCP:** **Early Access (not publicly live yet).** Planned host `api.lapisa.io` for deterministic diffs, usage checks, and MCP tools for engineers and coding agents.
4. **On-Prem Private Memory:** **Early Access (not publicly live yet).** Self-hosted deployment for private package registries, internal SDKs, monorepos, and restricted networks.

*L0 · Live today · Public Beta free*

## Dependency PR Review

Our live GitHub App for Python, JavaScript/TypeScript, and Go. Lapisa reviews dependency pull requests in enabled repositories based on your author policy, supported manifests, and daily installation quota.

[Install on GitHub](https://lapisa.io/go/install?src=platform) · [Read full L0 rubric](https://lapisa.io/review)

- **Zero code execution:** Hosted PR reviews never execute repository code or packages. Lapisa only parses manifests, lockfiles, public package artifacts, and source files statically.
- **Independent of CI:** Other CI check outcomes are never verdict inputs. Four fail-closed verdicts: `Safe`, `Caution`, `Breaking`, and `Unknown`.
- **Public Beta quota:** Free during Public Beta (up to 20 dependency-PR reviews/day per installation, resets `00:00 UTC`; need higher limits? just ask). Planned free for open-source projects.

*L1 · Early Access · Public archive not live yet*

## Versioned Interface Archive

Lapisa extracts and stores public package interfaces across historical and current releases. Each record captures exported symbols, TypeScript declaration trees, `exports` subpaths, and Go build-tag surfaces.

Our internal L1 archive currently holds **214 `npm` and `Go` records**, with **`PyPI` archival planned** alongside our existing L0 Python analyzer. Here are two real records from the archive.

### npm:@algolia/client-search (5.45.0 → 5.57.0)

- `grammar`: npm-lexer-v8-tsc
- `dts_symbols`: 252 → 267
- `exports_subpaths`: 2 → 3
- `entrypoints`: 5
- `cjs_blob_unenumerated`: false

Lapisa internal L1 static surface archive · harvested 2026-08-29

### go:cuelang.org/go (v0.0.15 → v0.17.1)

- `grammar`: go-parser-v2
- `files_parsed`: 160 → 297
- `build_tag_files`: 0 → 3

Lapisa internal L1 static surface archive · harvested 2026-08-29

*L2 · Early Access · api.lapisa.io not publicly live yet*

## Compatibility API & MCP

Planned dedicated host `api.lapisa.io` for engineers, CLI tools, and coding agents. The static engine and archive already run internally. We are finalizing query shapes and MCP tool signatures with early users before opening public access.

[Request Early Access](https://lapisa.io/platform#early-access)

- **Package-pair surface diff · planned:** Query deterministic surface diffs between two archived versions of a Python, npm, or Go package, including removed symbols, changed parameter signatures, subpath export changes, and static coverage flags.
- **Repo-usage intersection check · planned:** Send an extracted list of imported symbols and call-site signatures (without uploading full repository source) to get a deterministic `Safe`, `Caution`, `Breaking`, or `Unknown` verdict before opening a pull request.
- **MCP tool for human & agent workflows · planned:** Expose a Model Context Protocol tool so engineers and coding agents can check whether bumping a dependency breaks called APIs directly from the editor or terminal.

*L3 · Early Access · Self-hosted*

## On-Prem Private Memory

Self-hosted deployment for teams running private package registries, internal SDKs, large monorepos, or restricted networks where source code and internal packages must stay inside your perimeter.

- **Private registries & internal packages:** Index internal Python wheels, scoped private npm packages, and private Go modules alongside public upstream dependencies.
- **Strict network boundary:** Run static extraction, interface archiving, and compatibility queries inside your own VPC or cluster with zero outbound source egress.
- **Unified L0 + L1 + L2 stack internally:** Run internal PR reviews, upgrade checks, and internal coding agents against one private versioned interface store.

Early Access · Design Partners

## Early Access.

Let us know which layer you'd like to try. Submitting records your note and sends a short confirmation from [hello@lapisa.io](mailto:hello@lapisa.io).

**Programmatic submission for coding agents & CLI tools**

L1, L2 (`api.lapisa.io`), and L3 endpoints are in Early Access and are not publicly live yet. Humans, scripts, and coding agents can submit Early Access interest directly via HTTP JSON and receive a `202 Accepted` confirmation:

```http
POST https://lapisa.io/interest
Content-Type: application/json

{
  "layer": "l2_api_mcp",
  "email": "user@company.com",
  "use_case": "Pre-upgrade MCP check before bumping Python/TS/Go deps",
  "source": "agent"
}
```

Allowed `layer` values: `l1_archive`, `l2_api_mcp`, `l3_onprem`, `multi_layer`. Allowed `source` values: `web`, `agent`, `cli`, `docs`. Machine-readable index: [/llms.txt](https://lapisa.io/llms.txt) and [/llms-full.txt](https://lapisa.io/llms-full.txt).

### intake · design partners · POST /interest

**Form:** `POST https://lapisa.io/interest`

- `source` (hidden, value: `web`)
- `layer` (Layer of interest): `l2_api_mcp` — L2 — Compatibility API & MCP (api.lapisa.io) (default); `l1_archive` — L1 — Versioned Interface Archive; `l3_onprem` — L3 — On-Prem Private Memory; `multi_layer` — Multi-layer / Design Partner
- `email` (Email address, type: `email`, required, maxlength: 254)
- `use_case` (Use case or packages (optional), textarea, maxlength: 1000)

Submit: **Request Early Access**

We store your note only to share Early Access updates and follow up from hello@lapisa.io. Never sold or shared with ad networks. Read our [Privacy Policy](https://lapisa.io/privacy).

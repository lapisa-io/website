---
title: "Quickstart — Lapisa"
description: "Install the Lapisa GitHub App on selected repositories and start getting static dependency compatibility verdicts across Python, JavaScript/TypeScript, and Go."
canonical: "https://lapisa.io/onboarding"
source_html: "onboarding.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Quickstart

# Start with selected repositories.

Install the GitHub App with zero config files. New dependency PRs are detected automatically (~15 seconds via webhook) and reviewed statically.

[Install on GitHub](https://lapisa.io/go/install?src=onboarding) · [Read technical docs](https://lapisa.io/docs)

Three steps

## No config files to commit.

Installing Lapisa pushes no commits, opens no issues, and stays quiet on normal code PRs. Hosted PR reviews are purely static and never run your code.

Free during Public Beta (up to 20 dependency-PR reviews/day per installation, resets 00:00 UTC; need higher limits? just ask). Planned free for open-source projects.

1. **Install on GitHub:** Open the [Lapisa.io GitHub App](https://lapisa.io/go/install?src=onboarding) and pick **Only select repositories**. You can add or remove repositories anytime in GitHub settings.
2. **Confirm defaults in app.lapisa.io:** Sign into [app.lapisa.io](https://app.lapisa.io/dashboard) to keep or adjust Check Run and comment defaults. If you already have open dependency PRs, click **Review now** to test immediately.
3. **Read calm verdicts on PRs:** Incoming dependency PRs from Dependabot, Renovate, custom bots, or contributors are reviewed automatically. Comment `@lapisa-io review` on any open dependency PR whenever you want a fresh check.

- **Python:** Standard manifests and lockfiles including `pyproject.toml`, `requirements*.txt`, `uv.lock`, `poetry.lock`, and `pixi.lock`.
- **JavaScript / TypeScript:** `package.json` with npm, Yarn, pnpm, and Bun lockfiles, plus ESM/CJS entrypoints and `.d.ts` declarations.
- **Go:** `go.mod` and `go.work` updates checked statically with cross-build-tag AST and `go/types` analysis.

Need exact manifest lists, Check Run settings, troubleshooting steps, or coding agent integration? See the [Technical Reference](https://lapisa.io/docs) or [Security & Privacy](https://lapisa.io/security).

## Ready with zero config files.

Full manifest lists, Check Run configuration, troubleshooting FAQ, and coding agent schemas live in [Docs](https://lapisa.io/docs).

[Install on GitHub](https://lapisa.io/go/install?src=onboarding) · [Read technical docs](https://lapisa.io/docs)

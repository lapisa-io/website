---
title: "Pricing & Public Beta Quota — Lapisa"
description: "Lapisa is free during Public Beta ($0/month, up to 20 dependency-PR reviews per installation per day, resetting 00:00 UTC), planned free for public open-source projects, with higher limits available on request."
canonical: "https://lapisa.io/pricing"
source_html: "pricing.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Pricing · Last verified 2026-12-22

# Free during Public Beta. Plain limits, no surprises.

Lapisa Review (Dependency PR Review) is **$0 / month** for both public and private GitHub repositories during Public Beta — up to **20 dependency-PR reviews per installation per day**, resetting at `00:00 UTC`. No credit card, no seat counting, and planned free for public open-source projects.

[Install on GitHub](https://lapisa.io/go/install?src=pricing) · [Open Dashboard](https://app.lapisa.io/dashboard)

Current availability

## What is live today vs. Early Access.

We publish actual limits and status instead of placeholder pricing tiers. Previously known internally as DepIntel; public product name is Lapisa (updated 2026-12-21).

### Public Beta — Lapisa Review (Live)

**Price:** `$0 / month` (no credit card, no seat limits, no per-repo fees).

**Included:** Up to **20 dependency-PR reviews / day** per GitHub App installation, resetting daily at `00:00 UTC`. Covers Python, JavaScript/TypeScript, and Go across public and private repositories, Check Runs (`advisory` or `strict`), PR comments, and `@lapisa-io review`.

**Need more?** Click **Request higher quota** inside [app.lapisa.io](https://app.lapisa.io/dashboard) or email [hello@lapisa.io](mailto:hello@lapisa.io).

### Public Open Source (Long-Term Commitment)

**Price:** Planned **free for public open-source repositories** after Public Beta graduates.

**Why:** Open-source maintainers carry the ecosystem's dependency upgrade load. Static compatibility verdicts help keep Dependabot and Renovate queues moving safely without adding maintainer overhead.

### Lapisa Archive, API & Private Memory (Early Access)

**Status:** Not publicly billed or priced yet. Lapisa Archive (Versioned Interface Archive), Lapisa API (Compatibility API & MCP, planned at `api.lapisa.io`), and self-hosted Lapisa Private Memory deployments are being shaped directly with Early Access teams.

**Register interest:** Use [lapisa.io/platform#early-access](https://lapisa.io/platform#early-access) or `POST https://lapisa.io/interest`.

Quota mechanics

## How the 20 / day quota works.

Quota is tracked transparently per GitHub App installation and shown in [app.lapisa.io](https://app.lapisa.io/dashboard).

- **Unit of measurement:** **1 reviewed dependency PR = 1 unit** per GitHub App installation per UTC calendar day.
- **Reset schedule:** Resets automatically every day at `00:00 UTC`.
- **Non-dependency PRs:** Normal feature, bugfix, and documentation PRs are ignored and consume **0 quota**.
- **Higher limits:** Active organizations and monorepos can request a higher daily cap in one click inside [app.lapisa.io](https://app.lapisa.io/dashboard) or by emailing [hello@lapisa.io](mailto:hello@lapisa.io).
- **Zero lock-in:** Pause any repository in the Dashboard or uninstall the GitHub App anytime; email [hello@lapisa.io](mailto:hello@lapisa.io) to delete active installation records within 7 days.

Pricing FAQ

## Direct answers.

For permissions, static execution guarantees, and AI data boundaries, read [Security & Privacy](https://lapisa.io/security). For agent troubleshooting, see [/support/agent.md](https://lapisa.io/support/agent.md).

### How much does Lapisa cost today?

$0 during Public Beta. Both public and private GitHub repositories are free with no credit card, no seat limits, and no per-repository fees, up to 20 dependency-PR reviews per installation per day (resetting daily at `00:00 UTC`).

### Will Lapisa remain free for open-source projects?

Yes, Lapisa is planned to remain free for public open-source repositories after Public Beta graduates.

### Do normal code pull requests count toward the 20 reviews/day quota?

No. Only dependency-update pull requests reviewed by Lapisa count toward the daily installation quota. Normal feature, refactor, or documentation pull requests are ignored and never consume quota.

### What happens when an installation reaches 20 reviews in one day?

Additional dependency PR reviews wait until the daily reset at `00:00 UTC`, or an admin can request a higher daily limit in one click inside [app.lapisa.io](https://app.lapisa.io/dashboard) (or via [hello@lapisa.io](mailto:hello@lapisa.io)). Lapisa never blocks your merge queue unexpectedly in default `advisory` mode.

### Are paid commercial plans or enterprise SLAs finalized yet?

Not yet. During Public Beta we are measuring real usage and working with Early Access teams on commercial team plans, Lapisa Archive, Lapisa API & MCP (`api.lapisa.io`), and self-hosted Lapisa Private Memory deployments. We will give advance notice before any paid tier is introduced.

## Start free on selected repositories.

Install on selected repositories with zero config files and zero credit card. Need Early Access for Lapisa Archive, Lapisa API, or Lapisa Private Memory? Register at [/platform](https://lapisa.io/platform#early-access).

[Install on GitHub](https://lapisa.io/go/install?src=pricing_closing) · [Read quickstart](https://lapisa.io/onboarding)

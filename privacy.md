---
title: "Privacy Policy — Lapisa"
description: "Plain-English Privacy Policy for lapisa.io, the Lapisa GitHub App, Dashboard (app.lapisa.io), and Early Access interest submissions."
canonical: "https://lapisa.io/privacy"
source_html: "privacy.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Legal · Effective December 20, 2026

# Privacy Policy

What data Lapisa handles across `lapisa.io`, the Lapisa GitHub App, and `app.lapisa.io`: what we store, what we do not store, and how to delete your records.

Sections: [GitHub App & Dashboard](https://lapisa.io/privacy#github-app) · [Website & Early Access](https://lapisa.io/privacy#website-data) · [Subprocessors](https://lapisa.io/privacy#subprocessors) · [Retention & Deletion](https://lapisa.io/privacy#retention)

01 · GitHub App & Dashboard

## Installation, policy, and review telemetry data.

When you install the Lapisa GitHub App on selected repositories or sign into [app.lapisa.io](https://app.lapisa.io/dashboard), we process only the operational records needed to run static PR reviews.

- **What we store:** GitHub installation IDs, selected repository metadata and enable/pause settings, comment and Check Run policies, monitored bot configurations, PR review verdicts and summary evidence, audit/activity logs, daily quota counters, encrypted Dashboard session cookies, and your verified primary email address (`emails: read`) for a one-time welcome email, quota increase follow-ups, and future multi-provider account mapping.
- **What we do not permanently store:** Repository source code is processed ephemerally in memory or temporary workspaces during static analysis rather than stored as a permanent archive. Organization member lists used for Dashboard RBAC (`members: read`) are checked live against the GitHub API and are not persisted in PostgreSQL.
- **No code execution & no model training:** Hosted PR reviews never execute repository code or packages. Private repository usage facts stay isolated per tenant, and Lapisa never trains AI models on your private code or usage data. See full technical boundaries on [Security & Privacy](https://lapisa.io/security).
- **No third-party ad trackers:** Neither `lapisa.io` nor `app.lapisa.io` loads third-party advertising networks, cross-site trackers, or behavioral profiling scripts.

02 · Website & Early Access

## lapisa.io & Early Access requests.

`lapisa.io` runs with a strict `script-src 'none'` Content Security Policy, with zero client-side analytics cookies and zero JavaScript tracking beacons.

- **Early Access submissions (POST /interest):** When you (or a coding agent or script on your behalf) submit Early Access interest via [/platform](https://lapisa.io/platform#early-access) or `POST /interest`, we store your selected `layer`, `email`, optional `use_case` / `notes`, submission `source` label, and timestamp in Cloudflare D1, and send a short confirmation email from [hello@lapisa.io](mailto:hello@lapisa.io).
- **No IP addresses or User-Agents stored in D1:** Our `/interest` endpoint does not write visitor IP addresses, cookies, or User-Agent strings into D1.
- **Install redirects (/go/install) with zero D1 writes:** Clicking an "Install on GitHub" link redirects directly to GitHub without writing rows to D1. Aggregate traffic counts rely solely on standard Cloudflare Edge HTTP metrics.
- **How we use Early Access emails:** Only to send your confirmation note, share relevant Early Access updates, and follow up directly from [hello@lapisa.io](mailto:hello@lapisa.io). We never sell, rent, or trade email lists.

03 · Subprocessors

## Infrastructure partners.

Lapisa uses a small set of infrastructure providers to host the static site, run static analysis, process Early Access email, and deliver GitHub webhooks.

- **Cloudflare (Pages, D1, Email Routing, Email Sending):** Edge routing, DDoS protection, static site hosting (Cloudflare Pages), Early Access request storage (Cloudflare D1), receiving `@lapisa.io` email (Email Routing), and sending confirmation notes from `hello@lapisa.io` (Email Sending).
- **Google Cloud Platform & Vertex AI:** Hosted static analysis worker, PostgreSQL 16 operational database with encrypted disaster-recovery backups (`asia-east1`), and **Google Cloud Vertex AI** for optional primary auxiliary LLM paths under enterprise zero-training terms. When these optional paths run, Vertex AI may receive public package release notes, package API-diff findings, and matched repository paths, line numbers, and short surrounding call context (potentially from private repositories, with zero model training; never a full source mirror; avoid hardcoding secrets on source call lines).
- **GitHub API:** Reading selected repository manifests and source files, verifying organization RBAC, receiving subscribed webhooks, and posting Lapisa Check Runs and PR comments.
- **OpenRouter (shadow evaluation only):** Separate from Vertex AI above, OpenRouter runs only for optional shadow evaluation with zero verdict authority on eligible hosted PR reviews (including private repositories when shadow evaluation is active). Payloads are bounded (≤ 8,000 chars) and contain only package/version metadata, ecosystem, verdict stage and dependency scope, exposure label, finding `(kind, detector)` counts, touched third-party package symbol names (which can indirectly reflect which public package symbols a repository uses), verdict basis/notes, applied rules, and named gaps. They strictly exclude repository names/slugs, repository source files, raw PR bodies, changelog prose, and redacted secrets/tokens. Configured with `provider.data_collection: "deny"` (a provider routing policy, not a separate audited ZDR contract). Full details in [Security & Privacy](https://lapisa.io/security#isolation).

04 · Retention & deletion

## Your records, under your control.

Request an export or deletion of your installation records or Early Access entry anytime.

- **Retention periods:** Operational GitHub App settings and review summaries are kept while your installation is active so Dashboard history and daily quotas work. Early Access entries are kept until the relevant layer launches or you ask us to remove them.
- **Export & deletion timeline:** Email [hello@lapisa.io](mailto:hello@lapisa.io) or [security@lapisa.io](mailto:security@lapisa.io) from your submitted email address or an installation admin address anytime. Active operational records and Early Access entries are deleted within **7 days** of request. Encrypted PostgreSQL disaster-recovery backups age out automatically on their rolling **30-day** retention cycle.
- **Immediate access revocation:** Removing repositories from your GitHub App installation or uninstalling the App on GitHub immediately stops Lapisa from accessing your repositories.

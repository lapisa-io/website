---
title: "Security & Privacy — Lapisa"
description: "Exact 7 GitHub App permissions, 3 webhook events, zero code execution boundary, private tenant isolation, AI model boundaries, and data deletion policy for Lapisa."
canonical: "https://lapisa.io/security"
source_html: "security.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Security & privacy · Updated December 22, 2026

# What Lapisa accesses, and what it refuses to do.

Seven GitHub App permissions, three subscribed webhook events, purely static analysis with zero code execution, private tenant isolation, and clear deletion timelines.

Sections: [Permissions](https://lapisa.io/security#permissions) · [Execution Boundary](https://lapisa.io/security#static-analysis) · [Isolation & AI](https://lapisa.io/security#isolation) · [Infrastructure](https://lapisa.io/security#infrastructure) · [Deletion](https://lapisa.io/security#removal) · [Zero-Egress](https://lapisa.io/security#zero-egress) · [Disclosure](https://lapisa.io/security#contact)

01 · GitHub App scope

## Seven permissions and three webhook events.

The table here matches the live `lapisa-io` GitHub App manifest one-to-one.

**Dashboard Sign-In (User-to-Server OAuth):** Signing into [app.lapisa.io](https://app.lapisa.io/dashboard) uses GitHub App user-to-server OAuth without broad classic scopes like `repo` or `admin:org`. Repository source access is limited strictly to the repositories you select. Organization-level `members: read` is checked live to verify Dashboard admin roles, and account-level `emails: read` reads your verified primary email for a one-time welcome note, quota requests, and future multi-provider sign-in mapping.

| Permission | Scope | Purpose & boundary |
| --- | --- | --- |
| contents: read | Repository | Read dependency manifests, lockfiles, and source files statically to find used package symbols. Read-only source access strictly on repositories you select. |
| checks: write | Repository | Publish the `Lapisa` GitHub Check Run (`advisory` or `strict`). While GitHub's scope technically allows reading checks, other CI check outcomes are never verdict inputs. |
| pull_requests: write | Repository | Post and update the single sticky verdict comment on eligible dependency PRs. Lapisa never merges, approves, or edits PR code. |
| issues: write | Repository | Requested alongside `pull_requests: write` for PR conversation comments and responding to `@lapisa-io review`. GitHub's scope technically permits editing issues; Lapisa only comments on pull requests. |
| members: read | Organization | Verify organization admin roles for Dashboard RBAC. Member lists are checked live against the GitHub API and are not stored in PostgreSQL. |
| emails: read | Account | Read your verified primary email address on Dashboard sign-in to send a one-time welcome note, follow up on quota increase requests, and map accounts cleanly as we add more sign-in providers later. Never sold or shared with ad networks. |
| metadata: read | Repository | Baseline permission required by GitHub for all GitHub Apps. |

### Subscribed webhook events (3)

- **pull_request:** Detect eligible dependency pull requests when opened or updated.
- **issue_comment:** Respond to `@lapisa-io review` commands on open dependency PRs.
- **repository:** Track repository renames, archiving, and deletions. Selected-repository list changes arrive through GitHub's automatic `installation_repositories` event.

02 · Execution boundary

## Zero code execution. Independent of CI.

Hosted PR reviews inspect package surfaces and repository files without running a single line of repository or package code.

- **Static parsing only:** Lapisa statically parses dependency manifests, lockfiles, public package artifacts, and repository import and call sites.
- **Zero command or installer execution:** Lapisa never runs `pip install`, `npm install`, `go build`, test suites, build plugins, or repository scripts.
- **Never reads CI outcomes:** Other CI check outcomes are never verdict inputs. Runtime behavioral changes behind unchanged public signatures remain for your test suite to verify.

03 · Tenant & AI boundary

## Private repository isolation & AI boundaries.

Shared public package data stays separated from private tenant usage facts, and every auxiliary model boundary is stated plainly below.

- **Shared public package cache:** Public package release surfaces from PyPI, npm, and Go modules are cached globally so Lapisa does not re-parse the same public release repeatedly.
- **Strict private tenant isolation:** Private repository usage facts stay isolated per installation/tenant and are never written to shared public layers.
- **Deterministic core + Vertex AI (primary):** Core API-diff and call-site intersection are deterministic static analysis. Primary auxiliary calls run on **Google Cloud Vertex AI** (enterprise data governance, zero model training on customer data) and receive public package release notes, package API-diff findings, and matched repository symbol/call-site context (file path, line, and short surrounding call context when evaluating affected usage; never a full source mirror; avoid hardcoding secrets directly on source call lines).
- **OpenRouter (shadow evaluation only):** Auxiliary shadow evaluation routes run on **OpenRouter** with zero verdict authority on eligible hosted PR reviews (including private repositories when shadow evaluation is active), configured with `provider.data_collection: "deny"` (note that `data_collection: "deny"` is a provider routing policy, not a separate audited ZDR contract). Payloads are bounded (≤ 8,000 chars) and contain only package/version metadata, verdict stage and dependency scope, exposure label, finding `(kind, detector)` counts, touched third-party package symbol names (which can indirectly reflect which public package symbols a repository uses), verdict basis/notes, applied rules, and named gaps. They strictly exclude repository names/slugs, repository source files, raw PR bodies, changelog prose, and redacted secrets/tokens. **Lapisa never trains models on your private repository code or usage data.**

04 · Storage & infrastructure

## Ephemeral source handling, minimal durable state.

Lapisa stores only the operational records needed to run reviews, enforce quotas, show Dashboard activity, and audit verdict accuracy.

- **Edge & compute:** Public web, webhook ingestion, and Dashboard traffic run behind Cloudflare edge (`lapisa.io`, `hooks.lapisa.io`, `app.lapisa.io`), backed by Google Cloud Platform (`asia-east1`).
- **Database & encrypted backups:** PostgreSQL 16 stores installation and repository settings, verdict summaries, activity and audit logs, daily quota counters, and encrypted Dashboard sessions, backed up automatically with encrypted 3-2-1 backups.
- **Ephemeral source processing:** Source files fetched for static analysis are processed ephemerally in memory or temporary workspaces per review rather than kept as a permanent source archive.

05 · Control & deletion

## Pausing, revoking, and deleting records.

Stop reviews or remove access anytime.

- **Pause without revoking:** Toggle any repository or installation off in [app.lapisa.io](https://app.lapisa.io/dashboard) to stop reviews right away.
- **Revoke GitHub access:** Removing a repository revokes source access for that repository immediately. Uninstall the App on GitHub to revoke all remaining installation access.
- **Data deletion timeline:** Email [hello@lapisa.io](mailto:hello@lapisa.io?subject=Lapisa%20tenant%20data%20deletion%20request) from an installation admin address to request tenant deletion. Active operational records and Early Access entries are deleted within **7 days**. Encrypted PostgreSQL disaster-recovery backups age out automatically on their rolling **30-day** retention cycle.

06 · Coming soon

## Runner-side zero-source-egress mode.

A GitHub Action mode that extracts symbol usage inside your own runner and uploads only a reviewable usage manifest via GitHub OIDC is in development and not yet generally available.

If your policy prohibits hosted source read access today, do not install the hosted App. Write to [hello@lapisa.io](mailto:hello@lapisa.io?subject=Lapisa%20zero-source-egress%20updates) for updates, or register for [Lapisa Private Memory](https://lapisa.io/platform#private-memory).

07 · Disclosure & Beta notice

## Security reporting and Public Beta terms.

- **Vulnerability disclosures:** Report security issues responsibly to [security@lapisa.io](mailto:security@lapisa.io) (machine-readable policy at [`/.well-known/security.txt`](https://lapisa.io/.well-known/security.txt)).
- **General, quota, & legal:** Email [hello@lapisa.io](mailto:hello@lapisa.io) for quota increases, Early Access, or deletion requests. Read our [Privacy Policy](https://lapisa.io/privacy) and [Terms of Service](https://lapisa.io/terms).
- **Public Beta notice:** Lapisa is free during Public Beta (up to 20 dependency-PR reviews/day per installation, resets `00:00 UTC`; need higher limits? just ask) as a static review aid on an as-is basis. Planned free for open-source projects. Lapisa does not claim third-party compliance certifications (such as SOC 2 or ISO 27001) during Beta; maintainers remain responsible for final merge decisions and test verification.

---
title: "Terms of Service — Lapisa"
description: "Public Beta Terms of Service for Lapisa static dependency compatibility review (lapisa.io, app.lapisa.io, and the Lapisa GitHub App)."
canonical: "https://lapisa.io/terms"
source_html: "terms.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Legal · Public Beta · Effective December 20, 2026

# Terms of Service

Plain terms governing your use of `lapisa.io`, the Lapisa GitHub App (Lapisa Review), and `app.lapisa.io` during Public Beta.

Sections: [Advisory Evidence](https://lapisa.io/terms#advisory) · [Beta & Quota](https://lapisa.io/terms#beta-quota) · [Ownership & Use](https://lapisa.io/terms#acceptable-use) · [Contact](https://lapisa.io/terms#security-contact)

01 · Scope of service

## As-is static compatibility evidence.

By installing or using Lapisa, you agree that Lapisa provides automated static analysis evidence to assist engineering review, not a guarantee of runtime behavior.

- **Advisory only, no warranty:** Lapisa is provided on an **"as is"** and **"as available"** basis during Public Beta, without express or implied warranties of merchantability, fitness for a particular purpose, or uninterrupted availability.
- **Static boundary:** Hosted PR reviews never execute repository code or packages, and other CI check outcomes are never verdict inputs. A `Safe` verdict reports that no static surface incompatibility was detected within Lapisa's completed checks. It does not prove runtime equivalence behind unchanged signatures or replace your own test suite and review judgment.
- **Limitation of liability:** To the maximum extent permitted by applicable law, Lapisa and its operators are not liable for indirect, incidental, consequential, or lost-profit damages arising from your use of, or reliance on, static verdicts or Beta availability.

02 · Public Beta quota

## Free Beta tier and notice of changes.

Lapisa Review (Dependency PR Review) is free during Public Beta so engineering teams can try static compatibility verdicts on real pull requests first.

- **Daily installation quota:** Free during Public Beta (up to **20 dependency-PR reviews/day** per installation, resets `00:00 UTC`; need higher limits? just ask via [hello@lapisa.io](mailto:hello@lapisa.io)). Planned free for open-source projects.
- **Advance notice before changes:** Quotas, supported ecosystems, and future paid tiers for private commercial usage may evolve as Lapisa graduates from Public Beta. We will give reasonable advance notice on `lapisa.io` and through installation contact channels before changing pricing or reducing Beta quotas.
- **Early Access products:** Submitting interest for Lapisa Archive, Lapisa API (`api.lapisa.io`), or Lapisa Private Memory does not create a binding SLA or purchase obligation for either party.

03 · Ownership & acceptable use

## Your code stays yours.

Installing Lapisa grants temporary, revocable read-only access to repository contents (`contents: read`) on your selected repositories for static analysis, write permissions for Lapisa Check Runs and PR comments (`checks: write`, `pull_requests: write`, `issues: write`), live organization role lookup for Dashboard RBAC (`members: read`), and read-only access to your verified email address (`emails: read`) for account mapping, welcome notes, and quota requests. See [Security & Privacy](https://lapisa.io/security#permissions).

- **Your intellectual property:** You keep full ownership of your repositories, source code, and configurations. Lapisa claims no ownership over your code and never trains models on private repository data.
- **Acceptable use:** You agree not to abuse, overload, or bypass installation quotas, spam the `/interest` endpoint, interfere with other tenants, or use Lapisa to analyze repositories you are not authorized to access.
- **Suspension & termination:** You can stop using Lapisa anytime by pausing repositories in [app.lapisa.io](https://app.lapisa.io/dashboard) or uninstalling the GitHub App. We may rate-limit or suspend installations that violate acceptable use or threaten service stability.

04 · Security & contact

## Vulnerability reporting & questions.

- **Security disclosures:** Report potential vulnerabilities responsibly to [security@lapisa.io](mailto:security@lapisa.io) (see [`/.well-known/security.txt`](https://lapisa.io/.well-known/security.txt) and [Security & Privacy](https://lapisa.io/security)).
- **General & privacy inquiries:** Email [hello@lapisa.io](mailto:hello@lapisa.io) with questions about these terms, or read our [Privacy Policy](https://lapisa.io/privacy) for data export and deletion procedures.

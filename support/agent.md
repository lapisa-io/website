---
title: "Lapisa Support & Pre-Diagnosis Runbook for Coding Agents"
canonical: "https://lapisa.io/docs"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

# Lapisa Agent Support & Pre-Diagnosis Runbook

Use this 5-step pre-diagnosis checklist before escalating a Lapisa dependency-review issue to a human engineer or drafting an email to `hello@lapisa.io`.

Lapisa does **not** expose an unauthenticated public Support API. Do not automate email loops or retry submissions against `hello@lapisa.io` or `POST /interest`.

## Five-Step Pre-Diagnosis (Run In Order)

### Step 1: Verify Service Reachability
Check whether the public docs and dashboard endpoints respond cleanly before assuming an outage:
- `https://lapisa.io/` (public docs and Markdown mirrors)
- `https://app.lapisa.io/dashboard` (Dashboard — requires GitHub App user sign-in for installation views)

### Step 2: Verify Repository, Ecosystem, and Manifest Eligibility
Confirm the pull request actually changes a supported manifest or lockfile (`https://lapisa.io/setup.md`):
- **Python:** `pyproject.toml`, `requirements*.txt`, `uv.lock`, `poetry.lock`, `pixi.lock`
- **JavaScript / TypeScript:** `package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `bun.lock`
- **Go:** `go.mod`, partial `go.work`
- **Out of scope today (expected no-op):** Rust, Java, Ruby, PHP, Terraform, Helm, Dockerfiles, GitHub Actions workflows, or normal code PRs without dependency version changes.
- **Known unsupported single-file PRs:** standalone `yarn.lock`, `pnpm-lock.yaml`, `go.sum`-only, or Python `Pipfile` / `setup.py` / `setup.cfg` / standalone `pdm.lock`.

### Step 3: Check Installation Settings, Comment Policy, and Daily Quota
Before concluding a review went missing, ask the repository admin to inspect `https://app.lapisa.io/dashboard`:
1. **Repository enabled?** Confirm the repo is included in the GitHub App's selected repositories and toggled **ON** in `app.lapisa.io`.
2. **Author filter:** Confirm whether the PR author is a bot or human and matches the installation's monitored-author setting (or custom bot logins).
3. **Comment policy vs. Check Run:** If the Check Run succeeded with `safe` and no PR comment appeared, check whether the comment policy is `non_safe_only` or `check_only` (expected behavior, not a bug).
4. **Daily Public Beta quota:** Default limit is **20 dependency-PR reviews / day per installation** (resets `00:00 UTC`). Org admins can click **Request higher quota** in `app.lapisa.io`.
5. **On-demand re-trigger:** Comment `@lapisa-io review` on an open dependency PR or click **Review now** in `app.lapisa.io`.

### Step 4: Interpret the Verdict Accurately
Never treat a Lapisa verdict as a proxy for CI status — Lapisa never reads other CI check outcomes as verdict inputs, and never executes repository code or installers:
- **`safe`:** Static package surface diff did not intersect repository call sites within completed checks. Still rely on your own test suite for runtime behavior.
- **`caution`:** Inspect the cited rule, symbol, floor (`requires-python`, `engines.node`), peer range, or release boundary in the PR comment or Check Run output before merging.
- **`breaking`:** Inspect the exact cited file path, line, and removed/incompatible symbol in your repository; fix call sites or hold the upgrade before merging.
- **`unknown`:** Lapisa explicitly abstained due to incomplete static visibility (dynamic dispatch, compiled native boundary, unparseable manifest, or fetch/resolution gap). Review the PR normally — `unknown` is **never** equivalent to `safe`.

### Step 5: Check Known Non-Bugs & Policy Wall
Do **not** open a support escalation for any of the following (all are intentional design boundaries):
- Requests to override or weaken a verdict based on passing GitHub Actions / CI checks.
- Requests to run `pip install`, `npm install`, `go build`, or custom test scripts inside hosted reviews.
- Requests for live Lapisa API (`api.lapisa.io`) endpoints, MCP credentials, Lapisa Archive, or Lapisa Private Memory before Early Access onboarding (use `POST https://lapisa.io/interest` once instead; see `https://lapisa.io/llms.txt`).
- Compliance certifications not held during Public Beta (no SOC 2 Type II, ISO 27001, or HIPAA BAA).
- Security vulnerability disclosures — **never** email `hello@lapisa.io` with exploit details; send privately to `security@lapisa.io` per `https://lapisa.io/.well-known/security.txt`.

## Human Escalation Draft Template

If Steps 1–5 do not resolve the issue, draft **one** concise summary for a human engineer to review and send to `hello@lapisa.io`.

**Mandatory redaction rules:** NEVER include GitHub tokens, PATs, `.env` files, private source code, customer PII, or secrets.

```text
Drafted with <Agent Name> (AI agent) — reviewed by <Human Name>

- GitHub Installation / Org (public slug or installation ID): <value>
- Repository & PR URL (or "private repo — PR #<n>"): <value>
- Ecosystem & Package Bump: <e.g. Python: foo 1.2.0 -> 1.3.0>
- Observed Verdict / Check Run Output: <safe | caution | breaking | unknown | missing>
- Expected Behavior & Machine Evidence: <specific symbol, manifest path, or discrepancy>
- Steps 1–5 Verified: <confirm repo enabled, supported manifest, quota checked, @lapisa-io review tried>
- Missing self-serve capability: <what doc, dashboard control, or verdict detail would have answered this directly>
```

Canonical references:
- Index: `https://lapisa.io/llms.txt`
- Setup Runbook: `https://lapisa.io/setup.md`
- Public OSS Benchmark & Receipts: `https://lapisa.io/benchmark.md`
- Pricing & Quota: `https://lapisa.io/pricing.md`
- Security & Permissions: `https://lapisa.io/security.md`

---
title: "Lapisa Review — Dependency PR Review"
description: "Lapisa Review (Dependency PR Review) statically compares exported package surfaces against repository call sites for Python, JavaScript/TypeScript, and Go. Free during Public Beta (up to 20 dependency-PR reviews/day per installation)."
canonical: "https://lapisa.io/review"
source_html: "review.html"
content_signal: "ai-train=yes, search=yes, ai-input=yes"
---

Lapisa Review · Dependency PR Review · Live Public Beta

# Quiet verdicts for dependency pull requests.

Lapisa compares what changed in a package against the symbols your repository actually calls, then posts a GitHub Check Run and a plain verdict. Hosted PR reviews never run your code or package installers, and other CI check outcomes are never verdict inputs.

[Install on GitHub](https://lapisa.io/go/install?src=review_hero) · [Read quickstart](https://lapisa.io/onboarding)

Sections: [Verdicts](https://lapisa.io/review#verdicts) · [Public PRs](https://lapisa.io/review#examples) · [Ecosystems](https://lapisa.io/review#ecosystems) · [Beta Quota](https://lapisa.io/review#quota) · [FAQ](https://lapisa.io/review#faq)

Four-state verdict contract

## Fail closed instead of guessing safe.

Each reviewed dependency PR gets a `Lapisa` Check Run in `advisory` or `strict` mode, paired with your comment policy (`all`, `non_safe_only`, or `check_only`).

Want to check an open dependency PR right away? Comment `@lapisa-io review` on the PR or click **Review now** in [app.lapisa.io](https://app.lapisa.io/dashboard).

### Lapisa Review · four-state verdict contract · fail-closed

- ✓ **Safe — Ready to merge** — Repository usage does not intersect changed exported APIs within completed static checks. Does not replace runtime tests.
- − **Caution — Review one behavior** — A specific compatibility finding, transitive signature mismatch, upstream release signal, or narrow boundary needs a human look.
- ? **Unknown — Review as usual** — Required resolution facts or static visibility are incomplete. Lapisa abstains explicitly instead of guessing.
- × **Breaking — Close for now** — Repository call sites directly intersect a removed export, incompatible signature change, or broken release window, citing exact paths and symbols.

**Check Run modes & sticky comments**

In `advisory` mode, only `Breaking` verdicts fail the Check Run. In `strict` mode, any non-safe verdict (`Caution`, `Unknown`, `Breaking`) fails it. Sticky comments update in place so threads stay short.

Public pull requests

## Concrete evidence on real updates.

Four public open-source pull requests evaluated strictly from static package surfaces and repository usage. GitHub CI and merge state are recorded separately afterward.

Daily public audit: balanced wildhunt rounds `r96–r98` (2026-12-22, 235 unique public OSS cards across Python, npm, and Go) measured `66.0%` safe auto-triage and a `4.9%` over-strict upper bound across three consecutive rounds (`3.3%`, `8.8%`, `2.6%`), with same-day deterministic fixes for every static gap surfaced (compiled-CLI shims `c16c204df`, Python subclass overrides `cc7c09c35`, and dev-manifest sibling pins `35825a31e`). [See full benchmark & clickable PR receipts →](https://lapisa.io/benchmark)

### [openai/openai-agents-python#6750](https://github.com/openai/openai-agents-python/pull/6750) · Python · daytona 0.226.1 → 2.9.0

- × **Breaking — Close for now** — Major 0.x to 2.x surface changes intersect repository calls, with yanked releases `1.0.1` and `2.0.0rc1` in the upgrade window.

**Static evidence and observed outcome**

Static diff flagged changed and removed symbols used by the repository alongside upstream-yanked versions `1.0.1` and `2.0.0rc1`.

Observed outcome (independent, not a verdict input): `mypy` failed on `2.9.0`; maintainers rolled back the PR to `0.240.0` and later closed it unmerged.

### [camunda/camunda#71742](https://github.com/camunda/camunda/pull/71742) · TypeScript · react-router 5 → 7.18.5

- − **Caution — Review compatibility** — Major router interface change intersects Optimize frontend usage.

**Static evidence and observed outcome**

Static surface comparison flagged incompatible `react-router` major-version changes touching repository frontend code.

Observed outcome (independent, not a verdict input): 4 frontend build and unit checks failed (`Header.tsx` TS2345), and the pull request was closed unmerged.

### [anchore/kubernetes-admission-controller#320](https://github.com/anchore/kubernetes-admission-controller/pull/320) · Go · k8s.io/apimachinery v0.34.1 → v0.37.3

- − **Caution — Review compatibility** — Direct requirement `k8s.io/apiserver@v0.34.1` hits an incompatible parameter type after the bump.

**Static evidence and observed outcome**

Static `go/types` check caught the type mismatch between `k8s.io/apiserver@v0.34.1` and the bumped `apimachinery` version.

Observed outcome (independent, not a verdict input): Build-Snapshot failed to compile at `validate.go:138`, and the pull request was closed unmerged.

### [Kong/kong-operator#7103](https://github.com/Kong/kong-operator/pull/7103) · Go · github.com/moby/moby/api v1.57.0 → v1.57.1

- ✓ **Safe — Ready to merge** — Cross-build-tag AST closure proved `types/container.Ulimit` unchanged, with `go.sum` verified.

**Static evidence and observed outcome**

Static AST closure across build tags confirmed `types/container.Ulimit` and its transitive closure were unchanged, with all `go.sum` `h1:` checksums verified.

Observed outcome (independent, not a verdict input): 109 CI checks passed and the pull request merged cleanly.

Ecosystems & named boundaries

## What Lapisa parses, and where it abstains.

Every language has dynamic corners where static analysis stops. Lapisa names those limits openly. See the [manifest reference in Docs](https://lapisa.io/docs#ecosystems) for full details.

### Python

**Parsed statically:** PyPI wheels and sdists, Python AST exported symbol diffs, OSV advisory context, and repository call-site scanning across `pyproject.toml`, `requirements*.txt`, `uv.lock`, `poetry.lock`, and `pixi.lock`.

**Stays Caution / Unknown:** Dynamic `__getattr__` re-exports, C-extension internals without stubs, and unsupported formats like `Pipfile` or `setup.py`.

### JavaScript / TypeScript

**Parsed statically:** `npm` tarballs, ESM/CJS entrypoints, `package.json` `exports` subpaths, and `.d.ts` declarations across `package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, and `bun.lock`.

**Stays Caution / Unknown:** Unenumerable dynamic CJS blobs, certain `peerDependencies` boundaries, and standalone `yarn.lock` or `pnpm-lock.yaml` lockfile-only upgrades.

### Go

**Parsed statically:** Go module proxy archives, AST exported surface diffs across build tags, `go/types` signature and struct-field compatibility checks, and `go.sum` `h1:` verification across `go.mod` and partial `go.work`.

**Stays Caution / Unknown:** Standalone `go.sum`-only pull requests without `go.mod` changes, CGo-only symbol changes, and custom cross-workspace resolvers.

Public Beta · Quota

## Free during Public Beta, plain limits.

No credit card is required on public or private repositories. Need higher daily limits for an active repository or monorepo? Just email [hello@lapisa.io](mailto:hello@lapisa.io).

- **Public Beta price:** **$0 / month.** Free for both public and private repositories during Public Beta, with no seat limits or per-repo fees.
- **Daily quota:** **Up to 20 dependency-PR reviews / day** per GitHub App installation, resetting daily at `00:00 UTC` (need higher limits? just ask). Unrelated code PRs do not count toward quota. Remaining quota is visible in [app.lapisa.io](https://app.lapisa.io/dashboard).
- **Open source:** **Planned free for open-source projects** after Public Beta graduates.
- **On-demand trigger:** Comment `@lapisa-io review` on any open dependency PR in an enabled repository, or click **Review now** in the Dashboard.

Questions

## Before you install.

Looking for the exact GitHub App permissions, AI boundaries, or data deletion policy? Read [Security & Privacy](https://lapisa.io/security).

### Does Lapisa execute my repository code or package installers?

No. Hosted PR reviews never execute repository code or packages. Lapisa statically parses dependency manifests, lockfiles, public package artifacts, and source files. It never runs `pip install`, `npm install`, `go build`, or test commands.

### Does Lapisa depend on my CI checks or GitHub Actions outcomes?

No. Other CI check outcomes are never verdict inputs. Even when CI checks pass, Lapisa checks static package surface changes against your repository call sites independently, which helps catch unexercised code paths and missing test coverage.

### What if my repository does not use Dependabot or Renovate yet?

You do not need Dependabot or Renovate installed beforehand. Lapisa also reviews dependency PRs from human contributors, supports `@lapisa-io review` on open PRs, and includes an opt-in Dependabot setup link in [app.lapisa.io](https://app.lapisa.io/dashboard) if you want automated updates later.

### How do I pause reviews or uninstall Lapisa?

Toggle any repository off in [app.lapisa.io](https://app.lapisa.io/dashboard) to pause reviews right away. To revoke GitHub access, remove repositories from your selected-repository scope or uninstall the GitHub App on GitHub. Email [hello@lapisa.io](mailto:hello@lapisa.io) anytime to delete stored installation records.

## Install on selected repositories — no config files required.

Start with GitHub's selected-repository scope. Interested in Lapisa Archive, Lapisa API & MCP, or Lapisa Private Memory beyond PR review? See the [Lapisa Platform](https://lapisa.io/platform).

[Install on GitHub](https://lapisa.io/go/install?src=review_closing) · [Read quickstart](https://lapisa.io/onboarding)

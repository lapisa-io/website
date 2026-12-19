# Lapisa website

The public home of [Lapisa](https://lapisa.io): a living memory of software
interfaces, delivering calm static dependency decisions across Python,
JavaScript/TypeScript, and Go (`index.html` and `onboarding.html`).

## Local preview

Serve the repository root with any static HTTP server. For example:

```sh
python3 -m http.server 4173
```

Then open `http://localhost:4173`.

## Cloudflare Pages

This is a dependency-free static site.

- Production branch: `main`
- Framework preset: `None`
- Build command: leave blank
- Build output directory: `/`
- Custom domain: `lapisa.io`

Security headers are defined in `_headers`. The domain and contact address are
operated separately through Cloudflare.

## Design

`DESIGN.md` is the source of truth for the visual system, interaction language,
accessibility constraints, and accepted design debt.

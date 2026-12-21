const ORIGIN = "https://lapisa.io";
const CONTENT_SIGNAL = "ai-train=yes, search=yes, ai-input=yes";

const CANONICAL_ROUTES = new Map([
  ["/", { mirrorPath: "/index.md", canonical: `${ORIGIN}/` }],
  ["/index", { mirrorPath: "/index.md", canonical: `${ORIGIN}/` }],
  ["/index.html", { mirrorPath: "/index.md", canonical: `${ORIGIN}/` }],
  ["/review", { mirrorPath: "/review.md", canonical: `${ORIGIN}/review` }],
  ["/review.html", { mirrorPath: "/review.md", canonical: `${ORIGIN}/review` }],
  ["/platform", { mirrorPath: "/platform.md", canonical: `${ORIGIN}/platform` }],
  ["/platform.html", { mirrorPath: "/platform.md", canonical: `${ORIGIN}/platform` }],
  ["/pricing", { mirrorPath: "/pricing.md", canonical: `${ORIGIN}/pricing` }],
  ["/pricing.html", { mirrorPath: "/pricing.md", canonical: `${ORIGIN}/pricing` }],
  ["/compare", { mirrorPath: "/compare.md", canonical: `${ORIGIN}/compare` }],
  ["/compare.html", { mirrorPath: "/compare.md", canonical: `${ORIGIN}/compare` }],
  ["/benchmark", { mirrorPath: "/benchmark.md", canonical: `${ORIGIN}/benchmark` }],
  ["/benchmark.html", { mirrorPath: "/benchmark.md", canonical: `${ORIGIN}/benchmark` }],
  ["/onboarding", { mirrorPath: "/onboarding.md", canonical: `${ORIGIN}/onboarding` }],
  ["/onboarding.html", { mirrorPath: "/onboarding.md", canonical: `${ORIGIN}/onboarding` }],
  ["/docs", { mirrorPath: "/docs.md", canonical: `${ORIGIN}/docs` }],
  ["/docs.html", { mirrorPath: "/docs.md", canonical: `${ORIGIN}/docs` }],
  ["/security", { mirrorPath: "/security.md", canonical: `${ORIGIN}/security` }],
  ["/security.html", { mirrorPath: "/security.md", canonical: `${ORIGIN}/security` }],
  ["/privacy", { mirrorPath: "/privacy.md", canonical: `${ORIGIN}/privacy` }],
  ["/privacy.html", { mirrorPath: "/privacy.md", canonical: `${ORIGIN}/privacy` }],
  ["/terms", { mirrorPath: "/terms.md", canonical: `${ORIGIN}/terms` }],
  ["/terms.html", { mirrorPath: "/terms.md", canonical: `${ORIGIN}/terms` }],
]);

const QVALUE_RE = /^(?:1(?:\.0{0,3})?|0(?:\.[0-9]{0,3})?)$/;

export function prefersMarkdown(acceptHeader) {
  if (!acceptHeader || typeof acceptHeader !== "string") {
    return false;
  }

  let mdQ = null;
  let htmlQ = 0;

  for (const rawRange of acceptHeader.split(",")) {
    const trimmed = rawRange.trim();
    if (!trimmed) continue;

    const parts = trimmed.split(";");
    const mediaType = parts[0].trim().toLowerCase();
    if (mediaType !== "text/markdown" && mediaType !== "text/html") {
      continue;
    }

    let q = 1;
    let valid = true;
    for (let i = 1; i < parts.length; i++) {
      const param = parts[i].trim();
      const eqIdx = param.indexOf("=");
      if (eqIdx === -1) continue;
      const key = param.slice(0, eqIdx).trim().toLowerCase();
      if (key === "q") {
        const val = param.slice(eqIdx + 1).trim();
        if (!QVALUE_RE.test(val)) {
          valid = false;
          break;
        }
        q = Number(val);
        break;
      }
    }

    if (!valid) continue;

    if (mediaType === "text/markdown") {
      mdQ = mdQ === null ? q : Math.max(mdQ, q);
    } else if (mediaType === "text/html") {
      htmlQ = Math.max(htmlQ, q);
    }
  }

  return mdQ !== null && mdQ > 0 && mdQ >= htmlQ;
}

function appendVaryToken(headers, token) {
  const existing = headers.get("Vary");
  if (!existing) {
    headers.set("Vary", token);
    return;
  }
  const tokens = existing
    .split(",")
    .map((t) => t.trim())
    .filter(Boolean);
  const lowerToken = token.toLowerCase();
  if (!tokens.some((t) => t.toLowerCase() === lowerToken)) {
    tokens.push(token);
  }
  headers.set("Vary", tokens.join(", "));
}

export async function onRequest(context) {
  const { request, env } = context;

  if (request.method !== "GET" && request.method !== "HEAD") {
    return context.next();
  }

  const url = new URL(request.url);
  const route = CANONICAL_ROUTES.get(url.pathname);
  if (!route) {
    return context.next();
  }

  const { mirrorPath, canonical } = route;
  const accept = request.headers.get("Accept") || "";

  if (prefersMarkdown(accept) && env && env.ASSETS && typeof env.ASSETS.fetch === "function") {
    const assetRequest = new Request(new URL(mirrorPath, url.origin), {
      method: request.method,
    });
    const assetResp = await env.ASSETS.fetch(assetRequest);

    if (assetResp.ok) {
      const headers = new Headers();
      headers.set("Content-Type", "text/markdown; charset=utf-8");
      headers.set("Vary", "Accept");
      headers.set("Cache-Control", "public, max-age=0, must-revalidate");
      headers.set("Content-Signal", CONTENT_SIGNAL);
      headers.set("X-Content-Type-Options", "nosniff");
      headers.set(
        "Link",
        `<${canonical}>; rel="canonical", </llms.txt>; rel="llms-txt", </.well-known/agent-skills/index.json>; rel="agent-skills"`
      );
      headers.set("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'");
      headers.set("X-Frame-Options", "DENY");
      headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
      headers.set("Permissions-Policy", "camera=(), microphone=(), geolocation=()");

      return new Response(request.method === "HEAD" ? null : assetResp.body, {
        status: 200,
        headers,
      });
    }
  }

  const resp = await context.next();
  const headers = new Headers(resp.headers);
  appendVaryToken(headers, "Accept");
  headers.set("Content-Signal", CONTENT_SIGNAL);
  headers.set(
    "Link",
    `<${ORIGIN}${mirrorPath}>; rel="alternate"; type="text/markdown", </llms.txt>; rel="llms-txt", </.well-known/agent-skills/index.json>; rel="agent-skills"`
  );

  return new Response(request.method === "HEAD" ? null : resp.body, {
    status: resp.status,
    statusText: resp.statusText,
    headers,
  });
}

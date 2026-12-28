const INSTALL_URL = "https://github.com/apps/lapisa-io/installations/new";

const ALLOWED_SRCS = new Set([
  "nav",
  "nav_mobile",
  "nav_drawer",
  "home_hero",
  "home_closing",
  "review_hero",
  "review_closing",
  "platform",
  "pricing",
  "pricing_closing",
  "compare",
  "compare_closing",
  "benchmark",
  "benchmark_closing",
  "onboarding",
  "docs",
  "security",
  "thanks",
  "dashboard",
  "review_detail_nav",
  "review_detail_closing",
  "direct",
]);

const SECURITY_HEADERS = {
  "Content-Security-Policy":
    "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'none'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'",
  "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "X-Content-Type-Options": "nosniff",
  "X-Frame-Options": "DENY",
  "Cache-Control": "no-store",
  "X-Robots-Tag": "noindex, nofollow",
};

export async function onRequest(context) {
  const { request } = context;

  if (request.method !== "GET" && request.method !== "HEAD") {
    return new Response("Method Not Allowed", {
      status: 405,
      headers: {
        ...SECURITY_HEADERS,
        Allow: "GET, HEAD",
        "Content-Type": "text/plain; charset=utf-8",
      },
    });
  }

  const url = new URL(request.url);
  const rawSrc = (url.searchParams.get("src") || "").trim();
  // Normalize against allowlist (counted natively via Cloudflare Edge HTTP Analytics; zero D1 writes).
  void (ALLOWED_SRCS.has(rawSrc) ? rawSrc : "direct");

  return new Response(null, {
    status: 302,
    headers: {
      ...SECURITY_HEADERS,
      Location: INSTALL_URL,
    },
  });
}

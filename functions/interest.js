const ALLOWED_ORIGIN = "https://lapisa.io";
const CANONICAL_PATH = "/interest";
const MAX_BODY_BYTES = 16384;
const LAYER_ALIASES = new Map([
  ["archive", "l1_archive"],
  ["l1", "l1_archive"],
  ["l1_archive", "l1_archive"],
  ["api", "l2_api_mcp"],
  ["api_mcp", "l2_api_mcp"],
  ["api-mcp", "l2_api_mcp"],
  ["l2", "l2_api_mcp"],
  ["l2_api_mcp", "l2_api_mcp"],
  ["private_memory", "l3_onprem"],
  ["private-memory", "l3_onprem"],
  ["l3", "l3_onprem"],
  ["l3_onprem", "l3_onprem"],
  ["all", "multi_layer"],
  ["multi_layer", "multi_layer"],
  ["multi-layer", "multi_layer"],
]);
const PUBLIC_LAYER_NAMES = {
  l1_archive: "archive",
  l2_api_mcp: "api",
  l3_onprem: "private_memory",
  multi_layer: "all",
};
const ALLOWED_SOURCES = new Set(["web", "agent", "cli", "docs"]);
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

function normalizeLayer(raw) {
  const key = raw.trim().toLowerCase();
  if (key === "") {
    return "l2_api_mcp";
  }
  return LAYER_ALIASES.get(key) || null;
}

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

function makeHeaders(extra = {}) {
  return { ...SECURITY_HEADERS, ...extra };
}

function jsonResponse(status, payload, extraHeaders = {}) {
  return new Response(JSON.stringify(payload), {
    status,
    headers: makeHeaders({
      "Content-Type": "application/json; charset=utf-8",
      ...extraHeaders,
    }),
  });
}

function textResponse(status, message, extraHeaders = {}) {
  return new Response(message, {
    status,
    headers: makeHeaders({
      "Content-Type": "text/plain; charset=utf-8",
      ...extraHeaders,
    }),
  });
}

function redirectThanks() {
  return new Response(null, {
    status: 303,
    headers: makeHeaders({ Location: "/thanks" }),
  });
}

async function readBoundedText(request, maxBytes) {
  const declaredLen = request.headers.get("Content-Length");
  if (declaredLen !== null) {
    const parsed = Number(declaredLen);
    if (!Number.isFinite(parsed) || parsed < 0 || parsed > maxBytes) {
      return { ok: false, status: 413 };
    }
  }

  if (!request.body) {
    return { ok: true, text: "" };
  }

  const reader = request.body.getReader();
  const chunks = [];
  let total = 0;

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    total += value.byteLength;
    if (total > maxBytes) {
      try {
        await reader.cancel();
      } catch {
        // ignore cancel errors
      }
      return { ok: false, status: 413 };
    }
    chunks.push(value);
  }

  const combined = new Uint8Array(total);
  let offset = 0;
  for (const chunk of chunks) {
    combined.set(chunk, offset);
    offset += chunk.byteLength;
  }

  return { ok: true, text: new TextDecoder("utf-8").decode(combined) };
}

function asString(value) {
  if (value === undefined || value === null) return "";
  if (typeof value !== "string") return null;
  return value;
}

export async function onRequest(context) {
  const { request, env } = context;

  const reqUrl = new URL(request.url);
  if (reqUrl.origin !== ALLOWED_ORIGIN || reqUrl.pathname !== CANONICAL_PATH) {
    return textResponse(403, "Forbidden.");
  }

  if (request.method !== "POST") {
    return textResponse(405, "Method Not Allowed", { Allow: "POST" });
  }

  const rawContentType = request.headers.get("Content-Type") || "";
  const mediaType = rawContentType.split(";")[0].trim().toLowerCase();
  const isForm = mediaType === "application/x-www-form-urlencoded";
  const isJson = mediaType === "application/json";

  if (!isForm && !isJson) {
    return jsonResponse(415, {
      error:
        "Unsupported Content-Type. Use application/x-www-form-urlencoded or application/json.",
    });
  }

  const origin = request.headers.get("Origin");
  if (isForm) {
    if (origin !== ALLOWED_ORIGIN) {
      return textResponse(403, "Forbidden origin.");
    }
  } else if (origin !== null && origin !== ALLOWED_ORIGIN) {
    return jsonResponse(403, { error: "Forbidden origin." });
  }

  const bodyResult = await readBoundedText(request, MAX_BODY_BYTES);
  if (!bodyResult.ok) {
    return isJson
      ? jsonResponse(413, { error: "Payload too large (max 16384 bytes)." })
      : textResponse(413, "Payload too large (max 16384 bytes).");
  }

  let data;
  if (isForm) {
    const params = new URLSearchParams(bodyResult.text);
    data = {
      layer: params.get("layer") ?? "",
      email: params.get("email") ?? "",
      use_case: params.get("use_case") ?? "",
      notes: params.get("notes") ?? "",
      source: params.get("source") ?? "",
      hp_ref: params.get("hp_ref") ?? "",
    };
  } else {
    try {
      const parsed = JSON.parse(bodyResult.text);
      if (
        !parsed ||
        typeof parsed !== "object" ||
        Array.isArray(parsed)
      ) {
        return jsonResponse(400, { error: "Request body must be a JSON object." });
      }
      data = parsed;
    } catch {
      return jsonResponse(400, { error: "Invalid JSON payload." });
    }
  }

  const honeypot = asString(data.hp_ref);
  if (honeypot === null) {
    return isJson
      ? jsonResponse(400, { error: "Invalid field type." })
      : textResponse(400, "Invalid field type.");
  }
  if (honeypot.trim().length > 0) {
    return isJson
      ? jsonResponse(202, {
          status: "accepted",
          layer: "api",
          message:
            "Recorded for Lapisa Early Access. We will send a short confirmation from hello@lapisa.io.",
        })
      : redirectThanks();
  }

  const rawLayer = asString(data.layer);
  const rawEmail = asString(data.email);
  const rawUseCase = asString(data.use_case);
  const rawNotes = asString(data.notes);
  const rawSource = asString(data.source);

  if (
    rawLayer === null ||
    rawEmail === null ||
    rawUseCase === null ||
    rawNotes === null ||
    rawSource === null
  ) {
    return isJson
      ? jsonResponse(400, { error: "All fields must be strings." })
      : textResponse(400, "Invalid form field types.");
  }

  const storedLayer = normalizeLayer(rawLayer);
  if (!storedLayer) {
    return isJson
      ? jsonResponse(400, {
          error:
            "Invalid layer. Allowed values: archive, api, private_memory, all.",
        })
      : textResponse(400, "Invalid layer selection.");
  }
  const publicLayer = PUBLIC_LAYER_NAMES[storedLayer];

  const emailRaw = rawEmail.trim();
  if (
    emailRaw.length < 5 ||
    emailRaw.length > 254 ||
    !EMAIL_RE.test(emailRaw)
  ) {
    return isJson
      ? jsonResponse(400, { error: "Please provide a valid email address." })
      : textResponse(400, "Please provide a valid email address.");
  }
  const emailNormalized = emailRaw.toLowerCase();

  const useCase = rawUseCase.trim().slice(0, 1000);
  const notes = rawNotes.trim().slice(0, 1000);

  const trimmedSource = rawSource.trim().toLowerCase();
  const source = ALLOWED_SOURCES.has(trimmedSource)
    ? trimmedSource
    : isJson
      ? "agent"
      : "web";

  if (
    !env ||
    !env.INTEREST_DB ||
    typeof env.INTEREST_DB.prepare !== "function"
  ) {
    return isJson
      ? jsonResponse(503, {
          error:
            "Early Access storage is temporarily unavailable. Please email hello@lapisa.io.",
        })
      : textResponse(
          503,
          "Early Access storage is temporarily unavailable. Please email hello@lapisa.io."
        );
  }

  let insertResult;
  try {
    insertResult = await env.INTEREST_DB.prepare(
      "INSERT OR IGNORE INTO interest_requests (layer, email_raw, email_normalized, use_case, notes, source) VALUES (?, ?, ?, ?, ?, ?)"
    )
      .bind(storedLayer, emailRaw, emailNormalized, useCase, notes, source)
      .run();
  } catch {
    return isJson
      ? jsonResponse(500, {
          error:
            "Could not record your request right now. Please email hello@lapisa.io.",
        })
      : textResponse(
          500,
          "Could not record your request right now. Please email hello@lapisa.io."
        );
  }

  const inserted = Number(insertResult?.meta?.changes ?? 0) > 0;
  if (inserted && env.MAILER && typeof env.MAILER.fetch === "function") {
    const sendWelcome = async () => {
      try {
        await env.MAILER.fetch("https://mailer.internal/send-welcome", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            email: emailRaw,
            layer: storedLayer,
            use_case: useCase,
            source,
          }),
        });
      } catch {
        // Keep intake response succeeding if the mail service has a transient error.
      }
    };

    if (typeof context.waitUntil === "function") {
      context.waitUntil(sendWelcome());
    } else {
      await sendWelcome();
    }
  }

  if (isJson) {
    return jsonResponse(202, {
      status: "accepted",
      layer: publicLayer,
      message:
        "Recorded for Lapisa Early Access. We will send a short confirmation from hello@lapisa.io.",
    });
  }

  return redirectThanks();
}

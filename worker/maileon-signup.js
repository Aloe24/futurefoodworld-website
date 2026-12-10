/**
 * FutureFoodWorld – Newsletter-Anmeldung (Cloudflare Worker)
 *
 * Nimmt die Anmeldung von der Landingpage entgegen und legt den Kontakt per
 * Maileon-REST-API an. Maileon verschickt dann die Bestätigungsmail (Double-Opt-in)
 * in der passenden Sprache; das Kontaktfeld "Sprache" (LOCALE) ordnet den Kontakt
 * der Liste "The Brief DE / EN / KR / AR" zu.
 *
 * Benötigte Secrets/Variablen im Worker (Cloudflare → Worker → Settings → Variables):
 *   MAILEON_API_KEY  (Secret)  API-Schlüssel aus Maileon → Einstellungen → Schnittstelle
 *
 * Der API-Schlüssel steht nie im Code und nie auf der Website.
 */

// Sprache der Seite → DOI-Schlüssel der Bestätigungsmail in Maileon
const DOI_MAILINGS = {
  de: "thebriefde",
  en: "thebriefen",
  ko: "thebriefkr",
  ar: "thebriefar",
};

// Nur diese Seiten dürfen Anmeldungen schicken
const ALLOWED_ORIGINS = [
  "https://www.futurefoodworld.com",
  "https://futurefoodworld.com",
  "https://aloe24.github.io",
];

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

function cors(origin) {
  const allowed = ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0];
  return {
    "Access-Control-Allow-Origin": allowed,
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin",
  };
}

function reply(status, body, origin) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", ...cors(origin) },
  });
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: cors(origin) });
    }
    if (request.method !== "POST") {
      return reply(405, { ok: false, error: "method" }, origin);
    }
    if (!ALLOWED_ORIGINS.includes(origin)) {
      return reply(403, { ok: false, error: "origin" }, origin);
    }
    if (!env.MAILEON_API_KEY) {
      return reply(500, { ok: false, error: "config" }, origin);
    }

    let data;
    try {
      data = await request.json();
    } catch {
      return reply(400, { ok: false, error: "format" }, origin);
    }

    const email = String(data.email || "").trim().toLowerCase();
    const lang = String(data.lang || "").trim().toLowerCase();
    const consent = data.consent === true;
    const honeypot = String(data.website || ""); // verstecktes Feld gegen Bots

    if (honeypot) return reply(200, { ok: true }, origin); // Bots still ignorieren
    if (!EMAIL_RE.test(email) || email.length > 254) {
      return reply(400, { ok: false, error: "email" }, origin);
    }
    if (!DOI_MAILINGS[lang]) return reply(400, { ok: false, error: "lang" }, origin);
    if (!consent) return reply(400, { ok: false, error: "consent" }, origin);

    const params = new URLSearchParams({
      permission: "1",          // noch keine Erlaubnis – erst nach Klick in der Bestätigungsmail
      sync_mode: "1",           // vorhandene Kontakte aktualisieren
      doi: "true",
      doiplus: "false",
      doimailing: DOI_MAILINGS[lang],
      src: `website-${lang}`,
      subscription_page: origin + "/" + (lang === "en" ? "" : (lang === "ko" ? "kr" : lang) + "/"),
    });

    const url =
      "https://api.maileon.com/1.0/contacts/email/" +
      encodeURIComponent(email) +
      "?" + params.toString();

    const res = await fetch(url, {
      method: "POST",
      headers: {
        "Authorization": "Basic " + btoa(env.MAILEON_API_KEY),
        "Content-Type": "application/vnd.maileon.api+json; charset=utf-8",
        "Accept": "application/vnd.maileon.api+json",
      },
      body: JSON.stringify({ standard_fields: { LOCALE: lang } }),
    });

    if (res.ok) return reply(200, { ok: true }, origin);

    // Details nur im Worker-Log, nicht an den Browser
    console.log("Maileon error", res.status, await res.text());
    return reply(502, { ok: false, error: "upstream" }, origin);
  },
};

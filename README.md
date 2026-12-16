# futurefoodworld-website

Statische Website von Future Food World, ausgeliefert über GitHub Pages.
Vorschau: https://aloe24.github.io/futurefoodworld-website/

## Stand

- Live: EN (`/`), KR (`/kr/`), AR (`/ar/`) seit 16.12.2026; DE (`/de/`) weiterhin versteckt (`noindex`).
- Styleguide wie im Newsletter "The Brief": Anton (Überschriften), Roboto (Text), #222222, Magenta #cb0b82, Gelb #f5cb01, Linien #dddddd.
- Platzhalter (gelb markiert): Impressum-Angaben, Datenschutzerklärung.
- Anmeldeformular: angebunden über `js/signup.js`; solange `SIGNUP_ENDPOINT` leer ist, zeigt es nur den Hinweis "Anmeldung in Kürze".

## Newsletter-Anmeldung (Landingpage → Anmeldedienst → Maileon)

Ablauf: Formular auf `/`, `/de/`, `/kr/`, `/ar/` → Cloudflare Worker (`worker/maileon-signup.js`) → Maileon-API legt den Kontakt mit Double-Opt-in an.

| Seite | Kontaktfeld Sprache | Bestätigungsmail (DOI-Schlüssel) | Liste |
|---|---|---|---|
| `/` | `en` | `thebriefen` (Id 43) | The Brief EN |
| `/de/` | `de` | `thebriefde` (Id 42) | The Brief DE |
| `/kr/` | `ko` | `thebriefkr` (Id 44) | The Brief KR |
| `/ar/` | `ar` | `thebriefar` (Id 45) | The Brief AR |

Einrichtung (einmalig):

1. Maileon → *Einstellungen → Schnittstelle (API)*: API-Schlüssel anlegen, Rechte für Kontakte.
2. Kostenloses Cloudflare-Konto → *Workers & Pages → Create → Worker*, Name z. B. `ffw-signup`. Inhalt von `worker/maileon-signup.js` einfügen, *Deploy*.
3. Worker → *Settings → Variables and Secrets → Add*: Typ **Secret**, Name `MAILEON_API_KEY`, Wert = API-Schlüssel. Der Schlüssel steht nie im Code, im Repo oder im Chat.
4. Worker-Adresse (`https://ffw-signup.<konto>.workers.dev`) in `js/signup.js` bei `SIGNUP_ENDPOINT` eintragen.
5. DOI-Mailings 42–45 in Maileon aktivieren, dann Testanmeldung (nur auf Freigabe).

Schutz: Nur Anfragen von `futurefoodworld.com`, `www.futurefoodworld.com` und `aloe24.github.io` werden angenommen; Einwilligung ist Pflicht; ein verstecktes Feld fängt einfache Bots ab. Die Datenschutzerklärung muss Maileon und Cloudflare nennen.

## Pfade, die stabil bleiben müssen

Der Newsletter verweist direkt auf diese Adressen. Sie dürfen nicht umbenannt oder verschoben werden:

- `https://futurefoodworld.com/css/fonts/Anton-Regular.ttf` (Newsletter-Schrift)
- `https://futurefoodworld.com/css/fonts/Roboto-VariableFont_wdth,wght.ttf` (Newsletter-Schrift)
- `https://www.futurefoodworld.com/de` (Logo-Link im Newsletter)

## Umstellung der Domain bei GoDaddy (offen, nur nach Freigabe durch Arne)

Ausgangslage am 9.12.2026: Domain und Nameserver bei GoDaddy (`ns47/ns48.domaincontrol.com`).

| Eintrag | Heute | Neu |
|---|---|---|
| `www` CNAME | `custom-domains.chatgpt.site` | `aloe24.github.io` |
| `@` A (Apex) | `172.66.3.26`, `162.159.143.30` (ChatGPT/Cloudflare) | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |
| `@` AAAA (optional) | – | `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153` |

Nicht anfassen: MX (`mailstore1/smtp.secureserver.net`), SPF-TXT (`v=spf1 include:secureserver.net -all`), TXT `T4785336` und alle Einträge für `newsletter.futurefoodworld.com` (Maileon-Versanddomäne).

Reihenfolge:

1. Vorher: Impressum und Datenschutz vollständig, Anmeldedienst eingerichtet und getestet, `noindex` entfernt.
2. In GitHub unter *Settings → Pages → Custom domain* `www.futurefoodworld.com` eintragen (legt die Datei `CNAME` an).
3. Bei GoDaddy die DNS-Einträge wie oben ändern; die verbundene Domain bei ChatGPT danach lösen.
4. Warten, bis GitHub das Zertifikat ausgestellt hat, dann *Enforce HTTPS* einschalten.
5. Prüfen: Startseite, `/de`, beide Schriftdateien unter `/css/fonts/` (mit und ohne `www`), Newsletter-Vorschau in Maileon, Testanmeldung je Sprache.

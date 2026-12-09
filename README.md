# futurefoodworld-website

Statische Website von Future Food World, ausgeliefert über GitHub Pages.
Vorschau: https://aloe24.github.io/futurefoodworld-website/

## Stand

- Noch nicht live: `noindex` ist gesetzt, die Domain zeigt weiterhin auf die alte Seite bei ChatGPT.
- Styleguide wie im Newsletter "The Brief": Anton (Überschriften), Roboto (Text), #222222, Magenta #cb0b82, Gelb #f5cb01, Linien #dddddd.
- Platzhalter (gelb markiert): Impressum-Angaben, Datenschutzerklärung, Maileon-Anmeldeformular.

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

1. Vorher: Impressum und Datenschutz vollständig, Anmeldeformular eingebaut, `noindex` entfernt.
2. In GitHub unter *Settings → Pages → Custom domain* `www.futurefoodworld.com` eintragen (legt die Datei `CNAME` an).
3. Bei GoDaddy die DNS-Einträge wie oben ändern; die verbundene Domain bei ChatGPT danach lösen.
4. Warten, bis GitHub das Zertifikat ausgestellt hat, dann *Enforce HTTPS* einschalten.
5. Prüfen: Startseite, `/de`, beide Schriftdateien unter `/css/fonts/` (mit und ohne `www`), Newsletter-Vorschau in Maileon.

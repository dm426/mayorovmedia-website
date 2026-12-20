# QA-Harness Mayorov Media (V1-Baseline / V2)

Wiederverwendbar für V1 (`docs/`) und V2 (`v2/dist/`). Ausgabe immer nach `v2/TEST_EVIDENCE/<LABEL>/`.

## Voraussetzungen
- Node 22, Playwright (global, nur Chromium unter `/opt/pw-browsers`), `npm install` in `v2/qa` (axe-core, lighthouse, node-html-parser).
- Lokale Instanz: `python3 -m http.server 8101 --bind 127.0.0.1 --directory docs` (V1) bzw. `--directory v2/dist` (V2, z. B. Port 8102).

## Gesamtlauf
```bash
# V1: lokale Kopie für Formular-/Crawl-/Responsive-/A11y-Tests, Live-Site nur lesend für Lighthouse/Privacy/Security
DOCROOT=../../docs bash v2/qa/run-all.sh http://127.0.0.1:8101 v1 https://mayorovmedia.com
# V2 (ohne Live-URL; Lighthouse lokal – NICHT mit GitHub-Pages-Werten vergleichbar)
DOCROOT=../dist DIST_DIR=$PWD/v2/dist bash v2/qa/run-all.sh http://127.0.0.1:8102 v2
```
Einzelskripte: `node <script>.js <BASE_URL> <LABEL> [EVIDENCE_DIR] [--flags]` (oder ENV `BASE_URL`, `LABEL`, `EVIDENCE_DIR`).

| Skript | Inhalt | Wichtige Flags |
|---|---|---|
| functional.js | TC-01…TC-40 (Adapter-basiert) | `--adapter=adapters/v2.js`, `--only=TC-01,TC-17` |
| crawl.js | Status, Redirects, Links/Anker, SEO-Meta, hreflang, JSON-LD, alt, Orphans, Sitemap | `--mode=status`, `--delay=200`, `--docroot=…`, `--canonical-origin=https://mayorovmedia.com` |
| responsive.js | 11 Breiten × Schlüsselseiten, Overflow, Touch-Ziele (2.5.8), fixierte Leisten | `--pages=pages.json`, `--widths=…`, `--no-shots` |
| a11y.js | axe-core WCAG 2.2 AA + Tab-Reihenfolge, Fokus, Skip-Link, reduced motion, 200 % Zoom | `--pages=…` |
| perf.js | Lighthouse mobil+desktop, Median aus N Läufen (LABOR) | `--runs=2`, `--forms=mobile,desktop`, `--pages=…` |
| privacy.js | Requests/Cookies/Storage je Szenario (Erstbesuch, Ablehnen, Akzeptieren, Sprache, Video, Formular) | – |
| security-passive.js | Header, Mixed Content, Schlüssel im Quelltext, SRI, noopener, Docroot-Dateien | `--docroot=…` |

## Sicherheitsregeln im Code
- `lib/common.js#guardContext`: Requests an `web3forms.com` werden **immer** abgefangen (Mock `{success:true}` bzw. Abbruch für TC-14), GA/GTM abgebrochen, sonstige Fremd-POSTs blockiert. Jede abgefangene Nutzlast wird in `functional/TC-xx.json` gespeichert (`access_key` geschwärzt).
- `functional.js` verweigert die Ausführung gegen `mayorovmedia.com`.
- `privacy.js` bricht alle Google-Messendpunkte ab (nur `gtag.js` darf nach „Akzeptieren“ laden).

## Adapter-Schnittstelle (für `adapters/v2.js`)
Siehe Kopf von `adapters/v1.js`. Pflicht: `meta{bookingPath{de,en,es}, minSubmitDelayMs, capabilities{services,endTime,multiDay,grossShown,unknownLocation}}`,
`open, choosePackage(key), togglePhotos(on), chooseService(svc), fillEvent(data)→{applied,unsupported}, fillContact(data), setConsent(on), goToSummary,
getSelection→{package,photos,service,eventType}, getSummary→{text,pkgText,photosText,totalText,net,gross,hiddenTotal}, getFormValues, getValidation,
submit, getConfirmation, getFormMessage, tamperPrice, switchLanguage(lang), serviceEntryPoints[], videoPages, videoTileSelector, lightboxSelector, testModeCheck`.
Wizard-Navigation (Weiter/Zurück) gehört in den Adapter (`fillEvent`, `fillContact`, `goToSummary`, `submit` navigieren bei Bedarf selbst).

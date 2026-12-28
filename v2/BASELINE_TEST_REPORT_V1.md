# BASELINE_TEST_REPORT_V1.md – Ausgangslage der produktiven Website (V1)

Dieser Bericht dokumentiert den Zustand von V1 **vor** jeder Änderung. V1 (`docs/` auf `main`, https://mayorovmedia.com) wurde dabei nicht verändert. Die Rohdaten liegen in `TEST_EVIDENCE/v1/`, die inhaltliche Prüfung in `TEST_EVIDENCE/v1/CONTENT_REVIEW_V1.md`. Die Defekte V1-001…023 sind mit Priorität und V2-Status im `BUG_REGISTER.md` geführt.

Stand: 20.12.2026 · Testobjekt V1 = `docs/` (byte-identisch zur Live-Site https://mayorovmedia.com) · Harness: `v2/qa/` (wiederverwendbar für V2)

## 1. Umgebung

| Komponente | Version / Wert |
|---|---|
| OS | Ubuntu 24.04.5 LTS, Linux 6.18.44 (Cloud-Container) |
| Browser | Chromium 158.0.8127.88 (Chrome for Testing, headless) – **einziger verfügbarer Browser** |
| Node / Playwright | Node 22.23.5 / Playwright 1.63.0 |
| Lighthouse / axe-core / node-html-parser | 12.8.2 / 4.14.1 / 9.0.22 |
| Lokale V1-Kopie | `python3 -m http.server 8101 --directory docs` (Python 3.13.18) |
| Netzwerk | Ausgehend über Egress-Proxy mit TLS-Neuterminierung (wirkt sich auf TLS-/Header-/TTFB-Aussagen zur Live-Site aus, s. u.) |

Sicherheitsregeln eingehalten: Kein echtes Formular abgesendet. Alle 16 Formular-Übermittlungen der Funktionstests wurden im Browser abgefangen und gemockt (0 erreichten api.web3forms.com; Nutzlasten in `functional/TC-xx.json`, `access_key` geschwärzt). Gegen die Live-Site nur lesende GETs (Status-Crawl mit 200 ms Pause, Lighthouse 34 Seitenaufrufe, Datenschutz-/Header-Beobachtung). Keine Last- oder aktiven Sicherheitstests.

**Nebenwirkung (offen gemeldet):** Im ersten Lauf von `privacy.js` (ca. 00:36 UTC) wurde nach „Alle akzeptieren“ der Endpunkt `www.google.com/measurement/conversion` (first_visit) vom damaligen Filter nicht erfasst. Bis zu 2 Google-Mess-Pings aus einem Wegwerf-Browser können dadurch die GA-Property G-H5TB2QVDC5 erreicht haben. Der Filter ist korrigiert; im zweiten Lauf wurden alle Google-Messendpunkte nachweislich abgebrochen (`privacy.md`).

## 2. Was lief – Ergebnisse je Suite

| Suite | Ziel | Ergebnis | Rohdaten |
|---|---|---|---|
| Funktional TC-01…40 | lokal :8101 | **25 Pass · 13 Fail · 1 Blocked · 1 Nicht anwendbar** | `functional-results.{json,md}`, `functional/` |
| SEO-Crawl voll | lokal | 78 URLs (67 Sitemap) alle 200; 0 high, 0 medium, 2 low, 5 info | `seo-crawl.{json,md}` |
| Status-Crawl | live | 78 URLs alle 200, 0 Befunde; http→https und www→Apex per 301, `/buchen`→`/buchen/` 301, Unbekanntes→404 | `seo-crawl-live.{json,md}` |
| Responsive | lokal | 11 Seiten × 11 Breiten = 121 Prüfungen: 0 × Overflow, 0 × Touch-Ziel-Verstoß (WCAG 2.5.8 inkl. Abstands-Ausnahme), 0 × Überlagerung durch fixierte Leiste | `responsive-results.{json,md}`, `responsive/` (JPEG) |
| A11y axe | lokal | 14 Seiten + 3 Zustände: 1 Regel verletzt (color-contrast, 19 Knoten, 9 Seiten/Zustände); „incomplete“ (manuell prüfen): color-contrast über Bildern/Videos, aria-prohibited-attr (3, Startseite) | `a11y-results.{json,md}` |
| A11y Skript | lokal | 6 Pass · 3 Info (Tab-Reihenfolge erreicht alle Felder + Absenden; Fokus sichtbar; Skip-Link; lang; reduced motion; 200 %-Zoom ohne Overflow) | dto. |
| Performance (LABOR) | live | 8 Seiten × mobil/desktop × 2 Läufe (Median), s. Abschnitt 4 | `perf-live.{json,md}`, `lighthouse-live/` |
| Datenschutz | live | vor Einwilligung nur freeprivacypolicy.com; nach Ablehnen kein Google; Vimeo erst nach Klick | `privacy.{json,md}` |
| Sicherheit passiv | live + docroot | 0 high · 3 medium · 6 low · 6 info | `security-passive.{json,md}` |

## 3. Bestätigte V1-Defekte und Lücken (vorläufige IDs)

Schwere: H hoch · M mittel · N niedrig. „Lücke“ = Anforderung aus dem Briefing, die die V1-Strecke funktional nicht abbildet.

| ID | Schwere | Befund | Reproduktion (kurz) | Quelle |
|---|---|---|---|---|
| V1-001 | M | Leeres/unvollständiges Absenden: keine sichtbare Markierung der Pflichtfelder; nur native Browser-Blase am ersten Feld, in Browser- statt Seitensprache (Headless: Englisch) | /buchen/ → 4 s warten → „Buchung anfragen“ → 7 ungültige Felder, 0 visuell markiert, kein aria-invalid | TC-08 |
| V1-002 | M | Nach Zurück-Navigation zeigen Zusammenfassung und Buchen-Balken einen falschen Preis: Auswahl 8h + Fotos wird wiederhergestellt, Summe bleibt „1.490 €“ (Soll 2.390 €); Feld „Ort“ geht verloren (autocomplete=off). Korrigiert sich erst beim nächsten change-Event (gesendete Summe war im Test danach korrekt 2.390) | Ganztag + Fotos + Felder → /datenschutz/ → Zurück | TC-16 |
| V1-003 | M | Sprachwechsel verwirft alle Eingaben inkl. Paket/Fotos (Sprachlinks ohne Parameter) | /buchen/ ausfüllen, 8h+Fotos → „EN“ → /en/booking/ mit 4h, alle Felder leer | TC-15 |
| V1-004 | M | Preis wird clientseitig berechnet und übermittelt; Manipulation im DOM landet in der Anfrage („Summe netto: 1 EUR“ neben „Paket Kompakt – 890 €“) | DevTools: data-price=1 / hidden „Summe netto“ ändern → absenden | TC-21 |
| V1-005 | M (Lücke) | „Nur Fotografie“ nicht buchbar: Fotos nur als +400-€-Zusatz, ein Videopaket ist Pflicht (4h vorausgewählt, nicht abwählbar) | /buchen/ | TC-24, TC-30 |
| V1-006 | M (Lücke) | Einstieg von „Eventfotograf“ (DE und EN) ohne Foto-Vorauswahl; CTAs verlinken parameterlos auf /buchen/. „Konferenz“ passt nur zufällig, weil „Konferenz / Kongress“ für alle der Standardwert ist | /eventfotograf-frankfurt/ → „Paket buchen“ | TC-36 |
| V1-007 | M (Lücke) | Kein Hinweis auf Einsatzgebiet, Anfahrt oder sonstige Zusatzkosten in der Buchungsstrecke (nur „zzgl. MwSt.“); Ort Hamburg ergibt denselben Festpreis ohne Hinweis | Ort „Elbphilharmonie, Hamburg“ | TC-22, TC-29 |
| V1-008 | M (Lücke) | Individuelles Projekt: Strecke zeigt bei Art „Anderes“ weiter einen Paketpreis. Alternative ohne Preis nur über das Kontaktformular der Startseite | Art des Events = „Anderes“ | TC-26 |
| V1-009 | N (Lücke) | Keine Endzeit/Dauer, kein Event über Mitternacht, keine mehrtägigen Events (ein Datumsfeld, nur „Beginn“) | Beginn 22:00 + 8h → kein Hinweis auf den Folgetag | TC-23, TC-27 |
| V1-010 | N (Lücke) | Konferenz: keine konferenzspezifischen Angaben (Bühnen/Sessions, Livestream, Aufzeichnung) | Art = Konferenz → 0 neue Felder | TC-25 |
| V1-011 | N | Kurzfristiges Event (morgen) wird ohne jeden Hinweis zu Verfügbarkeit/Kurzfristigkeit angenommen | Datum = morgen | TC-07 |
| V1-012 | M | Kontrast „(optional)“-Kennzeichnung 3,29:1 (#8d8d94 auf #fff, 12,9 px) < 4,5:1 (WCAG 1.4.3) – Buchung DE/EN/ES und Kontaktformular Startseite DE/EN/ES; Lighthouse-A11y 97 auf diesen Seiten | axe color-contrast | a11y |
| V1-013 | N | Mobil-LCP (Labor) 3,8–4,6 s auf /eventfilm-frankfurt/ und /projekte/ (Schwelle 2,5 s). LCP-Bild ist ein JPEG mit 2400×1600 bzw. 1600×900 px ohne responsive Varianten (Audits uses-responsive-images, modern-image-formats) | Lighthouse mobil | perf |
| V1-014 | M | Sicherheits-Header fehlen auf allen geprüften Seiten: HSTS, CSP, X-Frame-Options/frame-ancestors, Referrer-Policy, Permissions-Policy, X-Content-Type-Options (GitHub Pages erlaubt keine eigenen Header). Beobachtet über den Egress-Proxy, Gegenprobe von außen nötig, besonders für HSTS | `curl -I https://mayorovmedia.com/` | security |
| V1-015 | M | web3forms-Access-Key öffentlich im Seiten-JSON (`#mm-cfg`, 393d…6da9) auf allen Formularseiten. Bei web3forms so vorgesehen; Domain-Beschränkung im Konto prüfen, da sonst Spam über den Key möglich ist. Key wurde nicht verwendet | Quelltext | security |
| V1-016 | N | Externes Skript ohne SRI: freeprivacypolicy cookie-consent.js 4.2.0 (versioniert, SRI wäre möglich); gtag.js (dynamisch, SRI nicht praktikabel) | Quelltext | security |
| V1-017 | N (DSGVO prüfen) | Vor jeder Einwilligung wird www.freeprivacypolicy.com kontaktiert (Consent-Skript, IP-Übermittlung an Dritte) | Erstbesuch | privacy |
| V1-018 | N | Consent- und GA-Cookies ohne Secure-Flag (cookie_consent_*, _ga, _ga_*, _gcl_au) | Cookies nach Akzeptieren | privacy |
| V1-019 | N | Lightbox: Esc schließt nicht, solange der Fokus im Vimeo-iframe liegt (showModal setzt den Fokus dort). Schließen-Button funktioniert und gibt den Fokus zurück. **Nur mit Cloudflare-Challenge im iframe beobachtet; mit echtem Player zu bestätigen** | Video-Kachel → Esc | TC-38 |
| V1-020 | N | E-Mail ohne TLD („max@example“) wird akzeptiert (HTML5-Standard) | TC-09 Fall 4 | TC-09 |
| V1-021 | N | EN/ES-Paketwerte enthalten das deutsche „(2 Std.)“; der Betreff ist in allen Sprachen deutsch. Betrifft nur die interne Mail | Nutzlast TC-33/34 | TC-33/34 |
| V1-022 | N (Beobachtung) | Mobil (iPhone-13-Emulation): Cookie-Banner deckt beim Erstbesuch 62 % der Viewport-Höhe ab | /buchen/ mobil | TC-20 |
| V1-023 | Info | /imprint/ und /blog-1/ sind Client-Weiterleitungen per meta refresh statt 301; sie sind nicht verlinkt und tragen einen Canonical | Docroot-Abgleich | crawl |

Bestanden (Auszug): korrekte Paket-Vorauswahl über ?paket=, alle 6 Preiskombinationen netto korrekt (Brutto wird nicht angezeigt), robuste Parameterbehandlung (ungültiger Parameter / XSS-Versuch → 4h-Standard), Doppelklick-Schutz (1 Übermittlung bei 3 Klicks + Enter), Netzwerkfehler mit verständlicher Meldung und erhaltenen Daten, internationale Telefonnummern, Sonderzeichen/3000 Zeichen ohne Fehler, Bestätigung in DE/EN/ES, definiertes Reload-Verhalten (sauberer Reset), Tastaturbedienung vollständig, keine Tracker vor Einwilligung oder nach Ablehnung, Vimeo erst nach Klick (dnt=1), keine defekten Links/Anker, hreflang reziprok, JSON-LD gültig, keine Bilder ohne alt.

## 4. Kennzahlen Performance (LABOR, Lighthouse 12.8.2, Median aus 2 Läufen, live)

Labordaten mit simuliertem Throttling, keine Felddaten. INP ist eine Feldmetrik; TBT dient als Labor-Ersatz. Der Messweg lief über den Egress-Proxy.

| Seite | Mobil Perf / LCP / CLS / TBT | Desktop Perf / LCP | KB / Requests (mobil) | A11y/BP/SEO |
|---|---|---|---|---|
| / | 98 / 2337 ms / 0 / 36 ms | 99 / 931 ms | 869 / 29 | 97/100/100 |
| /buchen/ | 97,5 / 2548 / 0 / 18 | 100 / 482 | 240 / 10 | 97/100/100 |
| /eventfilm-frankfurt/ | 87 / 4103 / 0,002 / 5 | 99 / 929 | 848 / 10 | 100/100/100 |
| /eventfotograf-frankfurt/ | 98 / 2333 / 0 / 5 | 100 / 588 | 1682 / 20 | 100/100/100 |
| /konferenz-video-frankfurt/ | 97 / 2553 / 0,003 / 0 | 100 / 543 | 614 / 13 | 100/100/100 |
| /projekte/ | 87 / 4047 / 0 / 2 | 100 / 794 | 1664 / 15 | 100/100/100 |
| /en/ | 98 / 2326 / 0 / 30 | 100 / 735 | 868 / 29 | 97/100/100 |
| /es/ | 98,5 / 2316 / 0,002 / 44 | 99,5 / 743 | 868 / 29 | 97/100/100 |

TTFB (server-response-time) lag in allen Läufen bei 14–57 ms. FCP mobil 0,9–1,1 s. Häufige Audits unter 0,9: uses-long-cache-ttl (GitHub Pages, max-age=600), render-blocking-resources, modern-image-formats, uses-responsive-images.

## 5. Blockiert / nicht getestet

| Punkt | Grund | Voraussetzung / Risiko / später |
|---|---|---|
| Firefox, WebKit/Safari, echte iOS-/Android-Geräte | Nur Chromium installiert, `playwright install` untersagt | Mobilprüfung nur als Chromium-Emulation (iPhone 13 / Breiten). Risiko: Safari-spezifische Fehler bei date/time-Inputs, `:has()`, `dialog`, `backdrop-filter`. Später: BrowserStack/echte Geräte |
| TC-38 Videowiedergabe | Vimeo liefert dem Headless-Browser eine Cloudflare-Bot-Challenge (HTTP 401). Der Harness blockiert zudem fremde POSTs | Lightbox, iframe (dnt=1), Schließen und Fokus-Rückgabe sind geprüft. Wiedergabe in einem echten Browser manuell prüfen |
| End-to-End-Zustellung der Anfrage (web3forms → Postfach, Spamfilter, Antwortmail) | Echtes Absenden auf V1 verboten | Risiko: Zustellfehler unentdeckt. Später: V2 mit Test-Key/Testpostfach |
| Felddaten (CrUX, INP) | Nicht verfügbar im Labor | PageSpeed Insights / Search Console prüfen |
| TLS-Zertifikat und HSTS des Origins | Egress-Proxy terminiert TLS neu, Header-Stripping nicht ausgeschlossen | Extern prüfen (SSL Labs, securityheaders.com) |
| Screenreader (NVDA/VoiceOver), manuelle WCAG-Prüfung | Nicht automatisierbar | axe deckt nur einen Teil ab. „Incomplete“-Kontraste über Bildern und aria-prohibited-attr (Startseite) manuell prüfen |
| Native Validierungstexte auf Deutsch | Headless-Chromium mit englischer Oberfläche | Mit deutschem Browser manuell gegenprüfen |
| Last-/Penetrationstests | Laut Auftrag untersagt | – |
| TC-30 Dienstleistungswechsel | Nicht anwendbar: V1 hat keine Leistungsauswahl | Mit V2-Adapter erneut ausführen |

## 6. Wiederholung

```bash
python3 -m http.server 8101 --bind 127.0.0.1 --directory docs &
DOCROOT=../../docs bash v2/qa/run-all.sh http://127.0.0.1:8101 v1 https://mayorovmedia.com
```

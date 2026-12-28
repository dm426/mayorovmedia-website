# TEST_REPORT.md – Testbericht Website V2

**Datum:** 20.12.2026. Erstellt nach Briefing Abschnitt 24.


## Test-URL (privat)

Die komplette Testversion ist als **private Vorschau** abgelegt:
https://claude.ai/artifact/7SDaA43Ux2FjQptA5yx7AB

- Nur für den Inhaber sichtbar (nicht öffentlich, nicht indexierbar, zusätzlich `noindex` und gelber Testbalken).
- Formulare laufen im Testmodus: Es wird nichts versendet.
- Vimeo-Videos spielen in dieser Vorschau nicht ab (fremder Videodienst, in der Vorschau gesperrt). Die eigenen Vorschauclips laufen.
- Alternativ lokal: `cd v2/dist && python3 -m http.server 8102`, dann http://127.0.0.1:8102 öffnen.

## Umgebung

| Komponente | Wert |
|---|---|
| Betriebssystem | Ubuntu 24.04 (Cloud-Container), Linux 6.18 |
| Browser | Chromium 158 (headless, Playwright 1.63). **Einziger verfügbarer Browser.** Mobilgeräte nur als Emulation (iPhone 13, Breiten 320–414 px, Querformat 844 × 390) |
| Werkzeuge | Node 22, Playwright 1.63, Lighthouse 12.8.2, axe-core 4.14.1, eigener Crawler |
| Bildschirmgrößen | 320, 360, 375, 390, 414, 768, 1024, 1280, 1440, 1920, 2560 px; Querformat Handy 844 × 390 und Tablet 1024 × 768 |
| V1 | `docs/` lokal (:8101) und live https://mayorovmedia.com (nur lesend) |
| V2 | `v2/dist` lokal (:8102), Testmodus (noindex, kein Versand, kein Analytics) |
| Testdaten | ausschließlich synthetisch („QA Test …“, `qa-test@example.com`) |

## Gesamtergebnis

| | Pass | Fail | Blocked | Partial | Not tested |
|---|---|---|---|---|---|
| Funktionstests V1 (Baseline) | 25 | 13 | 1 | – | 1 N/A |
| **Funktionstests V2** | **39** | **0** | **1** | – | – |
| **Journeys V2** | **15** | **0** | – | **1** | – |
| **Zusatzprüfungen V2** | **5** | **0** | – | – | – |
| **Summe V2 (61 Testfälle)** | **59** | **0** | **1** | **1** | – |

Zusätzlich gibt es für V2 die Suiten ohne Einzelfall-Zählung: Responsive (121 Prüfungen, 0 Fehler), Accessibility (0 axe-Verstöße), Datenschutz (0 Befunde), Crawl (0 Fehler, 25 SEO-Hinweise low) und Sicherheit (nur hostingbedingte Header-Befunde).

**Nicht getestet** (Gründe in `REGRESSION_TEST_REPORT_V2.md`):
- Firefox/Safari/echte Geräte
- echter Screenreader
- echter Mailversand
- Felddaten

## Einzelergebnisse
Jeder Testfall ist mit ID, Soll, Ist, Status und Nachweis aufgeführt:
- **`MASTER_QA_CHECKLIST.md`**: alle 40 TC (V1 und V2), 16 Journeys, 5 Zusatzprüfungen, nicht automatisierbare Punkte
- `TEST_EVIDENCE/v2/functional-results.md`: Schritte, Soll/Ist je TC
- `TEST_EVIDENCE/v2/functional/TC-xx.json/.jpg`: gesendete Daten und Screenshot je TC
- `CUSTOMER_JOURNEY_REPORT.md`, `TEST_EVIDENCE/v2/journeys/`
- `TEST_EVIDENCE/v2/extra-checks.md`, `TEST_EVIDENCE/v2/extra/`

## Offene Fehler
**Keine offenen technischen Fehler der Stufen P0, P1 oder P2 in V2.**

Offen bleiben:
- hostingbedingte Punkte (Server-Header, Meta-Refresh-Weiterleitungen)
- P3-Hinweise (lange Titles/Descriptions, /buchen/ mobil ~0,5 s langsamer als V1)
- Geschäfts- und Rechtsentscheidungen (`BUSINESS_DECISIONS.md`)

Siehe `BUG_REGISTER.md` Abschnitt D.

## Launch-Blocker (nicht technisch)
- BD-01 verbindlich/unverbindlich
- BD-02 gültige Anschrift
- BD-12 Konferenzpreise
- BD-16 Nutzungsrechte
- BD-25 Datenschutzerklärung an V2 anpassen (rechtliche Prüfung)
- Test auf echten Geräten/Browsern
- eine echte Testanfrage nach Freigabe

Siehe `LAUNCH_CHECKLIST.md`.

## Berichte im Überblick

| Datei | Inhalt |
|---|---|
| `QA_IMPLEMENTATION_REPORT.md` | jede Briefing-Anforderung mit Lösung, Test und Status |
| `CHANGELOG_V2.md` | alle Änderungen V1 → V2 |
| `BASELINE_TEST_REPORT_V1.md` | Ausgangsmessung V1 |
| `REGRESSION_TEST_REPORT_V2.md` | Endlauf V2, Regressionen, Nicht-Getestetes |
| `BUG_REGISTER.md` | alle Fehler mit Priorität, Ursache, Korrektur, Retest |
| `MASTER_QA_CHECKLIST.md` | alle Testfälle (automatisch erzeugt) |
| `PERFORMANCE_COMPARISON.md` | Ladezeiten V1 ↔ V2 |
| `ACCESSIBILITY_REPORT.md` | Barrierefreiheit |
| `SEO_AUDIT_REPORT.md` | Crawl und SEO |
| `CUSTOMER_JOURNEY_REPORT.md` | 16 Nutzerprofile |
| `V1_V2_COMPARISON.md` | Vorher/Nachher mit Screenshots |
| `BUSINESS_DECISIONS.md` | offene Entscheidungen BD-01…25 |
| `LAUNCH_CHECKLIST.md` | was vor einem Livegang zu tun ist |
| `TEST_EVIDENCE/` | alle Rohdaten, Screenshots, Logs |

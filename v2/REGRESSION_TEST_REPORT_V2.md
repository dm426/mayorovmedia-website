# REGRESSION_TEST_REPORT_V2.md – Testphase C: alle Tests auf V2 wiederholt

**Endlauf:** 20.12.2026, ca. 12:29–12:48 UTC, über `qa/run-all.sh` gegen den fertigen Build.
- Build: `MM_ENV=test`, 79 Seiten, Preisprüfung „OK“.
- Ziel: lokaler Testserver `http://127.0.0.1:8102`.
- Nachweise: `TEST_EVIDENCE/v2/`.
- Wiederholen: siehe `qa/README.md` bzw. Abschnitt „Wiederholung“ unten.

## Ergebnis des Endlaufs

| Suite | Ergebnis | Vergleich V1 | Datei |
|---|---|---|---|
| Funktionstests TC-01…40 | **39 Pass · 0 Fail · 1 Blocked** (TC-38 Videowiedergabe: Vimeo antwortet dem Testbrowser mit 401) | 25 Pass · 13 Fail · 1 Blocked · 1 N/A | `functional-results.md` |
| Customer Journeys J-01…16 | **15 Pass · 1 Partial** (J-15 Screenreader nur strukturell) · 0 JavaScript-Fehler | in V1 nicht abbildbar | `journeys.md` |
| Zusatzprüfungen E-01…05 | **5 Pass** (Einstellungen, Widerruf, erneuter Besuch, Querformat, Spamschutz) | – | `extra-checks.md` |
| Responsive 11 Seiten × 11 Breiten | **121 Prüfungen: 0 Overflow, 0 zu kleine Touch-Ziele, 0 Überlagerungen** | gleich | `responsive-results.md` |
| Accessibility (axe, 14 Seiten + 3 Zustände) | **0 Verstöße**; Skript 6 Pass / 2 Info | 1 Regel (Kontrast) | `a11y-results.md` |
| Performance (Lighthouse, 8 Seiten, mobil + desktop) | mobil 91–96, desktop 99,5–100, CLS ≤ 0,002 | mobil 76,5–99 (lokal) | `perf-local.md`, `PERFORMANCE_COMPARISON.md` |
| SEO-Crawl | 105 URLs alle 200; 0 defekte Links; 25 lange Titles/Descriptions (low); noindex auf allen Seiten (Testmodus, gewollt) | 78 URLs, 2 low | `seo-crawl.md`, `SEO_AUDIT_REPORT.md` |
| Datenschutz | **keine Befunde**: 0 Drittanbieter vor Einwilligung, nach Ablehnen und beim Ausfüllen; Vimeo erst nach Klick | freeprivacypolicy vor Einwilligung | `privacy-local.md` |
| Sicherheit (passiv) | 2 medium / 4 low (nur Server-Header, Hosting) / 4 info | 3 medium / 6 low | `security-passive-local.md` |
| Preisprüfung im Build | OK – keine abweichenden Beträge | – | `price_audit.txt` |

## Regressionen, die während Phase C gefunden wurden
Alle sind behoben und im Endlauf erneut getestet. Details stehen in `BUG_REGISTER.md`, Abschnitt B.

| ID | Prio | Regression / Fehler | Gefunden durch | Status |
|---|---|---|---|---|
| V2-001 | P1 | Absenden ohne Prüfung ausgeblendeter Schritte | TC-06 (Nutzlast „Leistung: [undefined]“) | Fixed and verified |
| V2-002 | P1 | Skriptfehler bei Browser-Zurück nach Bestätigung | TC-35 | Fixed and verified |
| V2-003 | P2 | Event-Art geht beim Sprachwechsel verloren | TC-15 | Fixed and verified |
| V2-004 | P2 | Kostenhinweis erst spät sichtbar | TC-29 | Fixed and verified |
| V2-005 | P2 | Einwilligung beim Sprachwechsel verloren | TC-15 | Fixed and verified |
| V2-006 | P2 | Preisfelder der Mail nicht eindeutig | TC-17 | Fixed and verified |
| V2-007 | P2 | Sporadischer Browserfehler beim Seitenwechsel | J-02, J-09, J-11 | Fixed and verified |
| V2-008 | P2 | Kontrast „(optional)“ | axe | Fixed and verified |
| V2-009 | P3 | Konferenz: Event-Art nicht vorbelegt | J-05 | Fixed and verified |
| V2-011 | P2 | Cookie-Einstellungen immer aufgeklappt | Sichtprüfung der Vorschau | Fixed and verified (E-01) |

## Nicht getestet / blockiert (mit Grund, Risiko, Nachholen)

| Punkt | Grund | Risiko | Nachholen |
|---|---|---|---|
| Firefox, Safari, Edge, WebKit; echte iPhones/Android | In der Testumgebung nur Chromium | Darstellungs- und Datumsfeld-Unterschiede, v. a. Safari iOS | Vor Launch manuell auf echten Geräten (`LAUNCH_CHECKLIST.md` §6) |
| Echter Screenreader | nicht verfügbar | Ansagen können abweichen | NVDA/VoiceOver-Durchlauf |
| TC-38 Videowiedergabe | Vimeo blockiert den Testbrowser (401) | gering (Einbettung wie V1) | im echten Browser abspielen |
| Echter Mailversand der Anfrage | Testmodus sendet absichtlich nichts; echter Versand braucht Freigabe | Zustellung/Spamordner unbekannt | eine Testanfrage nach Freigabe (`LAUNCH_CHECKLIST.md` §3) |
| Felddaten (INP, CrUX), LCP live | nur nach Livegang | LCP knapp über 2,5 s möglich | PageSpeed Insights nach Livegang |
| Server-Header von außen | Hosting GitHub Pages | HSTS/Clickjacking-Schutz fehlt | Hosting-Entscheidung |

## Wiederholung

```bash
cd v2/src && python3 build.py                                   # Testmodus, Preisprüfung
cd ../dist && python3 -m http.server 8102 --bind 127.0.0.1 &   # lokaler Testserver
cd ../qa && DOCROOT=../dist DIST_DIR=../dist bash run-all.sh http://127.0.0.1:8102 v2
python3 make-master-checklist.py                                 # MASTER_QA_CHECKLIST.md neu erzeugen
```

**Regel:** Während eines Testlaufs nicht neu bauen. Der Build löscht `dist/`, und die laufenden Tests werden dadurch unbrauchbar.

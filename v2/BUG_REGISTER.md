# BUG_REGISTER.md – Fehlerregister V1 und V2

Stand: 20.12.2026. Aufbau nach Briefing Abschnitt 22.

**Priorität**

| Stufe | Bedeutung |
|---|---|
| P0 | Totalausfall, Datenverlust oder Rechtsverstoß, Livegang unmöglich |
| P1 | Kernfunktion (Anfrage, Preis) falsch, Kunde kann scheitern |
| P2 | Spürbares Problem mit Umweg |
| P3 | Kosmetik, Hinweis |

**Umgebung, sofern nicht anders angegeben**
- Chromium 158 headless (Playwright 1.63), Linux.
- V1: lokal `docs/` auf :8101.
- V2: lokal `v2/dist` auf :8102.

Nachweise:
- `TEST_EVIDENCE/v1/` und `TEST_EVIDENCE/v2/`
- Testfall-Nachweise: `TEST_EVIDENCE/<v>/functional/TC-xx.*`

**Status-Werte** (Briefing Abschnitt 24):
- Fixed and verified
- Implemented, verification pending
- Partially fixed
- Not reproducible
- Business decision required
- Legal review required
- Deferred
- Not applicable

---

## A. Fehler aus der V1-Ausgangsmessung → Status in V2

Ausführliche Reproduktion: `BASELINE_TEST_REPORT_V1.md`, Abschnitt 3.

| ID | Prio | URL | Befund (kurz) | Ursache | Korrektur in V2 | Retest V2 | Status |
|---|---|---|---|---|---|---|---|
| V1-001 | P2 | /buchen/ | Leeres Absenden: keine sichtbare Markierung der Pflichtfelder, nur Browser-Blase in Browsersprache | nur native HTML-Validierung | Eigene Prüfung je Schritt: rote Markierung, `aria-invalid`, Fehlertext in Seitensprache, Fokus auf erstes fehlerhaftes Feld | TC-08 Pass | Fixed and verified |
| V1-002 | P1 | /buchen/ | Nach „Zurück“ falscher Preis in Zusammenfassung (1.490 statt 2.390 €), Ort geht verloren | Summe nur bei change-Event berechnet | Zustand in sessionStorage; Summe wird beim Laden und bei `pageshow` neu berechnet | TC-16 Pass | Fixed and verified |
| V1-003 | P2 | /buchen/ → EN | Sprachwechsel verwirft alle Eingaben | Sprachlinks ohne Zustand | Zustand (inkl. Einwilligung) bleibt beim Sprachwechsel erhalten; Typ-Werte sprachneutral (Schlüssel) | TC-15 Pass | Fixed and verified |
| V1-004 | P1 | /buchen/ | Manipulierter Preis (1 €) landet in der Anfrage | Preis clientseitig berechnet und übernommen | Preis wird nur aus der zentralen Preistabelle neu berechnet. Bei Unstimmigkeit „auf Anfrage“, kein manipulierter Betrag. Endgültiger Preis immer erst im Angebot | TC-21 Pass | Fixed and verified (Hinweis: Eine statische Seite kann serverseitig nicht prüfen. Der Mitarbeiter prüft den Preis im Angebot.) |
| V1-005 | P1 | /buchen/ | „Nur Fotografie“ nicht anfragbar | Videopaket Pflicht | Schritt 1 Leistungsauswahl inkl. „Eventfotografie“ | TC-24, TC-30, J-03 Pass | Fixed and verified |
| V1-006 | P2 | /eventfotograf-frankfurt/ | Einstieg ohne Foto-Vorauswahl | CTA ohne Parameter | Alle Leistungs-CTAs mit `?leistung=…` | TC-36 Pass | Fixed and verified |
| V1-007 | P2 | /buchen/ | Kein Hinweis auf Anfahrt / Einsatzgebiet | fehlender Text | Einsatzgebiet-Abfrage, Hinweis bei „außerhalb Rhein-Main“, Kostenhinweis im Seitenkasten | TC-22, TC-29, J-10 Pass | Fixed and verified (Kostenhöhe: BD-05) |
| V1-008 | P2 | /buchen/ | „Anderes“ zeigt trotzdem Paketpreis | keine Variante ohne Preis | Leistung „Individuelles Projekt“ → „Preis auf Anfrage“ | TC-26, J-11 Pass | Fixed and verified |
| V1-009 | P3 | /buchen/ | Keine Endzeit, kein mehrtägiges Event | Feld fehlte | Endzeit, „mehrtägig“ mit Enddatum, Hinweis über Mitternacht | TC-23, TC-27, J-06 Pass | Fixed and verified |
| V1-010 | P3 | /buchen/ | Keine Konferenz-Angaben | Feld fehlte | Konferenz-Extras: Bühnen, Livestream, Aufzeichnung, Interviews | TC-25, J-05 Pass | Fixed and verified |
| V1-011 | P3 | /buchen/ | Kurzfristiges Datum ohne Hinweis | fehlender Text | Hinweis bei Datum ≤ 7 Tage („Ihr Event findet sehr bald statt … rufen Sie bei Eile gern zusätzlich an“) | TC-07 Pass | Fixed and verified (Frist: BD-07) |
| V1-012 | P2 | /buchen/, Kontakt | Kontrast „(optional)“ 3,29:1 | `opacity:.7` | Farbe #55555c (≈ 7:1) | axe 0 Verstöße | Fixed and verified |
| V1-013 | P2 | /eventfilm-frankfurt/, /projekte/ | Mobil-LCP 4–7 s | große JPEGs ohne Varianten | WebP-Varianten 640/1024/1600 mit srcset | perf: LCP −38 % / −55 % | Fixed and verified (Labor). LCP ≤ 2,5 s erst live messbar |
| V1-014 | P2 | alle | Sicherheits-Header fehlen | GitHub Pages erlaubt keine Header | CSP + Referrer-Policy per `<meta>`. HSTS/X-Frame-Options nur über Hoster/CDN | security: medium bleibt | Partially fixed (Hosting-Entscheidung, `LAUNCH_CHECKLIST.md` §6) |
| V1-015 | P2 | Formularseiten | Web3Forms-Key öffentlich | so vorgesehen | Im Testmodus leer. Domain-Beschränkung im Konto prüfen | Quelltext-Prüfung | Business decision required (Inhaber prüft Konto) |
| V1-016 | P3 | alle | Externes Skript ohne SRI | freeprivacypolicy | Fremdskript entfernt (eigenes Banner); gtag nur nach Einwilligung | privacy Pass | Fixed and verified |
| V1-017 | P2 | alle | Vor Einwilligung Kontakt zu freeprivacypolicy.com | Fremdskript | Eigenes Banner, 0 Drittanbieter-Requests vor Einwilligung | privacy Pass | Fixed and verified · Legal review required (Datenschutzerklärung anpassen) |
| V1-018 | P3 | alle | Cookies ohne Secure-Flag | Fremdskript/GA | Einwilligung in localStorage statt Cookie; GA-Cookies setzt Google | privacy | Partially fixed |
| V1-019 | P3 | Video-Lightbox | Esc schließt nicht, wenn Fokus im Video-iframe | `showModal()` fokussiert das iframe | Fokus beim Öffnen auf „Schließen“. Nach Klick ins Video bleibt der Browser-Grenzfall | TC-38: Esc schließt=true, Fokus zurück | Fixed and verified (Schließen). Die Wiedergabe selbst bleibt blockiert: Vimeo 401 im Headless-Browser |
| V1-020 | P3 | Formulare | E-Mail ohne TLD akzeptiert | HTML5-Standard | Eigene Prüfung verlangt Domain mit Endung (z. B. „.de“) | TC-09 Pass | Fixed and verified |
| V1-021 | P3 | EN/ES | Deutsche Paketwerte und Betreff in EN/ES-Mails | Werte nicht übersetzt | Interne Mail bewusst einheitlich deutsch, inkl. Feld „Sprache“. Kundensicht übersetzt | TC-33/34 Pass | Fixed and verified (Absicht dokumentiert) |
| V1-022 | P2 | mobil | Cookie-Banner deckt 62 % des Bildschirms | Fremdbanner | Kompaktes Banner am unteren Rand | TC-20 Pass, responsive 0 Überlagerungen | Fixed and verified |
| V1-023 | P3 | /imprint/, /blog-1/ | Meta-Refresh statt 301 | GitHub Pages | unverändert (nicht verlinkt, Canonical gesetzt) | crawl info | Deferred (Hosting) |

## B. In V2 während der Tests gefundene und behobene Fehler

| ID | Prio | URL | Reproduktion | Erwartet | Tatsächlich (vorher) | Ursache | Korrektur | Retest | Status |
|---|---|---|---|---|---|---|---|---|---|
| V2-001 | **P1** | /buchen/ | Direkt `#schritt-6` aufrufen, Einwilligung setzen, „Anfrage senden“ | Absenden blockiert, Rücksprung zum ersten fehlerhaften Schritt | Anfrage ging durch mit „Leistung: [undefined]“ und vergangenem Datum | Prüfung übersprang Felder in ausgeblendeten Schritten | `active()` prüft nur noch innerhalb des Schritts; beim Absenden werden alle Schritte geprüft | TC-06, TC-08, TC-13 Pass | Fixed and verified |
| V2-002 | P1 | /buchen/ | Bis Schritt 7 → Bestätigung → Browser-Zurück | Kein Fehler, Bestätigung bzw. Formular sauber | JavaScript-Fehler, Formular blieb hängen | Bestätigungskasten liegt außerhalb des Formulars; Suche nur im Formular | Suche im ganzen Dokument | TC-35, J-01 Pass | Fixed and verified |
| V2-003 | P2 | /buchen/ → /en/booking/ | Event-Art wählen → Sprache wechseln | Auswahl bleibt | Event-Art leer | Optionswerte waren übersetzte Texte | Sprachneutrale Schlüssel (`konferenz`, `messe` …) | TC-15, J-08, J-09 Pass | Fixed and verified |
| V2-004 | P2 | /buchen/ | Schritt 1 ansehen | Hinweis „zzgl. MwSt., Fahrtkosten“ sichtbar | Hinweis erst in Schritt 3 | fehlender Text im Seitenkasten | `cost_note` DE/EN/ES im Seitenkasten | TC-29 Pass | Fixed and verified |
| V2-005 | P2 | /buchen/ | Einwilligung setzen → Sprachwechsel | Einwilligung bleibt | Einwilligung zurückgesetzt | Einwilligung bewusst nicht gespeichert | Einwilligung im Formularzustand gespeichert (Spam-Felder weiterhin nicht) | TC-15 Pass | Fixed and verified |
| V2-006 | P2 | /buchen/ | Anfrage senden → Feld Preis in Nutzlast | Netto und Brutto getrennt, eindeutig | Ein kombiniertes Textfeld | Format | Felder „Summe netto/brutto laut Formular“, „Preishinweis“ | TC-17 Pass | Fixed and verified |
| V2-007 | P2 | alle | Seitenwechsel in Chromium | Keine Fehler in der Konsole | „InvalidStateError: Transition was aborted“ als unbehandelter Fehler | CSS `@view-transition` aus V1; Browser bricht Übergang ab | Übergangs-Promises abgefangen; da weiterhin sporadisch (J-11), Seitenübergang in V2 ganz entfernt | Alle 16 Journeys ohne JS-Fehler | Fixed and verified |
| V2-008 | P2 | Kontakt/Buchung | Kontrast „(optional)“ | ≥ 4,5:1 | 3,29:1 (aus V1 übernommen) | `opacity` | feste Farbe | axe 0 | Fixed and verified (= V1-012) |
| V2-009 | P3 | Leistung Konferenz | `?leistung=konferenz` | Event-Art „Konferenz“ vorbelegt | leer | fehlende Vorbelegung | `presetType()` | TC-25, J-05 Pass | Fixed and verified |
| V2-010 | P3 | Startseite, mobil | Header-Button „Projekt anfragen“ suchen | sichtbar | auf ≤ 760 px ausgeblendet | Absicht: unterer Buchen-Balken ersetzt ihn | keine Korrektur, Journey angepasst | J-13 Pass | Not applicable (Design-Absicht) |
| V2-011 | P2 | alle (Cookie-Hinweis) | Erstbesuch, Banner ansehen | Nur Text + 3 Knöpfe; Einstellungen erst nach Klick auf „Einstellungen“ | Häkchen „Notwendig/Statistik“ sofort sichtbar, Banner höher als nötig (mobil mehr verdeckt) | CSS `.cc-prefs{display:grid}` überschrieb das `hidden`-Attribut; Test E-01 prüfte nur den Zustand nach dem Klick | `.cc-prefs[hidden]{display:none}`; E-01 prüft jetzt auch „vorher zugeklappt“ | E-01, responsive (Endlauf) | Fixed and verified |

## C. Fehler der Testwerkzeuge (kein Website-Fehler, der Vollständigkeit halber)

| ID | Befund | Korrektur |
|---|---|---|
| QA-01 | Adapter klickte Radio-Labels mit falschem Locator. `check()` kann nicht abwählen | Locator relativ, Klick statt `check()` |
| QA-02 | Adapter wählte keine Leistung → TC-06/11/13 scheiterten | Standard „Eventfilm 4h“ wie in V1 |
| QA-03 | Cookie-Banner-Knöpfe nicht erkannt → 120 Überlagerungs-Fehlalarme | `data-consent`-Attribute |
| QA-04 | Adapter setzte immer Rhein-Main → TC-22 (Hamburg) Fail | Einsatzgebiet aus PLZ abgeleitet |
| QA-05 | axe-Einbindung durch eigene CSP blockiert | Test-Browser mit `bypassCSP` (nur im Test) |
| QA-06 | TC-40 ohne `DIST_DIR` gestartet → Fail | korrekt gestartet → Pass |
| QA-07 | Testlauf während Neubau → unzuverlässige Ergebnisse | Lauf verworfen und wiederholt. Regel: kein Neubau während eines Testlaufs |
| QA-08 | **Nebenwirkung:** Im ersten Datenschutz-Lauf gegen die Live-Site können bis zu 2 Google-Analytics-Pings aus einem Test-Browser gesendet worden sein | Filter korrigiert. Kein weiterer Versand nachweisbar. Offen gemeldet |

## D. Offene Fehler V2 (Stand Abschluss)
- Keine offenen P0/P1/P2-Fehler.
- Offen bleiben:
  - V1-014 (Header, Hosting)
  - V1-015 (Konto-Einstellung)
  - TC-38 Videowiedergabe (Retest mit echtem Browser)
  - V1-023 (Hosting)
  - /buchen/ mobil +0,45 s LCP gegenüber V1 lokal (P3, `PERFORMANCE_COMPARISON.md`)

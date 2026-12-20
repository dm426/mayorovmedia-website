# MASTER_QA_CHECKLIST.md – alle Testfälle mit Ergebnis V1 und V2

Automatisch erzeugt am 20.12.2026 aus `TEST_EVIDENCE/` mit `qa/make-master-checklist.py`. Nichts in dieser Liste ist geschätzt; jede Zeile verweist auf eine Ergebnisdatei. Status: Pass · Fail · Blocked (nicht durchführbar, Grund angegeben) · Partial · Not tested · N/A.

## Gesamtübersicht

| Bereich | V1 (Baseline) | V2 (Regression) | Quelle |
|---|---|---|---|
| Funktionstests TC-01…40 (Briefing 12) | Blocked 1 · Fail 13 · Not applicable 1 · Pass 25 | Blocked 1 · Pass 39 | `functional-results.json` |
| Customer Journeys J-01…16 (Briefing 21) | Not tested (V1 bildet 6 Profile nicht ab) | Partial 1 · Pass 15 | `v2/journeys.json` |
| Zusatzprüfungen E-01…05 (Briefing 13/18/19) | Not tested | Pass 5 | `v2/extra-checks.json` |
| Accessibility axe (Briefing 16) | 1 Regel verletzt | 0 Regeln verletzt (14 Seiten + 3 Zustände); Skriptprüfungen Info 2 · Pass 6 | `a11y-results.json` |
| Responsive 320–2560 px (Briefing 13) | 0 Fehler | 121 Prüfungen: Overflow 0, Touch-Ziele <24 px 0, Überlagerung 0 | `responsive-results.json` |
| Performance Lighthouse (Briefing 15) | siehe `PERFORMANCE_COMPARISON.md` | siehe `PERFORMANCE_COMPARISON.md` | `perf-local.json` |
| SEO-Crawl (Briefing 17) | 0 high | siehe `SEO_AUDIT_REPORT.md` (noindex = Testmodus) | `seo-crawl.json` |
| Datenschutz (Briefing 18) | Befunde V1-017/018 | siehe `privacy-local.md` | `privacy-local.json` |
| Sicherheit passiv (Briefing 19) | 3 medium | siehe `security-passive-local.md` | `security-passive-local.json` |

## Funktionstests TC-01…TC-40

| ID | Testfall | V1 | V2 | Ist V2 (gekürzt) | Nachweis |
|---|---|---|---|---|---|
| TC-01 | Einstieg Kompakt → richtiges Paket | Pass | Pass | Link buchen/?leistung=eventfilm&paket=2h → /buchen/?leistung=eventfilm&paket=2h#schritt-2; gewählt=2h, Summe="890 €" | functional/TC-01.json |
| TC-02 | Einstieg Halbtag → richtiges Paket | Pass | Pass | Link buchen/?leistung=eventfilm&paket=4h → /buchen/?leistung=eventfilm&paket=4h#schritt-2; gewählt=4h, Summe="1.490 €" | functional/TC-02.json |
| TC-03 | Einstieg Ganztag → richtiges Paket | Pass | Pass | Link buchen/?leistung=eventfilm&paket=8h → /buchen/?leistung=eventfilm&paket=8h#schritt-2; gewählt=8h, Summe="1.990 €" | functional/TC-03.json |
| TC-04 | Mehrfacher Paketwechsel → Preis korrekt | Pass | Pass | 2h:890 → 8h:1990 → 4h:1490 → 2h:890 → 8h:1990 → 4h:1490 | functional/TC-04.json |
| TC-05 | Fotos an/aus → Aufpreis korrekt | Pass | Pass | an:1890 → aus:1490 → an:1890 → aus:1490 | functional/TC-05.json |
| TC-06 | Vergangenes Datum → verständliche Validierung | Pass | Pass | gesendet=0; Meldung: "Das Datum liegt in der Vergangenheit. Bitte wählen Sie ein zukünftiges Datum." (Browser-native Validierungsblase, Sprache = Browser, nich… | functional/TC-06.json |
| TC-07 | Kurzfristiges Event (morgen) → sinnvolle Behandlung | Fail | Pass | Anfrage gesendet=1, Bestätigung=true; Hinweis im Formularbereich: Verfügbarkeit | functional/TC-07.json |
| TC-08 | Leeres Formular → Pflichtfelder markiert | Fail | Pass | gesendet=0; ungültig: service, service, service, service, service, service, service; sichtbar markiert (ohne fokussiertes Feld): service, service, service, ser… | functional/TC-08.json |
| TC-09 | Ungültige E-Mail → verständlicher Fehler | Pass | Pass | "maxexample.com": blockiert („Bitte geben Sie eine gültige E-Mail-Adresse ein, z. B. name@firma.de.“); "max@@example.com": blockiert („Bitte geben Sie eine gül… | functional/TC-09-1..4.json |
| TC-10 | Internationale Telefonnummer → akzeptiert | Pass | Pass | +44 20 7946 0958: gesendet „+44 20 7946 0958“; +1 (212) 555-0100: gesendet „+1 (212) 555-0100“; 0049 69 1234567: gesendet „0049 69 1234567“; +971 4 123 4567: g… | functional/TC-10-1..4.json |
| TC-11 | Sonderzeichen / lange Eingaben → keine Fehler | Pass | Pass | gesendet=1, Bestätigung=true; Felder: {"Name":"identisch","Firma":"identisch","Ort":"identisch","Nachricht":"gekürzt auf 3000 (maxlength 3000)"}; JS-Fehler=0; … | functional/TC-11.json |
| TC-12 | Fehlende Datenschutz-Bestätigung → Validierung | Pass | Pass | gesendet=0; ungültig: consent („Bitte bestätigen Sie die Datenschutzerklärung.“) | functional/TC-12.json |
| TC-13 | Mehrfaches Absenden → keine Duplikate | Pass | Pass | Übermittlungen=1, Bestätigung=true | functional/TC-13.json |
| TC-14 | Netzwerkfehler → Fehlermeldung, Daten erhalten | Pass | Pass | Versuche=1; Meldung: „Die Anfrage konnte nicht gesendet werden (Verbindung). Ihre Angaben bleiben erhalten – bitte versuchen Sie es erneut oder rufen Sie uns a… | functional/TC-14.json |
| TC-15 | Sprachwechsel → Daten erhalten | Fail | Pass | → /en/booking/#schritt-6; Paket=8h, Fotos=true; verloren: nichts | functional/TC-15.json |
| TC-16 | Zurück-Navigation → Daten erhalten | Fail | Pass | verloren: nichts; Auswahl 8h/+Fotos, Summe „2.390 €“, konsistent=true; danach abgesendet: {"Paket":"Ganztag [8h], 8 Std. Drehzeit"} (Chromium headless, Formula… | functional/TC-16.json |
| TC-17 | Testanfrage → korrekte Bestätigung, Daten = Zusammenfassung | Pass | Pass | gesendet=1; Bestätigung: „Danke – Ihre Anfrage ist bei uns eingegangen.“; Summe Anzeige „1.890 €“; Abgleich {"paket":true,"fotos":true,"summe_wie_anzeige":true… | functional/TC-17.json |
| TC-18 | Tastaturbedienung → alle Elemente erreichbar | Pass | Pass | 2 Ziele, nicht erreicht: keine; Tabs bis vollständig: 15; Pfeiltaste ändert Paket+Summe=true; Leertaste Fotos=true | functional/TC-18.json |
| TC-19 | Ungültiger Paketparameter → sicherer Standard | Pass | Pass | ?paket=99h&fotos=abc → null null€; ?paket=%3Cscript%3Ealert(1)%3C%2Fscript%3E → null null€; ?paket= → null null€; ?paket=2h&paket=8h&fotos=1&fotos=0 → 2h+F 129… | functional/TC-19-1..4.json |
| TC-20 | Mobile Ansicht (Chromium-Emulation iPhone 13, 390×664) → keine Überlagerung | Pass | Pass | scrollWidth 390/390; Cookie-Banner beim Erstaufruf: nicht sichtbar; bei Tab-Fokus verdeckt: nichts; Info: beim Scrollen bis an den unteren Rand verdeckt der Bu… | functional/TC-20.json |
| TC-21 | Manipulierter Preis (DOM) → nicht übernommen | Fail | Pass | Manipulation: Preis-JSON (#mm-rq) auf 1 € je Paket/0 € Fotos gesetzt, angezeigte Summen auf „1 €“, value des gewählten Pakets auf „1“; Anzeige danach „1 €“; üb… | functional/TC-21.json |
| TC-22 | Außerhalb Einsatzgebiet (Hamburg) → individuelle Kalkulation | Fail | Pass | Hinweis im Formular: Reisekosten; Summe weiterhin „1.490 €“ ohne Anfahrtshinweis | functional/TC-22.json |
| TC-23 | Event über Mitternacht (22:00–02:00) → Datum/Dauer logisch | Fail | Pass | Endzeit erfasst; ungültig: nichts | functional/TC-23.json |
| TC-24 | Nur Fotografie → kein Videopaket nötig | Fail | Pass | Foto gewählt; Paket=null; Summe „Summe netto Preis auf Anfrage“ | functional/TC-24.json |
| TC-25 | Konferenz → relevante Felder | Fail | Pass | V2: Leistung „konferenz“ gewählt; Typ gesetzt=true; neue Felder: ev_name, ev_type, ev_date, ev_multi, ev_start, ev_end, ev_area, ev_area, ev_area, ev_loc_unkno… | functional/TC-25.json |
| TC-26 | Individuelles Projekt → kein erfundener Preis | Fail | Pass | V2: Leistung „individuell“ gewählt; Buchungsstrecke zeigt bei „Anderes“ trotzdem „Summe netto Preis auf Anfrage“. Alternative: Kontaktformular Startseite (ohne… | functional/TC-26.json |
| TC-27 | Mehrtägiges Event → korrekte Behandlung | Fail | Pass | erfasst: default:4h, date, endDate, days | functional/TC-27.json |
| TC-28 | Unbekannte Location → Anfrage möglich | Pass | Pass | explizite Option „Location noch offen“; gesendet=1 | functional/TC-28.json |
| TC-29 | Unbekannte Zusatzkosten → klarer Hinweis | Fail | Pass | Hinweis auf Zusatzkosten: Fahrtkosten; MwSt.-Hinweis: zzgl. 19 % MwSt | functional/TC-29.json |
| TC-30 | Dienstleistungswechsel → keine unpassenden Extras | Not applicable | Pass | Auswahl nach Wechsel {"package":null,"photos":false,"service":"fotografie","eventType":""} | functional/TC-30.json |
| TC-31 | Sechs Preiskombinationen → Soll-Werte | Pass | Pass | 2h: 890/1059.1 ✓; 2h+Fotos: 1290/1535.1 ✓; 4h: 1490/1773.1 ✓; 4h+Fotos: 1890/2249.1 ✓; 8h: 1990/2368.1 ✓; 8h+Fotos: 2390/2844.1 ✓ | functional/TC-31.json |
| TC-32 | Übermittlung DE → Bestätigung in der Sprache | Pass | Pass | gesendet=1; Bestätigung: „Danke – Ihre Anfrage ist bei uns eingegangen. Wir prüfen die Verfügbarkeit und melden uns “; Feld Sprache=de; Betreff „Projektanfrage… | functional/TC-32.json |
| TC-33 | Übermittlung EN → Bestätigung in der Sprache | Pass | Pass | gesendet=1; Bestätigung: „Thank you – we have received your request. We will check availability and email you a quot“; Feld Sprache=en; Betreff „Projektanfrage… | functional/TC-33.json |
| TC-34 | Übermittlung ES → Bestätigung in der Sprache | Pass | Pass | gesendet=1; Bestätigung: „Gracias: hemos recibido su solicitud. Comprobamos la disponibilidad y le enviaremos un pre“; Feld Sprache=es; Betreff „Projektanfrage… | functional/TC-34.json |
| TC-35 | Browser-Neuladen → definiertes Verhalten | Pass | Pass | nach Reload Paket=8h, Fotos=true, Summe „2.390 €“, konsistent=true; erhaltene Textfelder: service, package, ev_type, ev_date, ev_start, ev_area, ev_venue, ev_c… | functional/TC-35.json |
| TC-36 | Einstieg von Leistungsseite → passende Vorauswahl | Fail | Pass | / (Paketkarte Kompakt auf Startseite) → buchen/?leistung=eventfilm&paket=2h: ✓; / (Paketkarte Ganztag auf Startseite) → buchen/?leistung=eventfilm&paket=8h: ✓;… | functional/TC-36-*.json |
| TC-37 | Navigationslinks (Header/Footer/Sprache) → korrekte Ziele | Pass | Pass | 55 Links geprüft auf 6 Seiten, fehlerhaft: keine | functional/TC-37.json |
| TC-38 | Referenzvideos → Wiedergabe funktioniert | Blocked | Blocked | Seite /, Kachel „Video abspielen: Eventfilm Sommerfest Gauditours“; Vimeo-Requests vor Klick=0; Lightbox offen=true; iframe=https://player.vimeo.com/video/1053… | functional/TC-38.json |
| TC-39 | Cookies ablehnen → kein unzulässiges Tracking | Pass | Pass | vor Einwilligung: 0 Tracker-Requests, Cookies []; Ablehnen geklickt ([data-consent="reject"]); danach 3 Seiten: 0 Tracker-Requests, Cookies []; Positivkontroll… | functional/TC-39.json, TC-39-accept-control.json |
| TC-40 | Testumgebung → keine produktiven Nebenwirkungen | Pass | Pass | Harness: 15 Browser-Requests an web3forms, davon 15 abgefangen/gemockt (0 erreichten das Netz); 0 GA/GTM-Versuche blockiert; 5 sonstige Fremd-POSTs blockiert; … | functional/*.json |

## Customer Journeys (nur V2)

| ID | Profil | Einstieg | Interaktionen | Status | JS-Fehler | Nachweis |
|---|---|---|---|---|---|---|
| J-01 | Zweistündiger Eventfilm | / | 18 | Pass | 0 | journeys/J-01.jpg |
| J-02 | Ganztägiges Event | / | 17 | Pass | 0 | journeys/J-02.jpg |
| J-03 | Nur Fotograf | /eventfotograf-frankfurt/ | 17 | Pass | 0 | journeys/J-03.jpg |
| J-04 | Foto + Video | /leistungen/ | 18 | Pass | 0 | journeys/J-04.jpg |
| J-05 | Konferenz mit parallelen Bühnen | /konferenz-video-frankfurt/ | 23 | Pass | 0 | journeys/J-05.jpg |
| J-06 | Mehrtägiges Event | /preise/ | 17 | Pass | 0 | journeys/J-06.jpg |
| J-07 | Unbekannte Location | /buchen/ | 17 | Pass | 0 | journeys/J-07.jpg |
| J-08 | Englischsprachiger Kunde | /en/ | 18 | Pass | 0 | journeys/J-08.jpg |
| J-09 | Spanischsprachiger Kunde | /es/ | 19 | Pass | 0 | journeys/J-09.jpg |
| J-10 | Außerhalb Einsatzgebiet | /buchen/?leistung=eventfilm&paket=4h | 14 | Pass | 0 | journeys/J-10.jpg |
| J-11 | Individuelles Imagefilmprojekt | /imagefilm-frankfurt/ | 17 | Pass | 0 | journeys/J-11.jpg |
| J-12 | Interne Budgetfreigabe | /preise/ | 4 | Pass | 0 | journeys/J-12.jpg |
| J-13 | Nur Smartphone (iPhone 13, Emulation) | / | 16 | Pass | 0 | journeys/J-13.jpg |
| J-14 | Nur Tastatur | /buchen/ | 89 | Pass | 0 | journeys/J-14.jpg |
| J-15 | Screenreader (strukturell) | /buchen/ | 3 | Partial | 0 | journeys/J-15.jpg |
| J-16 | Langsame / instabile Verbindung | /buchen/?leistung=eventfilm&paket=2h | 15 | Pass | 0 | journeys/J-16.jpg |

## Zusatzprüfungen (nur V2)

| ID | Prüfung | Status | Ist (gekürzt) |
|---|---|---|---|
| E-01 | Individuelle Einstellungen speichern | Pass | vorher zugeklappt=true; nach Klick sichtbar=true; gespeichert={"stats":true}; Analytics würde laden=true; Drittanbieter-Requests=0 |
| E-02 | Widerruf über „Cookie-Einstellungen“ | Pass | Banner wieder offen; Statistik vorher angehakt=true; danach stats=false; nächstes Ereignis consent=false; Drittanbieter-Requests=0 |
| E-03 | Erneuter Besuch / andere Sprache | Pass | Banner beim zweiten Seitenaufruf=false, im neuen Tab (EN)=false; stats=false |
| E-04 | Querformat Handy/Tablet | Pass | phone-landscape /: scroll 844/844; phone-landscape /buchen/: scroll 844/844, Schritt 2 erreicht=true; phone-landscape /preise/: scroll 844/844; phone-landscape /projekte/: scroll 844/844; phone-landscape /en/booking/: s… |
| E-05 | Spamschutz der Anfrage | Pass | Honeypot ausgefüllt: gesendet=0; 3 Links in der Nachricht: gesendet=0, Hinweis „Bitte senden Sie die Nachricht ohne Links. Unterlagen können Sie uns danach per E-Mail schicken.“; 5. Anfrage in einer Stunde: gesendet=0, … |

## Checklisten aus dem Briefing ohne Automatisierung

| Bereich | Punkt | Status | Grund / Nachholen |
|---|---|---|---|
| 14 Browser | Firefox, Edge, Safari macOS, WebKit | Not tested | Nur Chromium in der Testumgebung; vor Launch mit echten Browsern |
| 14 Geräte | Chrome Android, Safari iOS (echte Geräte) | Not tested | Nur Emulation; vor Launch auf echten Geräten |
| 15 Performance | Felddaten INP/CrUX | Not tested | Erst nach Livegang messbar (PageSpeed Insights) |
| 15 Performance | LCP ≤ 2,5 s auf echter Domain | Not tested | Testserver ohne Komprimierung; nach Livegang messen |
| 16 Accessibility | Echter Screenreader (NVDA/VoiceOver) | Not tested | Nicht verfügbar; J-15 nur strukturell |
| 16 Accessibility | Untertitel der Videos | Not tested | Videos liegen bei Vimeo; Untertitel = Inhaltsentscheidung |
| 17 SEO | Search Console | Not tested | Nur mit autorisiertem Zugang des Inhabers |
| 18 Datenschutz | Abgleich mit Datenschutzerklärung (rechtlich) | Not tested | Rechtliche Prüfung (BD-25) |
| 19 Sicherheit | Serverseitige Validierung, CSRF | N/A | Statische Website ohne eigenen Server |
| 19 Sicherheit | Upload-Sicherheit | N/A | Kein Upload in V2 (X-04) |
| 19 Sicherheit | Header HSTS/X-Frame-Options von außen | Not tested | Hosting GitHub Pages; extern prüfen (securityheaders.com) |
| 21 Journeys | Test mit echten Kunden | Not tested | Usability-Test optional nach Freigabe |
| TC-38 | Videowiedergabe | Blocked | Vimeo verweigert dem Testbrowser die Wiedergabe (HTTP 401); manuell im echten Browser |
| E2E | Zustellung der Anfrage-Mail | Not tested | Testmodus sendet bewusst nichts; einmalig nach Freigabe mit Testpostfach |


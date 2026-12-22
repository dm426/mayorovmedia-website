# CUSTOMER_JOURNEY_REPORT.md – 16 Nutzerprofile (Briefing Abschnitt 21)

Stand: 20.12.2026.

**Ausführung:** automatisiert mit `qa/journeys.js` gegen V2 im Testmodus.
- Chromium headless.
- Die Anfragen werden nur an die Testdatei gesendet; es geht **keine echte Mail** hinaus.
- Jede Journey startet in einem frischen Browser. Die Cookie-Entscheidung ist „Nur notwendige“.

**Nachweise** in `TEST_EVIDENCE/v2/journeys/J-xx.json`:
- Schritte
- Zählung der Klicks/Eingaben/Tasten
- Prüfpunkte
- Auszug der gesendeten Daten
- Screenshot `J-xx.jpg`

Übersicht: `journeys.md`.

**Interaktionen** = Klicks + Feldeingaben + Tastendrücke vom Einstieg bis zur Bestätigung. Die Kontaktangaben (Vorname, Nachname, Firma, E-Mail, Telefon, Nachricht – davon Pflicht: Vorname, Nachname, E-Mail) machen davon jeweils etwa 6–7 Eingaben aus.

**V1-Vergleich:** In V1 waren die Profile 3, 5, 6, 7, 10 und 11 **nicht abbildbar**.
- Nur-Foto, Konferenz-Umfang, mehrtägig, Location offen und Imagefilm gab es nicht.
- Außerhalb von Rhein-Main gab es nur einen Festpreis ohne Hinweis.

Siehe `BASELINE_TEST_REPORT_V1.md`.

## Ergebnis: 15 Pass · 1 Partial · 0 Fail
Keine JavaScript-Fehler in allen 16 Journeys (letzter Lauf).

| # | Profil | Einstieg | Ziel | Interaktionen | Ergebnis | Geprüft (alle erfüllt) |
|---|---|---|---|---|---|---|
| J-01 | 2-stündiger Eventfilm | Startseite → Paketkarte „Kompakt“ | Kompakt anfragen | 18 | Pass | Start direkt in Schritt 2, 890 € netto + brutto, Paket in Mail, Bestätigung |
| J-02 | Ganztägiges Event | Startseite | Ganztag (8 Std.) | 17 | Pass | Hinweis „Event dauert 11 Std., länger als 8 Std. Drehzeit … Mehrstunden auf Anfrage“, 1.990 € |
| J-03 | Nur Fotograf | /eventfotograf-frankfurt/ | Reine Fotografie | 17 | Pass | Fotografie vorgewählt, **kein** Videopaket nötig, „Preis auf Anfrage“, Umfang in Mail |
| J-04 | Foto + Video | /leistungen/ | Halbtag + 40 Fotos | 18 | Pass | 1.890 € netto / 2.249,10 € brutto |
| J-05 | Konferenz, parallele Bühnen | /konferenz-video-frankfurt/ | Komplettaufzeichnung, 3 Bühnen | 23 | Pass | Event-Art vorbelegt, kein erfundener Preis, Bühnen/Umfang in Mail |
| J-06 | Mehrtägiges Event | /preise/ | Ganztag an 3 Tagen | 17 | Pass | Kein Eintagespreis als Endpreis, „mehrtägig“ + Enddatum in Mail |
| J-07 | Location unbekannt | /buchen/ | Anfrage ohne Location | 17 | Pass | Ort nicht Pflicht bei „steht noch nicht fest“, Hinweis in Mail |
| J-08 | Englischsprachig | /en/ | Half day | 18 | Pass | Alles Englisch, Preisformat „€1,490“, Mail für das Team deutsch mit Feld Sprache=en |
| J-09 | Spanischsprachig | /es/ | Día completo | 19 | Pass | Alles Spanisch, Preis korrekt, Sprache=es |
| J-10 | Außerhalb Einsatzgebiet | Paketlink (Hamburg) | Halbtag in Hamburg | 14 | Pass | Hinweis „Fahrt- und ggf. Reisekosten individuell im Angebot“, als offener Posten in Summe und Mail |
| J-11 | Imagefilm, individuell | /imagefilm-frankfurt/ | Imagefilm ohne Termin | 17 | Pass | Vorauswahl Imagefilm, Datum optional, kein Preis, Bestätigung |
| J-12 | Interne Budgetfreigabe | /preise/ | Netto/Brutto weitergeben | 4 | Pass | Netto und brutto für alle 6 Kombinationen; Link „Auswahl teilen“ stellt Auswahl ohne persönliche Daten wieder her |
| J-13 | Nur Smartphone | Startseite (iPhone 13, Emulation) | Kompakt per Handy | 16 | Pass | Kein seitliches Scrollen, Buchen-Balken unten, Bestätigung |
| J-14 | Nur Tastatur | /buchen/ | Ganze Anfrage ohne Maus | 89 (82 Tasten) | Pass | Gesendet, Paket 4h, Fokus springt auf Bestätigung |
| J-15 | Screenreader | /buchen/ | Ansagen, Namen, Fehler | – | **Partial** | Strukturell alles erfüllt: Fehlerliste fokussiert + verlinkt, Schrittüberschrift fokussiert („Schritt 2 von 6: Umfang“), `aria-current`, Gruppen mit Legende, alle Bedienelemente benannt. **Kein echter Screenreader verwendet** |
| J-16 | Langsame/instabile Verbindung | Paketlink | Anfrage trotz Abbruch | 15 | Pass | Ladezeit gedrosselt 6,6 s. Beim 1. Senden Verbindungsabbruch → Meldung „… Ihre Angaben bleiben erhalten – bitte versuchen Sie es erneut oder rufen Sie uns an.“ 2. Versuch erfolgreich |

## Mögliche Abbruchpunkte (Beobachtung, keine Nutzerdaten)
1. **Schritt 5 Kontakt:** Hier sind die meisten Eingaben. Pflicht sind in V2 nur Vor- und Nachname, E-Mail und Einwilligung.
   - Firma und Telefon sind optional. In V1 waren sie Pflicht.
   - Das entspricht dem Briefing: Pflicht „nur bei nachvollziehbarem Grund“.
   - Die Journeys füllen Firma und Telefon trotzdem aus, wie es ein typischer Firmenkunde tut.
2. **Anfragen mit „Preis auf Anfrage“** (Foto, Konferenz-Komplettaufzeichnung, Imagefilm): Der Kunde sieht keinen Betrag.
   - Das Briefing verbietet erfundene Preise. Hilfreich wären bestätigte Richtwerte (BD-10, BD-12).
3. **Mehrtägig/länger als Paket:** Der Hinweis ist da, aber ohne Preis für Mehrstunden (BD-05).
4. **Mobil:** Der Header-Knopf ist auf dem Handy ausgeblendet. Der Buchen-Balken unten übernimmt (Absicht). J-13 nutzt den Startseiten-Knopf.

## Probleme, die bei den Journeys gefunden und behoben wurden

| Journey | Problem | Korrektur | Retest |
|---|---|---|---|
| J-02, J-09, J-11 | Sporadischer Browserfehler „Transition was aborted“ beim Seitenwechsel | Seitenübergang entfernt (V2-007) | alle 16 ohne JS-Fehler |
| J-05 | Event-Art bei Konferenz nicht vorbelegt | `presetType()` (V2-009) | Pass |
| J-08/J-09 | Event-Art ging beim Sprachwechsel verloren | sprachneutrale Schlüssel (V2-003) | Pass |
| J-13 | Testskript suchte den ausgeblendeten Header-Knopf | Journey nutzt sichtbaren Knopf (Design-Absicht) | Pass |
| J-14 | Datumsfeld per Tastatur im Headless-Browser unzuverlässig (Werkzeuggrenze, nicht Website) | Datum per `fill` gesetzt, Rest Tastatur | Pass |

## Nicht durchgeführt
- Test mit echtem Screenreader (NVDA, VoiceOver).
- Test auf echten Smartphones (iOS Safari, Android Chrome). Es lief nur eine Emulation in Chromium.
- Test mit echten Kundinnen und Kunden (Usability-Test).

Siehe `LAUNCH_CHECKLIST.md` §6.

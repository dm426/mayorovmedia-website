# CHANGELOG_V2.md – Änderungen V1 → V2

Stand: 20.12.2026. Alle Änderungen betreffen nur `v2/`. V1 (`docs/`, `build.py`, `static/`) ist unverändert.
Die Fundstellen C-xxx verweisen auf `TEST_EVIDENCE/v1/CONTENT_REVIEW_V1.md`, die Bug-IDs auf `BUG_REGISTER.md`.

## Infrastruktur und Sicherheit der Testumgebung
- Eigener Build `v2/src/build.py` mit Umgebungsschalter `MM_ENV` (Standard: `test`).
- Testmodus:
  - `<meta name="robots" content="noindex, nofollow, noarchive">` auf jeder Seite, dazu `robots.txt` mit `Disallow: /` (Briefing: „nicht allein robots.txt“)
  - keine `CNAME`-Datei
  - Web3Forms-Schlüssel nicht eingebunden
  - kein Google Analytics
  - gelbe Testleiste auf jeder Seite
- Formulare im Testmodus: kein Versand. Die Daten gehen nur an eine statische Testdatei (`assets/mock/submit-ok.json`) und werden im Browser protokolliert (`window.__mmLastSubmission`, `localStorage mm_test_submissions`).
- FreePrivacyPolicy-Consent-Skript entfernt. Dafür gibt es ein eigenes, barrierearmes Cookie-Banner: „Nur notwendige“ und „Alle akzeptieren“ sind gleichwertig, Einstellungen lassen sich über den Footer-Link „Cookie-Einstellungen“ wieder öffnen. GA4 wird nur nach Einwilligung und nur im Live-Modus geladen.
- Ereignismessung ohne personenbezogene Daten:
  - `cta_click`, `form_start`, `form_step`, `form_service`, `form_package`, `form_extras`, `form_error`, `form_success`, `form_abandon`, `consent`, `project_filter`
  - im Testmodus nur lokal in `window.mmEvents`

## Preise (Briefing Abschnitt 2)
- **Zentrale Preisquelle** `v2/src/offer.py` mit Kompakt 2 Std. 890 €, Halbtag 4 Std. 1.490 €, Ganztag 8 Std. 1.990 € und Fotos 40 Stück +400 €. Die MwSt. von 19 % wird automatisch berechnet.
- 124 fest eingetippte Preise in den Textdateien wurden durch Platzhalter ersetzt (`{{PRICE:…}}`, `{{GROSS:…}}`).
- Automatische **Preisprüfung** bei jedem Build: Jeder sichtbare €-Betrag muss aus `offer.py` stammen (Ergebnis `TEST_EVIDENCE/v2/price_audit.txt`).
- Überall „netto“ / „zzgl. 19 % MwSt.“, auf Paketkarten zusätzlich der Bruttobetrag.
- EN-Preisformat vereinheitlicht: „€1,490“ statt des gemischten „1,490 €“ aus V1.
- Badge „Empfohlen“/„Beliebt“ entfernt, weil es nicht belegt ist (Briefing Abschnitt 10).

## Navigation und Informationsarchitektur (Abschnitt 3)
- Hauptnavigation: Leistungen · Preise und Pakete · Referenzen · Über uns · FAQ · Kontakt, dazu der CTA „Projekt anfragen“. Auf dem Handy steht ein kurzer CTA „Anfragen“; der vollständige Name bleibt für Screenreader erhalten.
- `aria-current="page"` markiert die aktuelle Seite.
- Neue Seiten in DE/EN/ES:
  - `/leistungen/`, `/en/services/`, `/es/servicios/`
  - `/preise/`, `/en/prices/`, `/es/precios/` mit Paketkarten, Brutto, Leistungsmatrix, allen 6 Kombinationen und Hilfe „Welches Paket passt?“
  - `/ueber-uns/`, `/en/about/`, `/es/sobre-nosotros/`
  - `/kontakt/`, `/en/contact/`, `/es/contacto/`
- Startseite:
  - Hero nach Briefingvorschlag: „Eventfilme und Eventfotografie für Unternehmen“
  - CTAs „Passendes Paket finden“ und „Referenzen ansehen“
  - Paketlinks mit `?leistung=eventfilm&paket=…`

## Anfrage-Strecke `/buchen/` (Abschnitte 4 und 5)
- Neu als Assistent mit 6 Bildschirmen und dem Absenden als Schritt 7:
  1. Leistung
  2. Umfang/Paket
  3. Zusatzleistungen
  4. Eventdaten
  5. Kontakt
  6. Zusammenfassung mit Netto, MwSt. und Brutto, Einwilligung und Absenden
- 7 Leistungen: Eventfilm, Eventfotografie, Foto + Video, Konferenz, Imagefilm/Recruiting, Individuell, Noch unsicher. Nur die Eventfilm-Pakete haben einen Preis; alles andere zeigt „Preis auf Anfrage“ und keinen erfundenen Preis.
- Konferenz:
  - Umfang (Highlight, komplett, einzelne Vorträge, Livestream), Bühnen, Vorträge
  - „Art des Events“ wird mit Konferenz vorbelegt
- Eventdaten:
  - mehrtägige Events mit Enddatum
  - Ende nach Mitternacht wird als Folgetag erkannt
  - Hinweis, wenn das Event länger dauert als das Paket
  - Hinweis bei kurzfristigen Terminen (7 Tage oder weniger)
  - Einsatzort Rhein-Main / Deutschland / Ausland mit Fahrtkostenhinweis
  - „Location steht noch nicht fest“ als Option
- Datei-Upload: Stattdessen gibt es den Hinweis, Unterlagen per E-Mail nachzusenden. Begründung in `BUSINESS_DECISIONS.md` X-04.
- Validierung:
  - je Schritt, mit Fehlerliste (Links zum Feld), `aria-invalid` und Fehlertext am Feld
  - Datum nicht in der Vergangenheit und höchstens 3 Jahre in der Zukunft
  - Enddatum nach dem Startdatum
- Absenden:
  - Ladezustand und Schutz gegen Doppelklick
  - Daten bleiben bei einem Fehler erhalten
  - Vorgangsnummer `MM-JJMMTT-XXXX`
  - Spam-Schutz: Honeypot, Mindestzeit 4 Sek., keine Links, höchstens 4 Anfragen pro Stunde
- Fortschritt bleibt erhalten (sessionStorage), auch beim Sprachwechsel. Browser-Zurück funktioniert über `#schritt-N`.
- „Link zu diesem Paket“ zum Teilen.
- Preisberechnung nur aus den `offer.py`-Daten. Die Mail an Mayorov Media trägt Paketkennungen und den Hinweis „Browserwert nicht verbindlich“. Manipulierte Preise im Browser wirken sich so nicht aus.
- Unverbindlicher Prozess (BD-01 offen): Anfrage → Verfügbarkeitsprüfung → Angebot. Der Auftrag entsteht erst nach Bestätigung durch den Kunden.
- Seitenleiste mit dauerhaftem Hinweis: „Alle Preise netto zzgl. 19 % MwSt. Fahrtkosten außerhalb von Frankfurt/Rhein-Main und Zusatzleistungen ohne Preis nennen wir vorab im Angebot.“
- Alte Links `?paket=4h` funktionieren weiterhin.

## Leistungsseiten (Abschnitt 6)
- Buttons auf Leistungsseiten wählen die passende Leistung vor (`?leistung=fotografie`, `konferenz`, `imagefilm`, …).
- Randspalte je Seitentyp: Fotograf-Seite mit Foto-Angebot statt Film-Angebot, Konferenz-Seite mit einer einzigen Preislogik (C-006, C-010, C-040).
- Weitere Textkorrekturen: siehe `TEST_EVIDENCE/v2/CONTENT_FIXES_V2.md`.

## Referenzen (Abschnitt 7)
- Projektfilter nach Leistungsart (Alle, Eventfilm, Konferenz, Imagefilm & Recruiting):
  - Buttons mit `aria-pressed`
  - Trefferzahl wird für Screenreader angesagt
  - ohne JavaScript bleiben alle Projekte sichtbar
- Bewertungen auf Englisch sind als „Originalbewertung auf Englisch“ gekennzeichnet (`lang="en"`).

## Mehrsprachigkeit (Abschnitt 8)
- Alle neuen Texte in DE, EN und ES. Terminologie nach Briefing: „Event video / Event highlight video“, „Sound bites“, „Check availability“, „Event details“.
- Strukturierte Daten `knowsLanguage` auf de und en reduziert (BD-23).

## Behobene Fehler aus der V2-Testphase
- Browser-Zurück in der Anfrage-Strecke löste einen Skriptfehler aus (Bestätigungsbox wurde im falschen Bereich gesucht).
- „Art des Events“ ging beim Sprachwechsel verloren, weil der Wert übersetzter Text war. Jetzt wird ein sprachunabhängiger Schlüssel gespeichert.
- Paketkarten: Der Button überlappte nach Einfügen der Bruttozeile die letzte Zeile (Subgrid).
- Wizard-Optionen erbten Großbuchstaben und Raster der alten Paketkarten.
- Mobile Kopfzeile: Der CTA war zu breit. Jetzt steht dort eine Kurzform, und der Name bleibt zugänglich.

## Nachträge aus Testphase C (Regression)
- **Kritisch (P1, V2-001):** Beim Absenden werden jetzt auch Felder in ausgeblendeten Schritten geprüft. Vorher war ein Absenden ohne Leistung und mit vergangenem Datum über den direkten Aufruf von Schritt 6 möglich.
- Einwilligung zur Datenverarbeitung bleibt beim Sprachwechsel erhalten.
- Mail an das Team: getrennte Felder „Summe netto laut Formular“, „Summe brutto laut Formular“ und „Preishinweis“.
- Leistungsseiten Foto/Konferenz: eigener Text für den Abschluss-CTA (DE/EN/ES).
- Kontrast des Zusatzes „(optional)“ von 3,29:1 auf etwa 7:1 (WCAG 1.4.3).
- Sicherheit:
  - Content-Security-Policy und Referrer-Policy per `<meta>`
  - Clickjacking-Schutz und HSTS brauchen Server-Header (Hosting, siehe `LAUNCH_CHECKLIST.md`)
- Ladezeit: Beim Build entstehen automatisch WebP-Varianten (640/1024/1600 px) mit `srcset` für alle großen Fotos. Mobil-LCP /projekte/ −55 %, /eventfilm-frankfurt/ −38 % (Labor).
- Video-Fenster: Fokus beim Öffnen auf „Schließen“, damit Esc das Fenster schließt (V1-019).
- Cookie-Hinweis: Einstellungen sind jetzt bis zum Klick auf „Einstellungen“ zugeklappt (vorher immer offen, V2-011).
- Seitenübergang (`@view-transition`, 0,28 s Überblendung) entfernt. Er erzeugte sporadisch Browserfehler (V2-007).
- Strukturierte Daten der Startseite: Paketpreise als Nettopreise gekennzeichnet (`valueAddedTaxIncluded: false`, C-005).
- Imagefilm-Seite (DE): Einsatzgebiet ohne Eventlocation-Text (C-069; EN/ES nutzen weiter den gemeinsamen Text).
- Testwerkzeuge:
  - 16 Customer Journeys (`qa/journeys.js`)
  - Zusatzprüfungen Widerruf/erneuter Besuch/Querformat (`qa/extra-checks.js`)
  - Vorher-/Nachher-Screenshots (`qa/compare-shots.js`)
  - Alles läuft gesammelt über `qa/run-all.sh`.

## Bekannte Einschränkungen
- Nur Chromium getestet (kein Firefox/Safari/echte Geräte), kein echter Screenreader.
- Keine echte Zustellung der Anfrage-Mail getestet (Testmodus sendet nichts).
- /buchen/ mobil etwas langsamer als V1 (größeres JavaScript des Assistenten).
- 25 Titles/Descriptions länger als empfohlen (SEO, P3).
- Kein Datei-Upload (X-04).

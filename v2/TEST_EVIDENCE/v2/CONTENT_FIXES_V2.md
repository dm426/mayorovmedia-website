# CONTENT_FIXES_V2 – Umsetzung der Befunde aus CONTENT_REVIEW_V1

**Stand:** 20.12.2026 · **Grundlage:** `TEST_EVIDENCE/v1/CONTENT_REVIEW_V1.md` (106 Befunde) + 14 **vorläufige Festlegungen** des Koordinators (keine Entscheidungen des Inhabers; Bestätigung offen, siehe `BUSINESS_DECISIONS.md`). „Entscheidung N“ unten meint diese vorläufigen Festlegungen.
**Geänderte Dateien (nur v2/src):** `content.py`, `i18n.py`, `faq.py`, `pages_extra_loc.py`, `pages.py`, `pages_en.py`, `pages_es.py`
**Nicht angefasst:** `build.py`, `booking_i18n.py`, `pages_v2.py`, `offer.py`, `static/` (parallel in Bearbeitung) – Befunde dort sind als „Für build.py“ markiert.
**Build:** `python3 build.py` → `Preisprüfung: OK`, 79 Seiten, keine Exception. Platzhalter ({{PRICE:..}}, {{ROOT}}, {{P:..}}, {{Q:..}}, {{VID:..}}, {{FIG:..}}) unverändert, keine Euro-Beträge im Text.
**Methode:** exakte String-Ersetzungen mit Zählprüfung (Skript bricht ab, wenn eine Fundstelle nicht exakt N-mal vorkommt); Originale gesichert.

Kürzel Dateien: co = content.py · i18 = i18n.py · fq = faq.py · xl = pages_extra_loc.py · de = pages.py · en = pages_en.py · es = pages_es.py

| ID | Status | Dateien | Notiz |
|---|---|---|---|
| C-001 | Fixed (EN/ES) / Rest für build.py | en, es, i18 | EN/ES-CTA-Box jetzt „plus VAT / más IVA“; HOME_SEO-Desc netto. `LOOK[*]["from"]` und `UI_DE["cta"]["event"]` liegen in build.py |
| C-002 | Fixed | i18, fq | ES einheitlich „más IVA“ (prices_note, sum_vat „IVA no incluido“, FAQ) |
| C-003 | Für build.py (nicht umgesetzt) | – | EN-Paketkarten „{price} €“-Format in `booking()` |
| C-004 | Fixed | co, i18 | „40 bearbeitete Fotos“ in DE/EN/ES prices_note |
| C-005 | Für build.py (nicht umgesetzt) | – | JSON-LD Offer/priceRange; `valueAddedTaxIncluded: False` ist bereits gesetzt |
| C-006 | Für build.py (nicht umgesetzt) | – | Randspalte `LOOK[*]["side_*"]` auf Konferenz-/Fotoseite |
| C-007 | Fixed | de | „im Ratgeber“ + Link Preise |
| C-008 | Fixed | de, en, es | FAQ „versteckte Kosten“: weitere Stunden, zweite Kamera, Anfahrt im Angebot; Fotos nicht mehr als „Extra“ |
| C-009 | Fixed | de, xl, fq | F_PREIS: Drehzeit vor Ort + zusätzliche Stunden auf Anfrage |
| C-010 | Fixed | de, en, es, xl, fq | Konferenz: Highlight über Event-Pakete, Komplett-/Einzelvorträge/Mehrkamera/parallele Bühnen/Livestream = Angebot; „ab 8h-Preis“-Aussage entfernt; eigene FAQ F_PREIS_KONF |
| C-011 | Fixed | de, en, es, xl | Kameraanzahl nach Ziel; „Mehrfach nutzbar“ → „können entstehen – legen wir im Angebot fest“ |
| C-012 | Fixed | de, en, es, xl | Lieferung: Highlight erster Schnitt 48 h, Komplettaufzeichnung „Lieferzeit im Angebot“; F_SCHNELL_KONF |
| C-013 | Für build.py (nicht umgesetzt) | – | Primär-Knopf auf Konferenzseite; Vorschlag „Angebot für Ihre Konferenz anfragen“ → `buchen/?leistung=konferenz` |
| C-014 | Teilweise fixed | de, en, es | Varianten (Highlight/komplett/einzeln/parallel/Livestream) im Paketabsatz genannt; eigene Übersicht nicht ergänzt |
| C-015 | Fixed | de, en, es | „Konferenzfilme aus anderen Projekten“ / „Conference videos from other projects“ / „Vídeos de congresos de otros proyectos“ |
| C-020 | Fixed | co, i18, de, en, es, xl, fq | 48 h nur für ersten Videoschnitt, Formulierung vereinheitlicht |
| C-021 | Fixed | de, xl | Videograf-Desc/Intro: Interviews/Imagefilm individuell, kein 48-h-Versprechen |
| C-022 | Fixed | de, en, es, xl, fq | Same-Day nur „auf Anfrage, früh ansprechen“, Aufwand/Preis im Angebot |
| C-023 | Fixed | co, i18, de, en, es, xl, fq | DE „innerhalb von 48 Stunden“, EN „within 48 hours“, ES „en un máximo de 48 horas“ |
| C-024 | Fixed | co, i18, de, en, es, xl, fq | Bezugsgröße Drehzeit vor Ort; längere Events → zusätzliche Stunden auf Anfrage |
| C-025 | Neutral formuliert – BD-14 offen | de, en, es | „die vereinbarten Formate“; Endlieferfrist nicht festgelegt |
| C-026 | Fixed | fq, de, en, es | „gebuchte Fotos spätestens am Tag nach dem Event“ |
| C-030 | Fixed | i18, co, de, en, es, xl, fq | Unverbindliche Anfrage → Verfügbarkeit → Angebot → Auftrag erst mit Bestätigung |
| C-031 | Fixed | de, xl, fq, co | Zahlungs-/Rechnungssatz entfernt (F_ZAHLUNG → „Wie läuft die Anfrage ab?“) |
| C-032 | Fixed (Inhaltsdateien) / Rest für build.py | co, i18, de | „Paket buchen“ → „Projekt anfragen“/„Anfragen“; `UI_DE["book_btn"]`, `UI_DE["cta"]` in build.py offen |
| C-033 | Nicht umgesetzt – BD-20/21 offen | – | Keine Storno-/AGB-Texte erfunden (Entscheidung 1) |
| C-034 | Fixed | i18, co | „schnell“-Zusagen ohne Frist entfernt |
| C-035 | Fixed | i18 | Imagefilm aus Paket-Anlässen entfernt (U.types, toter Text, mitgezogen) |
| C-036 | Für build.py (nicht umgesetzt) | – | Feld Endzeit/Dauer im Formular (`booking()`/booking_i18n) |
| C-037 | Fixed | i18 | faq_intro „klaren“ |
| C-040 | Für build.py (nicht umgesetzt) | – | Fotoseite: Randspalte/CTA zeigen Eventfilm-Angebot; Vorschlag „Fotos zu Ihrem Videopaket: 40 bearbeitete Fotos für {{PRICE:photos}} netto“ |
| C-041 | Fixed | de, en, es, xl | Fotos während gebuchter Zeit, bearbeitete Fotos spätestens Folgetag, keine „alle Bilder“, nur Fotos/mehr = Angebot |
| C-042 | Fixed | de, en, es, xl | Fotoseite „Hinter den Kulissen“, KUNDEN „gearbeitet“, eigene FAQ F_ENTFERNEN_FOTO |
| C-043 | Fixed | de, xl | Team-Satz entfernt („nicht gegenseitig im Weg“) |
| C-044 | Fixed | de, en | „(Original auf Englisch)“ |
| C-045 | Fixed | de, fq, xl | Blitz-Satz vereinheitlicht |
| C-046 | Fixed | de, en, es, xl, fq | Nutzungsrechte nach Entscheidung 14 |
| C-050 | Fixed | co, de, en, es, xl | Interviews/Hochformat „auf Anfrage“, Pakete „Reden“ statt Statements |
| C-051 | Fixed | de, en, es, xl, fq | Hochformat auf Anfrage, Paketzugehörigkeit im Angebot |
| C-052 | Fixed | de, xl, fq | Personen-Regel in jedem Paket + Korrekturrunden je Paket, Kompakt ohne Widerspruch |
| C-053 | Fixed | co, i18, de, xl, fq | Entscheidung 14 überall, „Gern geschehen“ entfernt |
| C-054 | Teilweise fixed / Für build.py | fq, co, de | „eingespieltes Team“ in Inhaltsdateien neutral; `HOME_EXTRA["de"]["team_p"]` in build.py |
| C-055 | Fixed | fq, de, en, es, xl | „meist ein bis drei Minuten“ |
| C-056 | Nicht umgesetzt – BD-19 offen | – | Aufbauzeit/Drehzeit-Abgrenzung erfordert Inhaber-Entscheidung |
| C-057 | Neutral formuliert – BD-05 offen | de, en, es, fq | Nur „zusätzliche Stunden auf Anfrage“; keine Stundensätze |
| C-058 | Nicht umgesetzt – BD-17 offen | – | Rohdaten bewusst nicht erwähnt |
| C-059 | Fixed | de, en, es, xl | Imagefilm: „können entstehen – im Angebot festgelegt“, Hochformat auf Anfrage, „Projekt anfragen“ |
| C-060 | Fixed | de, xl, co, fq | „Sachsenhausen“ entfernt → „von Frankfurt aus“; keine Adresse ergänzt |
| C-061 | Fixed | de | „Interviews auf Englisch“ (Spanisch entfernt, auf Anfrage) |
| C-062 | Fixed | de, xl, fq | Interviews auf Deutsch oder Englisch |
| C-063 | Neutral formuliert – BD-03/BD-04 offen | de, xl, fq | „Ob Anfahrtskosten anfallen, nennen wir vorab im Angebot“ |
| C-064 | Fixed | de | Videograf-Absatz ohne Wettbewerber-Vergleich/„eingespieltes Team“ |
| C-065 | Fixed | xl, fq | Region-Regel in EN/ES synchron |
| C-066 | Fixed | de | Rhein-Main-Satz umformuliert |
| C-067 | Fixed (Inhaltsdateien) / Rest für build.py | en, es, de | EN/ES cta firma „Tell us about your project“/„Cuéntenos su proyecto“; `UI_DE["cta"]["firma"]` „Erstgespräch vereinbaren“ → „Projekt anfragen“ (+ Link `buchen/?leistung=imagefilm`) in build.py |
| C-068 | Fixed | de, en, es | „Wie viele Korrekturrunden enthalten sind, steht in Ihrem Angebot.“ |
| C-069 | Für build.py (nicht umgesetzt) | – | EN/ES nutzen gemeinsames `XL.REGION`; seitenbezogene Region für Imagefilm braucht `apply_extra_loc()` |
| C-070 | Fixed | co, i18 | „Garantierte“/„an Ihrer Location“ entfernt |
| C-071 | Nicht umgesetzt – V1-Aussage behalten (X-01) | – | „10 Jahre / 400+“ laut Entscheidung 9 behalten |
| C-072 | Nicht umgesetzt – teilweise | co, i18 | Kundenliste behalten; nicht belegte Kino/TV-Sätze durch belegte (MfK, hr) ersetzt |
| C-073 | Fixed | co, i18, de, en, es, fq | „viele Eventlocations aus früheren Produktionen“ (`LOOK.why` in build.py bereits angepasst) |
| C-074 | Fixed | fq | Kurzfristig: ohne Zusage |
| C-075 | Fixed | co, i18, de, en, es, xl | „zusätzliche Reichweite“ statt „kostenlos“ |
| C-076 | Für build.py (nicht umgesetzt) | – | `REV_PICK` / `REV_PICK_EN` Sprachauswahl |
| C-077 | Nicht umgesetzt – Inhaber | – | Bewertungsanzahl/-quelle prüft Inhaber |
| C-078 | Fixed | fq | DEACK in EN/ES ergänzt |
| C-079 | Fixed | fq | EN/ES-FAQ verlinken {{ROOT}}en/… bzw. {{ROOT}}es/… |
| C-080 | Fixed | co | Blog „Erster Eventfilm-Schnitt innerhalb von 48 Stunden“, unverbindlicher Ablauf |
| C-081 | Fixed | co | Blog-H2 Fotos/48 h präzisiert |
| C-082 | Fixed | co, de, en, es | Fachbegriffe ersetzt („mit dem Zoom“, „Kamera, die den ganzen Saal zeigt“) |
| C-083 | Fixed | co, de, es | „Unsere Erfahrung“, „Hinter den Kulissen“, „So arbeiten wir“, „Schnitt am selben Tag“, „Arbeitgebermarke“ |
| C-084 | Fixed | co, i18 | Umgangssprache entfernt |
| C-085 | Fixed | de | „im Ratgeber“ / „das/im Fallbeispiel“ |
| C-086 | Nicht umgesetzt – redaktionell/Struktur | – | Wiederholte Preisblöcke entstehen aus Seitenaufbau (build.py/pages_v2) |
| C-087 | Fixed | co, i18 | „Gern geschehen / You're welcome / No hay de qué“ gestrichen |
| C-088 | Fixed | de | Rhein-Main: Anfahrtskosten im Angebot |
| C-089 | Fixed | de | Videograf-Liste: Full HD/ohne Korrekturrunde, „Reden und Networking“ |
| C-090 | Fixed (toter Text mitgezogen) | co, i18 | U.book_*, types etc. konsistent, obwohl nicht ausgegeben |
| C-100 | Fixed | co, en, xl, fq | „Event video“ / „highlight video“, „Reference videos“, „The video from this project“ |
| C-101 | Fixed | co, en, xl | „short interviews“ / „speeches“ statt statements |
| C-102 | Fixed | i18, co, en | „Check availability“, unverbindlicher Ablauf |
| C-103 | Fixed | i18 | „Event details“ |
| C-104 | Fixed | co | „Reliable, professional video production.“ |
| C-105 | Fixed | co, en | „Compact / Half-day coverage / Full-day event coverage“ |
| C-106 | Fixed | fq | „Can we get in touch at short notice?“ |
| C-107 | Fixed (en) / Rest für build.py | en | cta firma „Tell us about your project“; `LOOK["en"]["side_h_firma"]` in build.py |
| C-108 | Fixed (Inhaltsdateien) | co | „priced by filming time“; `LOOK.en` in build.py prüfen |
| C-109 | Fixed | en | „First Video Cut in 48 h“ |
| C-110 | Fixed | i18, es, xl | „entrevistas breves“ / „discursos“ |
| C-111 | Fixed | i18, es | „Consultar disponibilidad“, „solicitud sin compromiso“ |
| C-112 | Fixed | i18 | „Producción de vídeo fiable y profesional.“ |
| C-113 | Fixed | i18 | „datos del evento“ |
| C-114 | Fixed | es, i18, xl, fq | einheitlich „tarde-noche“ |
| C-115 | Fixed | es | „en un máximo de 48 horas después del evento“ |
| C-116 | Fixed | es | „Discreción“ / „Combinables“ |
| C-117 | Fixed | xl, fq, i18 | ES-Formulierungen geglättet |
| C-118 | Fixed | es | „Vídeo científico/industrial“ |
| C-120 | Für build.py (nicht umgesetzt) | – | Honeypot-Label EN „Please leave empty“ / ES „Deje este campo vacío“ |
| C-121 | Für build.py/static (nicht umgesetzt) | – | `site.js` Mail-Fallback-Betreff „Buchungsanfrage“ → „Anfrage“ |
| C-122 | Fixed | i18 | err_links „höchstens zwei Links“ (DE/EN/ES) |
| C-123 | Nicht umgesetzt – kein Änderungsbedarf | – | Kennzeichnung „(DE)“ ist korrekt |
| C-124 | Für build.py (nicht umgesetzt) | – | Hinweis „nicht enthalten / auf Anfrage“ unter Summe (booking_i18n) |
| C-130 | Nicht umgesetzt – BD-25 offen (Recht) | – | Datenschutz-Hosting-Aussage nur nach rechtlicher Prüfung ändern |
| C-131 | Fixed | co | Datenschutz: „Die meisten Videos … von Vimeo; einige kurze Clips auf unserem Webserver“ |
| C-132 | Fixed (automatisch) | – | JSON-LD übernimmt geänderte desc/faq |
| C-133 | Nicht umgesetzt – regelkonform | – | Keine Adressänderung (Entscheidung 7) |

## Offene Reste in fremden Dateien (gefunden beim Gegenlesen von dist/)
- `booking_i18n.py`/`offer.py`: EN „Short statements from guests, speakers …“ → „Short interviews with guests, speakers or management (on request)“; ES „Entrevistas breves / declaraciones“ → „Entrevistas breves / frases destacadas“.
- `build.py` `LOOK["es"]["side_vat"]` „sin IVA, más 19 % de IVA“ → „más 19 % de IVA“; ES side_point „más (sin IVA)“ → „más IVA“.
- `build.py` `UI_DE["book_btn"]` „Paket buchen“ → „Projekt anfragen“; `UI_DE["cta"]["event"][2]` „Paket buchen“ → „Verfügbarkeit prüfen“; `UI_DE["cta"]["firma"][2]` „Erstgespräch vereinbaren“ → „Projekt anfragen“.
- `build.py` `HOME_EXTRA["de"]["team_p"]` „ein eingespieltes Team für …“ → „Je nach Projekt stellen wir das passende Team für Kamera, Ton, Licht, Bildregie und Schnitt zusammen.“

## Zählung
Fixed (inkl. teilweise fixed mit Rest für build.py: C-001, C-014, C-032, C-054, C-067, C-107): 82 · Neutral formuliert – BD offen: 3 (C-025, C-057, C-063) · Für build.py (ganz): 11 (C-003, C-005, C-006, C-013, C-036, C-040, C-069, C-076, C-120, C-121, C-124) · Nicht umgesetzt: 10 (C-033, C-056, C-058, C-071, C-072, C-077, C-086, C-123, C-130, C-133) – Summe 106

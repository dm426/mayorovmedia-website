# mayorovmedia-website

Website von Mayorov Media (mayorovmedia.com) – Foto, Video, Livestream in Frankfurt.
Veröffentlicht wird mit GitHub Pages aus dem Ordner `docs/` im Zweig `main`.

## Aufbau

| Datei / Ordner | Inhalt |
|---|---|
| `content.py` | Startseite (Deutsch/Englisch), Pakete, Videos, Blog, Impressum/Datenschutz |
| `i18n.py` | Startseite Spanisch, Navigation, Buchung, Formulare, Referenzen (DE/EN/ES) |
| `pages.py` | Leistungsseiten, Fallbeispiele (Projekte), Ratgeber und Filmverzeichnis |
| `faq.py` | Häufige Fragen in drei Sprachen |
| `reviews.json` | Kundenbewertungen der Startseite |
| `static/` | Bilder, Schriften, Video, CSS, JavaScript (Quelle) |
| `build.py` | Baut aus den Inhalten die fertigen Seiten |
| `docs/` | Fertige Website – genau dieser Ordner ist online |
| `contact_email.txt` | Kontaktadresse, die in die Seiten eingesetzt wird |
| `web3forms_key.txt` | Zugangsschlüssel des Formular-Dienstes (fehlt die Datei, öffnen Formulare das Mailprogramm) |
| `SEO.md` | Suchbegriffe je Seite, Hashtags, Schritte für Google |
| `UMSTELLUNG.md` | Schritt für Schritt: Domain von Carrd auf diese Seite umstellen |
| `OFFENE_PRUEFSTELLEN.md` | Was noch unbestätigt oder weggelassen ist |
| `UEBERGABE_07-12-2026_REFERENZEN.md` | Bestätigte Referenzen und Fakten aus dem SEO-Chat (eingebaut) |

## Sprachen und Adressen
Deutsch `/`, Englisch `/en/`, Spanisch `/es/`. Buchung: `/buchen/`, `/en/booking/`, `/es/reservar/`. FAQ: `/faq/`, `/en/faq/`, `/es/preguntas-frecuentes/`.
Leistungsseiten, Projekte, Ratgeber und Blog gibt es nur auf Deutsch.

## Buchung und Formulare
- Buchung: Paket (2/4/8 Std.) wählen, Fotos dazu oder nicht, Eckdaten eintragen. Die Summe wird live berechnet. `…/buchen/?paket=8h&fotos=1` wählt vor (gut für Links in Mailings).
- Versand über Web3Forms. Spamschutz ohne Rätsel für Besucher: zwei unsichtbare Felder, Mindestzeit von 4 Sekunden, Versand nur mit JavaScript, höchstens zwei Links, höchstens vier Anfragen pro Stunde je Browser, dazu die Spamprüfung des Dienstes.

## Seite ändern

1. Texte in `content.py`, `i18n.py`, `pages.py` oder `faq.py` (oder Bilder in `static/`) ändern.
2. Seiten neu bauen: `python3 build.py`
3. Änderung committen und nach `main` bringen – GitHub Pages aktualisiert die Seite danach automatisch (ca. 1–2 Minuten).

Nicht direkt in `docs/` ändern: Der Ordner wird bei jedem Bauen neu erzeugt.

## Feste Regeln

- Kein SEA/Ads-Tracking auf der Seite.
- Impressum/Datenschutz: Daniel Mayorov, Seehofstr. 35, 60594 Frankfurt am Main.
- Pakete: 2 Std. 890 €, 4 Std. 1.490 €, 8 Std. 1.990 €; Fotos 400 € extra.
- Mayorov Media bleibt getrennt von ExpoMedia.
- FAQ und Formulartexte nennen nur bestätigte Preise und Zusagen. Texte immer in allen drei Sprachen pflegen.
- Nichts Unbestätigtes veröffentlichen: gelbe „Prüfen"-Stellen aus Entwürfen weglassen und in `OFFENE_PRUEFSTELLEN.md` notieren.
- Vimeo-Filme laden erst nach Klick (Datenschutz); Vorschaubilder liegen lokal in `static/img/video/`.

## Eigene Domain
Siehe `UMSTELLUNG.md`.

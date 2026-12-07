# mayorovmedia-website

Website von Mayorov Media (mayorovmedia.com) – Foto, Video, Livestream in Frankfurt.
Veröffentlicht wird mit GitHub Pages aus dem Ordner `docs/` im Zweig `main`.

## Aufbau

| Datei / Ordner | Inhalt |
|---|---|
| `content.py` | Startseite (Deutsch/Englisch), Pakete, Videos, Blog, Impressum/Datenschutz |
| `pages.py` | Leistungsseiten, Fallbeispiele (Projekte) und Ratgeber samt Filmverzeichnis |
| `OFFENE_PRUEFSTELLEN.md` | Was aus dem Content-Entwurf noch unbestätigt oder weggelassen ist |
| `reviews.json` | Kundenbewertungen |
| `static/` | Bilder, Schriften, Video, CSS, JavaScript (Quelle) |
| `build.py` | Baut aus den Inhalten die fertigen Seiten |
| `docs/` | Fertige Website – genau dieser Ordner ist online |
| `contact_email.txt` | Kontaktadresse, die in die Seiten eingesetzt wird |

## Seite ändern

1. Texte in `content.py` bzw. `pages.py` (oder Bilder in `static/`) ändern.
2. Seiten neu bauen: `python3 build.py`
3. Änderung committen und nach `main` bringen – GitHub Pages aktualisiert die Seite danach automatisch (ca. 1–2 Minuten).

Nicht direkt in `docs/` ändern: Der Ordner wird bei jedem Bauen neu erzeugt.

## Feste Regeln

- Kein SEA/Ads-Tracking auf der Seite.
- Impressum/Datenschutz: Daniel Mayorov, Seehofstr. 35, 60594 Frankfurt am Main.
- Pakete: 2 Std. 890 €, 4 Std. 1.490 €, 8 Std. 1.990 €; Fotos 400 € extra.
- Mayorov Media bleibt getrennt von ExpoMedia.
- Nichts Unbestätigtes veröffentlichen: gelbe „Prüfen"-Stellen aus Entwürfen weglassen und in `OFFENE_PRUEFSTELLEN.md` notieren.
- Vimeo-Filme laden erst nach Klick (Datenschutz); Vorschaubilder liegen lokal in `static/img/video/`.

## Eigene Domain (noch offen)

Die Domain mayorovmedia.com ist bei Wix registriert und zeigt noch auf die alte Carrd-Seite.
Für die Umstellung: in `docs/` (über `build.py`) eine Datei `CNAME` mit `mayorovmedia.com` anlegen,
in den GitHub-Pages-Einstellungen die Domain eintragen und bei Wix die DNS-Einträge auf GitHub Pages umstellen.

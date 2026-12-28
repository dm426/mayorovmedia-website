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
| `jobs.py` | Freelancer-Pool (`/freelancer-pool/`, `/en/freelancers/`, `/es/freelancers/`) – Regeln stehen oben in der Datei |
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
- Adressen: Die Privatadresse (Seehofstr. 35, 60594 Frankfurt am Main) steht **nur** im Impressum und in der Datenschutzerklärung (Pflichtangabe) – nirgends sonst, auch nicht in Fußzeile, Texten oder strukturierten Daten. Beide Rechtsseiten sind für Google gesperrt (`noindex`, nicht in der Sitemap, Adresse mit `data-nosnippet`). Überall sonst gilt die Büroadresse Platz der Einheit 2, 60327 Frankfurt am Main (kein Postempfang); der Kontaktblock der Fußzeile trägt `data-nosnippet`, damit Google ihn nicht als Vorschautext nimmt.
- Pakete: 2 Std. 890 €, 4 Std. 1.490 €, 8 Std. 1.990 €; Fotos 400 € extra.
- Mayorov Media bleibt getrennt von ExpoMedia.
- FAQ und Formulartexte nennen nur bestätigte Preise und Zusagen. Texte immer in allen drei Sprachen pflegen.
- Nichts Unbestätigtes veröffentlichen: gelbe „Prüfen"-Stellen aus Entwürfen weglassen und in `OFFENE_PRUEFSTELLEN.md` notieren.
- Vimeo-Filme laden erst nach Klick (Datenschutz); Vorschaubilder liegen lokal in `static/img/video/`.

## Eigene Domain
Siehe `UMSTELLUNG.md`.

## Stand 08.12.2026 (abends)
- **Drei Sprachen vollständig:** Leistungsseiten, Fallbeispiele und Ratgeber gibt es jetzt auch auf Englisch (`pages_en.py`, unter `/en/…`) und Spanisch (`pages_es.py`, unter `/es/…`). Schlüssel ist immer der deutsche Pfad aus `pages.py`. Wer einen deutschen Text ändert, ändert denselben Abschnitt in beiden Dateien mit. Der Blog bleibt deutsch.
- **Regel:** Neue Seite = Eintrag in `pages.py` **und** in `pages_en.py` + `pages_es.py` (Texte, Pfad in `SLUGS`). Neuer Film = Eintrag in `FILME` und in `FILMS` beider Sprachdateien, Vorschaubild nach `static/img/video/<nummer>.jpg`.
- **Heller Entwurf:** Die Adresse mit `?design=hell` zeigt die ganze Seite im hellen Entwurf, `?design=dunkel` schaltet zurück (gilt nur im eigenen Browserfenster). Die Regeln stehen am Ende von `static/css/site.css` unter `html.hell`. Nach Daniels Freigabe wird der Entwurf zum Standard und der Umschalter in `build.py` (`head()`) entfernt.
- **Hintergrundvideo:** wird erst nach dem Seitenaufbau geladen; am Handy die kleinere Fassung `bg-s.mp4`, im Datensparmodus nur das Standbild.
- **Neu auf der Startseite:** Kennzahlen-Leiste und Abschnitt „So arbeiten wir" mit den Behind-the-Scenes-Clips (Vimeo 790785844, 783682791, 846428069). Fußball-Beispiel (Vimeo 718310627) steht bei den Referenzfilmen der Eventfilm-Seite.

## Stand 08.12.2026 (20:30)
- **Helles Design ist Standard** (Daniel: „hell übernehmen"). Der Umschalter `?design=` ist entfernt; `<html class="hell">` steht fest in `head()`. Die dunklen Grundregeln bleiben in `site.css` als Basis, die hellen Regeln stehen darunter.
- **Feste Regeln aus Daniels Korrektur:** Knöpfe mindestens 0,92rem groß und mit klarem Kontrast (auf Hell: weiß mit dunklem Rand oder Rot mit Weiß); das Google-Logo bei den Bewertungen ist 18 px hoch (`.g img`).
- **Domain:** `docs/CNAME` wird bei jedem Bau geschrieben. Nie entfernen.

## Bildquelle für später (15.12.2026)
- Daniel hat einen Ordner mit Behind-the-Scenes-Fotos freigegeben: `G:\Andere Computer\Mein Laptop PCZ\3_ich - Bilder von mir - Marketing\BTS from all shoots - Sewa\BTS from all shoots` (rund 320 Dateien, überwiegend iPhone-HEIC, dazu JPG und einige DNG, Aufnahmen 2024–2025). Noch nichts davon eingebaut und noch nicht gesichtet.
- Vor dem Einbau klären: Welche Fotos stammen von Mayorov-Media-Drehs (nicht ExpoMedia-Messen)? Erkennbare Personen und Kundenlogos nur mit Daniels Freigabe. HEIC vor dem Einbau in JPG umwandeln und verkleinern.

## Stand 15.12.2026: neues Kopfvideo, eigener Team-Clip, Standbilder
- **Quellen von Daniel:** `eventfilm_showreel_1080p.mp4` (Showreel, 37 s, 1920×1080) und `Danya_Showreel-neu_ESCRS_Katya.mp4` (Behind the Scenes, 18 s, 4K). Die Originale liegen nicht im Projekt (zu groß); bei Bedarf neu von Daniel holen.
- **Kopfvideo** (`static/video/bg.mp4` 1280×720, `bg-s.mp4` 640×360, je 23 s, ohne Ton): zuerst 10,6 s Team bei der Arbeit (BTS-Clip 5,13–13,97 s, auf 83 % verlangsamt), dann 12,4 s Eventszenen aus dem Showreel, Schluss mit „You never work alone". Bewusst weggelassen: Logo-Abspann (Endlosschleife), Aufnahmen mit Kindern, der Politiker am Anfang des Showreels, das Commerzbank-Logo. `hero-poster.jpg` ist das erste Bild des Videos.
- **Eigener Clip** `static/video/behind-the-scenes-kongressfilm-frankfurt.mp4` (14 s, 1280×720, ohne Ton, weil die Musiklizenz für die Website nicht geklärt ist): steht auf der Eventtag-Seite als echtes Video mit VideoObject-Angaben (`contentUrl`), damit Google es als Video dieser Seite erkennen kann. Texte in `BTS_CLIP` in `build.py`.
- **Sechs Standbilder** `static/img/content/bts-*.jpg` (1600×900) mit beschreibenden Dateinamen und Bildtexten in drei Sprachen (`BTS_STILLS`): Eventtag-Seite (alle sechs), Startseite „So arbeiten wir" und Konferenz-Seite (je drei). Nur Bilder, auf denen das eigene Team zu sehen ist.
- **Regel:** Für Bilder und Videos auf der Seite keine Aufnahmen mit Kindern, keine erkennbaren Dritten als Standbild und keine Kundenlogos ohne Daniels Freigabe.
- **Nachtrag 15.12.2026:** Der Team-Clip läuft jetzt mit Ton (Daniel: „uns gehört die Musik immer" – gilt als feste Regel für eigenes Material). Kopfvideo am Rechner auf 2,5 MB verkleinert (gleiche Auflösung 1280×720, stärker komprimiert; im Vergleich kein sichtbarer Unterschied). Titel „ESCRS-Kongress in Frankfurt" und die zwei kurz sichtbaren Außenstehenden sind von Daniel bestätigt.
- **Regel Formulare (15.12.2026):** Im hellen Design bei Feldern immer `background-color` setzen, nie `background` – die Kurzform löscht Größe und Position des Pfeils im Auswahlfeld (dunkler Balken mit Riesenpfeil). Nach CSS-Änderungen Kontakt- und Buchungsformular am Rechner und Handy ansehen.
- **Regel Pakete (Daniel, 15.12.2026):** Die Leistungen der drei Pakete stehen immer zeilengenau auf gleicher Höhe nebeneinander (Startseite und Buchung, alle Sprachen). Ist ein Beschreibungstext kürzer, bleibt dort eine Lücke. Umgesetzt mit CSS-Subgrid am Ende von `site.css`; die Karten rechnen mit genau 5 Leistungen – kommt eine dazu, `span 5`/`span 8`/`span 9` anpassen.
- **Durchsicht 15.12.2026:** Jeder Ratgeber braucht ein Vorschaubild (`image` in `pages.py`), sonst erscheint in der Übersicht eine leere dunkle Fläche. Der Kopfbereich zeigt ein Standbild, wenn Besucher Animationen abgeschaltet haben. Nach Designänderungen alle Seiten am Rechner und Handy ansehen.

## Stand 17.12.2026: Projekte als Bildraster, Themen statt „Ratgeber", Dankesmeldung
- **Ratgeber-Übersicht:** Über jedem Ratgeber steht das Thema des Artikels (Feld `kicker` in `pages.py`, `pages_en.py`, `pages_es.py`), nicht mehr das Wort „Ratgeber". **Regel:** Jeder neue Ratgeber bekommt als `kicker` sein Thema in zwei, drei Wörtern (z. B. „Kosten & Pakete").
- **Projekte-Übersicht** (`overview("projekt")` in `build.py`, Regeln `.proj-*` am Ende von `site.css`): Bildraster statt Liste. Erstes Projekt groß über die ganze Breite, danach zwei Spalten; Thema als rotes Etikett, Titel auf dem Bild, Kurztext erscheint am Rechner beim Überfahren, Bild zoomt leicht. Am Handy eine Spalte ohne Kurztext. Die Karten blenden beim Scrollen sanft ein (nur wenn der Browser es kann und Besucher Animationen nicht abgeschaltet haben). Jedes Projekt braucht ein Querformat-Bild (`image`).
- **Dankesmeldung der Formulare:** Die zwei Sätze stehen in zwei Zeilen (Umbruch nach dem ersten Satz von `ok_p`), die Telefonnummer bricht nicht um (`.nowrap`).

## Stand 17.12.2026 (abends): Agentur-Look, Stufe 1 („Kino")
Auslöser: Look-and-Feel-Analyse durch einen Webdesign-Agenten (Noten 2–6 von 10). Daniel: „Der Look muss einer modernen Agentur gerecht werden", Umbau in Schritten, immer wieder neu bewerten.
- **Gestaltungsrichtung „Kino":** Kopfbereich und Filmflächen dunkel (`--kino:#0f0f13`), alles zum Lesen und Buchen hell (Weiß, Wechselband `--fog:#f2f2ef`). **Ein Markenrot `#cc171b`** (gemessen am Punkt im Logo) – kein anderes Rot mehr verwenden.
- **Schriften:** Titel in Archivo (breit gesetzt, `font-stretch:112%`, selbst gehostet, OFL-Lizenz in `static/fonts/archivo-LICENSE.txt`), Text weiter Source Sans 3. Titel linksbündig, normale Schreibweise, keine Großbuchstaben-Zeilen mehr; Knöpfe rund und in normaler Schreibweise.
- **Startseite:** durchgehende Bänder (`.band`, `.band.dark`, `.band.fog`, Inhalt `.band-in` 1200 px) statt Kästen. Reihenfolge: Kopf mit Kennzahlen → Kundenleiste (einfarbig) → Eventfilme → Leistungen → Preise → Bewertungen → So arbeiten wir → Eindrücke → Track Record → Service → Mehrwert → FAQ → Abschluss → Kontakt. Kurztext im Kopf und weitere neue Wörter stehen in `LOOK` in `build.py` (drei Sprachen).
- **Kopfvideo:** Reihenfolge getauscht – erst die hellen Eventszenen, dann das Team (vorher umgekehrt); `hero-poster.jpg` ist das neue erste Bild.
- **Filme** öffnen groß in einem Fenster über der Seite (`<dialog class="lightbox">`, Vimeo weiterhin erst nach Klick). Alles mit `data-vimeo` öffnet das Fenster, auch der Knopf „Eventfilm ansehen" im Kopf.
- **Pakete:** „Low-Budget" heißt jetzt **„Kompakt"** (EN „Compact", ES „Compacto"); das Halbtagspaket ist als „Empfohlen" markiert (dunkle Karte, roter Knopf). Die Subgrid-Regel (Leistungen zeilengenau) gilt weiter.
- **Handy:** Menü-Knopf mit aufklappender Navigation; fester Buchen-Balken unten („Eventfilm ab 890 €"), der im Kopfbereich, beim Kontaktformular, in der Fußzeile und auf der Buchungsseite ausgeblendet ist.
- **Bewegung** (alles nur, wenn Besucher Animationen nicht abgeschaltet haben): Kopfbereich baut sich einmal auf, Kennzahlen zählen einmal hoch, Inhalte blenden beim Scrollen einmalig ein (Klasse `.rv`, setzt `site.js` nur für Elemente unterhalb des ersten Bildschirms), weiche Seitenübergänge (`@view-transition`).
- **Unterseiten:** kein weißer Kasten mehr, Lesespalte 820 px; Ratgeber-/Blogkarten als Zeilen; Abschluss-Kasten dunkel. Ratgeber-Vorschaubilder sind Fotos statt Diagramme (die Diagramme bleiben im Artikel).
- **Cookie-Hinweis:** bleibt der Dienst FreePrivacyPolicy mit Google Analytics nach Einwilligung, ist aber im eigenen Stil (Regeln am Ende von `site.css`); „Akzeptieren" und „Ablehnen" sehen gleich aus.
- **Offen für die nächsten Stufen:** Startseite kürzen (v. a. am Handy sehr lang: Service, Mehrwert, Abschluss), Projektseiten mit großem Kopfbild und Kennzahlenzeile, Leistungsseiten mit Bild im Kopf und Ablauf als Schritte, Diagramme im Markenstil neu zeichnen, kurze stumme Vorschau-Clips beim Überfahren der Filmkacheln, schärferes Kopfvideo (braucht die Originale von Daniel in 1920 px), Summenleiste auf der Buchungsseite am Handy.

## Stand 17.12.2026 (spät): Agentur-Look, Stufe 2
Nach Stufe 1 hat der Webdesign-Agent neu bewertet (Schnitt 4,9 → 6,9; Urteil: „saubere, moderne Vorlage, noch kein beeindruckender Agentur-Auftritt"). Daniels Entscheidungen dazu: Startseite kürzen ist in Ordnung; der Satz „oft sogar allein" wird gestrichen; ein schärferes Kopfvideo gibt es nicht, also andere Lösung.
- **Regel Teamgröße (Daniel, 17.12.2026):** Auf der Seite steht nirgends mehr „kleines Team" oder „oft allein". Die Teamgröße bleibt offen und richtet sich nach dem jeweiligen Projekt (Startseite, FAQ, Blog, drei Sprachen).
- **Kopfbereich mit Sucherfenster:** Das Kopfvideo liegt nur in 1280×720 vor. Deshalb läuft es nicht mehr über die ganze Breite, sondern in Originalgröße in einem Fenster rechts neben dem Titel (`.finder`), eingerahmt von zwei Ecken und dem roten Punkt wie im Logo. Dahinter liegt das Standbild stark weichgezeichnet als Lichtstimmung. Am Handy steht das Fenster über dem Titel.
- **Sucherecken als Markenelement:** Dieselben Ecken erscheinen beim Überfahren auf Film- und Projektkacheln (`.vid::before`, `.proj-card::before`).
- **Startseite gekürzt:** „Unser Service", „Unser Mehrwert" und der Abschluss sind zu einem Band mit drei Gründen geworden (`LOOK[...]["why"]`, Überschrift ist der Satz „Gutes Handwerk statt Künstlerattitüde."). Die Langtexte stehen jetzt auf der Leistungsseite Eventfilm (Anker `#arbeitsweise`), sie werden dort in `content_page()` aus `T[lang]` eingefügt. Am Handy: Filme zweispaltig, Leistungen nur als Titelzeilen.
- **Bewertungen:** drei ausgewählte, gleich hohe Karten (`REV_PICK` in `build.py`), der Rest über den Google-Link.
- **Unterseiten:** gleiche linke Kante wie die Startseite, Text in Lesebreite (760 px), erstes Bild der Projektseiten groß; Abläufe („1. … 2. …") werden automatisch zu nummerierten Schritten (`ol.steps`); der Vimeo-Hinweis steht unter dem Filmraster.
- **Buchung:** am Handy bleibt die Summe als Leiste unten sichtbar („Zur Anfrage" springt zum Absende-Knopf); der Knopf „Buchen" in der Kopfzeile ist auf der Buchungsseite ausgeblendet.
- **Cookie-Hinweis:** am Rechner schmale Leiste am unteren Rand.
- **Weiter offen:** Teamfoto (Daniel sucht eines), Standbilder aus den fertigen Filmen als Projekt-Titelbilder, kurze stumme Vorschau-Clips für die Filmkacheln, Leistungsseiten mit Bild im Kopf, Diagramme im Markenstil, einheitliche Knopftexte.

## Stand 17.12.2026 (nachts): Agentur-Look, Stufe 3 – Bilder von Daniel
Daniel hat sechs Bilder geschickt (Chat, 17.12.2026). Eingebaut sind fünf, alle unter `static/img/content/`:
- `kameramann-eventfilm-gegenlicht.jpg` (+ `-s` fürs Handy): **Kopfbild der Startseite** – scharfes Foto links, Titel rechts (`.hero-pic`), leichtes Heranfahren beim Laden. Löst das Problem des unscharfen Kopfvideos endgültig. Auch Kopfbild der Leistungsseite Eventfilm.
- `interview-set-lager-kontrollmonitor.jpg`, `team-mayorov-media.jpg`, `team-delorean-museum-fuer-kommunikation.jpg`: drei Bilder im Band „So arbeiten wir" (`TEAM_PICS` in `build.py`, Bildtexte in drei Sprachen).
- `interview-dreh-lager-team.jpg`: Titelbild des Projekts „Recruitingfilm Geiger" in der Projekte-Übersicht.
- **Nicht eingebaut:** das Dachterrassen-Foto mit den „USA"-Buchstaben – es trägt den Vermerk „© Jens Braune del Angel"; erst nach Daniels Bestätigung verwenden, dass das Foto mit diesem Vermerk auf die Seite darf.
- **Kopfvideo** (`bg.mp4`) läuft jetzt im Sucherfenster im Band „So arbeiten wir" und lädt erst, wenn es in Sicht kommt (spart beim Seitenaufruf rund 3 MB).
- **Leistungsseiten** haben ein Kopfbild direkt unter dem Titel (`LEAD_IMG` in `build.py`; neue Leistungsseite = dort ein Bild eintragen).
- **Knopftexte vereinheitlicht:** überall „Paket buchen" (EN „Book a package", ES „Reservar un paquete"); in der Kopfzeile kurz „Buchen"; an den Paketen bleibt „2/4/8 Std. buchen", im Formular „Buchung anfragen".

## Stand 17.12.2026 (nachts): dritte Bewertung und Korrekturen
Dritte Bewertung des Webdesign-Agenten: Schnitt 4,9 → 6,9 → 7,7 (Startseite „zu etwa 80 % Agentur", Unterseiten „etwa 60 %"). Sofort behoben:
- **Kopfbereich:** Titel lag bei 1024–1440 px auf Hand und Kamera. Das Motiv sitzt jetzt weiter links, die Textspalte beginnt später; unter 1200 px steht das Foto oben und der Text darunter. **Regel:** Nach jeder Änderung am Kopfbereich bei 1024, 1280, 1366, 1440 und 1920 px prüfen, dass der Titel das Motiv nicht berührt.
- **Englische und spanische Startseite** zeigen englische Bewertungen (`REV_PICK_EN`), die deutsche zeigt deutsche (`REV_PICK`).
- **Buchen-Balken am Handy** erscheint erst, wenn der Kopfbereich aus dem Bild ist (verdeckte vorher die Kennzahlen).
- Leistungsseite Eventfilm hat ein anderes Kopfbild als die Startseite; Sprachumschalter am Handy größer; Abstand unter „So arbeiten wir".
- **Offen laut Agent (nach Wirkung):** Unterseiten gliedern (Kopfbild randlos, Randspalte mit Preis und Knopf, eine rechte Kante, Faktenzeile statt zwei grauer Kästen auf Projektseiten); Vorschau-Clips auf den Filmkacheln (braucht die Filme als Datei); bessere Titelbilder für Medizin-Gipfel und Klinik (braucht Material); weitere scharfe Fotos für Kopfbilder; Zahl der Google-Bewertungen in der Bewertungszeile.

## Stand 18.12.2026: Stufe 4 – Daniels Textkorrekturen, Slogan, Unterseiten, Sprachstand
**Feste Regeln aus Daniels Korrekturen (17./18.12.2026):**
- **Keine Fachwörter, die Kunden nicht kennen** („Totale", „Shotlist", „lange Brennweite" sind ersetzt). Vor dem Veröffentlichen neuer Texte darauf prüfen.
- **Zeitangaben eindeutig:** nie „am Tag danach" oder „am Folgetag" ohne Bezug – immer „am Folgetag der Veranstaltung" bzw. „am Tag nach dem Event".
- **Arbeitssprachen: Deutsch und Englisch** (nicht mehr Spanisch). Die spanische Sprachfassung der Website bleibt bestehen.
- Der Satz „Nichts, was Sie nicht abgenommen haben, wird veröffentlicht." steht nicht mehr unter „Was in jedem Paket gilt". (Ähnlich formuliert steht die Aussage noch in den Fragen „Können wir Aufnahmen entfernen lassen?" und „Wer sieht den Film vor der Veröffentlichung?" – Daniel ist informiert.)
- **Slogan „Gutes Handwerk statt Künstlerattitüde."** (Daniel: beschreibt den Fokus): Überschrift über den drei Gründen direkt nach den Eventfilmen und in der Fußzeile jeder Seite (`t['lead2']`).
- **Projekte:** Die Geiger-Produktion steht immer zuerst und groß (`PROJ_FIRST`), der Medizin-Gipfel zuletzt (`PROJ_LAST`). Die Reihenfolge ändert sich nicht von selbst. Der IME-Film ist von der Medizin-Gipfel-Seite entfernt (kommt an anderer Stelle vor).
- **Bewertungen:** 15 Google-Bewertungen (Angabe von Daniel, 17.12.2026; per Websuche nicht nachprüfbar). Steht in der Bewertungszeile der Startseite und auf den Leistungsseiten (drei Sprachen). Bei neuen Bewertungen beide Stellen ändern.
- Das Dachterrassen-Foto mit „USA" ist nicht eingebaut (Vermerk von Jens Braune im Bild; nur ohne Vermerk erlaubt, nicht wegschneiden).

**Neu gebaut:**
- **Abschnittskopf:** Der kurze Satz steht direkt unter dem Titel (vorher weit rechts, Daniel: „sieht nicht gut aus"). Foto-Zusatz bei den Preisen als eigene Zeile mit Pluszeichen (`.addon`).
- **Unterseiten:** Text links, rechts eine mitlaufende dunkle Randspalte mit Preis ab 890 €, drei Fakten, „Paket buchen" und Telefon (`.page-cols`, `.page-side`; Texte in `LOOK`). Projektseiten: Bild groß direkt unter dem Titel, Fakten als Zeile darunter.
- **Film zum Klinik-Projekt** von YouTube (`YT_FILM`), Laden erst nach Klick über youtube-nocookie.com; im Datenschutztext ergänzt (Abschnitt „Vimeo und YouTube"). Kacheln mit `data-yt` öffnen das Film-Fenster wie die Vimeo-Kacheln.
- **Englisch und Spanisch auf dem Stand der deutschen Leistungsseiten:** Die deutschen Leistungsseiten waren seit 08.–10.12.2026 rund viermal so lang wie die englischen und spanischen. Die fehlenden Abschnitte, Regeln, Einsatzgebiet, Referenzliste und Fragen stehen jetzt übersetzt in `pages_extra_loc.py` und werden von `build.py` eingefügt. **Regel:** Wer einen dieser Abschnitte auf Deutsch ändert, ändert `pages_extra_loc.py` mit.
- Weiterhin nur auf Deutsch (gewollt): Blog, die Seiten „Videograf in Frankfurt" und „Eventfilm im Rhein-Main-Gebiet", die Hashtags unter den Artikeln.

**Nicht gelungen:** Vorschau-Clips für die Filmkacheln. Die Vimeo-Filme lassen sich von der Arbeitsumgebung aus nicht herunterladen (Vimeo verlangt eine Anmeldung). Lösung: Daniel lädt die sechs Filme der Startseite in sein Vimeo-Konto eingeloggt herunter oder legt die Dateien in einen freigegebenen Ordner; dann je 3–5 Sekunden stumm schneiden (ca. 640 px, 300–500 KB) und beim Überfahren der Kachel abspielen.

## Stand 18.12.2026 (mittags): Stufe 5 – Vorschau-Clips, Handy-Fehler behoben
- **Vorschau-Clips auf den sechs Eventfilm-Kacheln:** stumme Clips von 3–4,5 Sekunden (640 px, 70–460 KB) in `static/video/vorschau/<Vimeo-ID>.mp4`. Liegt dort eine Datei mit der Vimeo-ID, bekommt die Kachel sie automatisch (`video_tile()` in `build.py`). Am Rechner spielt der Clip beim Überfahren, am Handy bei der Kachel in der Bildmitte; nicht im Datensparmodus, bei langsamer Verbindung oder reduzierter Bewegung. Geladen wird erst bei Bedarf, nur lokal.
- **Woher die Clips kommen:** Download über Daniels Chrome aus seinem eigenen Vimeo-Konto (Videoseite → drei Punkte → Herunterladen → 540p), dann aus dem Ordner Downloads geholt und geschnitten. Von der Arbeitsumgebung direkt geht der Vimeo-Download nicht.
- **Regeln für die Auswahl der Ausschnitte:** keine Kinder, keine erkennbaren Personen als Hauptmotiv, keine großen Kundenlogos, keine eingebrannten Untertitel (beim CommerzReal-Film ist der untere Bildrand deshalb abgeschnitten). Gewählt: Boote auf dem See, Wunderkerzen, Skyline bei Nacht, Festhalle mit Deko, Stadion/Torwart, Konferenzsaal in der Totalen.
- **Fehler am Handy behoben** (aus der vierten Bewertung): Auf Leistungsseiten und im Kosten-Ratgeber war der Text rechts abgeschnitten, weil die Textspalte breiter als der Bildschirm wurde. Regel: Spalten in einem Raster immer mit `minmax(0,1fr)` bzw. `min-width:0` anlegen und jede neue Unterseite am Handy (390 px) prüfen.
- Telefonnummer wird überall als „+49 176 2266 2285“ geschrieben.

## Stand 18.12.2026 (nachmittags): Kernaussagen auf der Eventfilm-Seite markiert
- Daniel: Die Abschnitte „Unser Service" und „Unser Mehrwert" (Eventfilm-Seite, Anker `#arbeitsweise`) sind die stärksten Inhalte der Website.
- In jedem Punkt ist die Kernaussage mit `<strong>` umschlossen (`service_points`/`value_points` in `content.py` DE/EN und `i18n.py` ES). Die Listen tragen `class="kern"`; das CSS am Ende von `site.css` hinterlegt die Kernaussagen fett und wie mit einem Textmarker in Markenrot.
- **Regel:** Neue oder geänderte Punkte in diesen beiden Abschnitten bekommen wieder genau eine markierte Kernaussage, in allen drei Sprachen.

## Stand 18.12.2026 (spätnachmittags): Arbeitsweise stärker verlinkt, Filmraster gerade
- **Startseite:** „Mehr über unsere Arbeitsweise“ ist kein kleiner Textlink mehr, sondern ein Knopf zwischen „Paket buchen“ und „Kontakt“ im Band „Gutes Handwerk statt Künstlerattitüde.“ (Daniels Vorschlag 2).
- **Fußzeile:** Der Slogan „Gutes Handwerk statt Künstlerattitüde.“ ist auf jeder Seite ein Link mit Pfeil auf `/eventfilm-frankfurt/#arbeitsweise` (in EN/ES auf die jeweilige Sprachfassung). Adresse kommt aus `arbeitsweise_href()` in `build.py` (Vorschlag 5).
- **Filmraster:** Die Kacheln (`<button class="vid">`) stehen jetzt oben bündig (`.vgrid>.vid{align-self:start}`). Vorher rutschte die rechte Kachel nach unten, wenn die Bildunterschrift links zweizeilig war. **Regel:** Nach Änderungen an Filmtiteln Raster am Rechner ansehen.

## Stand 18.12.2026 (abends): Stufe 6 – Leistungsseiten gestrafft, Spanisch vereinheitlicht
- **Leistungsseiten straffen, ohne Inhalt zu streichen** (Daniel: „ohne inhaltliche Verluste"): `tighten()` in `build.py` stellt kurze Abschnitte paarweise nebeneinander (`.duo`), macht „Häufige Fragen" zum Aufklappen und setzt nach dem Ablauf ein großes Bild (`MID_IMG`) und ein Kundenzitat (das zweite Zitat aus dem Preisabschnitt, `.quote.pull`). Texte werden dabei nie gekürzt – wer kürzen will, fragt Daniel.
- **Spanisch:** Stadtname einheitlich „Fráncfort" (Daniel, 18.12.2026) – geschieht automatisch beim Schreiben aller Seiten unter `es/`. Eigennamen (Messe Frankfurt, Flughafen Frankfurt, Museum für Kommunikation Frankfurt) und die Postanschrift bleiben deutsch. Anrede immer „usted" (Sie-Form), nie „tú".
- Doppelte Überschrift auf der englischen und spanischen Eventfilm-Seite behoben (`VALUE_H2`).
- Startseite: Abstand vor „Leistungen" und unter „Eindrücke" halbiert. Projektseiten am Handy: Faktenzeile kompakt (Bezeichnung links, Wert rechts).
- **Kopfbild „Eventfilm Frankfurt“** (Dachterrasse, zwei gut erkennbare Gäste): von Daniel am 18.12.2026 freigegeben („ja, kann bleiben“) – nicht erneut nachfragen.

## Stand 28.12.2026: Freelancer-Pool
- Neue Seite für freie Kameraleute, Fotografen, Cutter und Assistenz (`jobs.py`), nur im Fußbereich unter „Mehr" verlinkt, in der Sitemap, drei Sprachen.
- **Regel:** Nur ehrliche Angaben. Die Seite sagt offen, dass es ein Pool für projektweise Zusammenarbeit ist und keine feste Stelle. Keine erfundenen Stellen, keine JobPosting-Angaben für den allgemeinen Pool (Google erlaubt sie nur für konkrete offene Positionen). Konkreter Bedarf mit Termin und Ort = eigener Eintrag, erst dann JobPosting.
- Bewerbungen gehen per Mail an die Kontaktadresse; kein Formular, keine Speicherung auf der Website.

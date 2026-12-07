# SEO-Plan mayorovmedia.com (Stand 07.12.2026)

## Suchbegriffe je Seite
Jede Seite hat genau einen Haupt-Suchbegriff. Er steht im Seitentitel, in der Hauptüberschrift oder direkt darunter und in der Beschreibung.

| Seite | Haupt-Suchbegriff | Nebenbegriffe |
|---|---|---|
| `/` | Eventfilm Frankfurt | Eventfotograf Frankfurt, Eventvideo Rhein-Main, Videoproduktion Event |
| `/buchen/` | Eventfilm buchen | Eventfilm Paket, Videograf buchen Frankfurt |
| `/faq/` | Eventfilm FAQ | Eventfilm Kosten, Nutzungsrechte Eventfilm, Lieferzeit |
| `/eventfilm-frankfurt/` | Eventfilm Frankfurt | Firmenevent filmen, Aftermovie Frankfurt |
| `/konferenz-video-frankfurt/` | Konferenz Videoaufzeichnung Frankfurt | Kongress filmen, Vortrag aufzeichnen, Mehrkamera |
| `/eventfotograf-frankfurt/` | Eventfotograf Frankfurt | Eventfotografie Firmenevent, Konferenzfotograf |
| `/imagefilm-frankfurt/` | Imagefilm Frankfurt | Recruitingvideo, Unternehmensfilm, Employer Branding |
| `/projekte/…medizin-gipfel/` | Konferenz Videoaufzeichnung | Bildregie, drei Kameras |
| `/projekte/videodreh-klinik-op/` | Videodreh Klinik | OP filmen, Medizinfilm |
| `/projekte/recruitingfilm-geiger/` | Recruitingvideo drehen | Recruitingfilm Mitarbeitende |
| `/projekte/interviewfilm-frankfurt-mainufer/` | Interview Video Frankfurt | Wissenschaftsfilm |
| `/projekte/ausstellungseroeffnung-museum-frankfurt/` | Ausstellungseröffnung filmen | Museum Film Frankfurt |
| `/einblicke/eventtag-hinter-den-kulissen/` | Eventfilm Ablauf | Behind the Scenes |
| `/projekte/eventfilm-same-day-edit-frankfurt/` | Same Day Edit Eventfilm | Eventfilm am selben Tag |
| `/ratgeber/interview-video-unternehmen/` | Interview Video Unternehmen | Interview-Dreh Ablauf |
| `/ratgeber/konferenz-filmen-checkliste/` | Konferenz filmen Checkliste | Veranstalter Checkliste Video |
| `/ratgeber/eventvideo-verwendungen/` | Eventvideo nutzen | Speaker-Clips, Highlight-Film |
| `/ratgeber/eventfilm-kosten/` | Eventfilm Kosten | Was kostet ein Eventfilm, Preise Eventvideo |
| `/en/` | event videographer Frankfurt | event photographer Frankfurt, conference video Frankfurt |
| `/es/` | vídeo de eventos Frankfurt | fotógrafo de eventos Frankfurt, videógrafo Fráncfort |

Die Suchbegriffe sind begründete Annahmen. Sobald die Seite unter mayorovmedia.com läuft, zeigt die Google Search Console nach zwei bis vier Wochen, wonach wirklich gesucht wird; dann nachschärfen.

## Hashtags
Auf Fallbeispielen und Ratgebern stehen unten Themen-Hashtags (in `build.py`, Liste `TAGS`). Sie verlinken auf die passende Leistungsseite und stärken so die interne Verlinkung.
Für Social-Media-Beiträge zu den Seiten:
- Eventfilm: `#Eventfilm #Frankfurt #Firmenevent #Eventvideo #RheinMain`
- Konferenz: `#Konferenz #Kongress #Eventfilm #Frankfurt #Veranstalter`
- Imagefilm/Recruiting: `#Imagefilm #Recruiting #EmployerBranding #Unternehmensfilm`
- Eventfotografie: `#Eventfotografie #Eventfotograf #Frankfurt #Businessfotografie`

## Was technisch eingebaut ist
- Eigene Adresse, eigener Titel und eigene Beschreibung je Seite; genau eine Hauptüberschrift.
- Sprachverweise (hreflang) zwischen Deutsch, Englisch und Spanisch für Startseite, Buchung und FAQ.
- Strukturierte Daten: Firma (ProfessionalService), Angebote mit Preisen, FAQ, Artikel, Videos, Brotkrümel-Navigation.
- `sitemap.xml` mit Änderungsdatum, `robots.txt`, kanonische Adressen auf mayorovmedia.com.
- Fußzeile mit Links auf alle Leistungsseiten, Projekte, Ratgeber, FAQ und Buchung auf jeder Seite.
- Bilder mit Größenangaben und verzögertem Laden; Videos laden erst nach Klick.

## Nach der Domain-Umstellung (siehe UMSTELLUNG.md)
1. In der Google Search Console die Property mayorovmedia.com öffnen (oder anlegen) und `https://mayorovmedia.com/sitemap.xml` einreichen.
2. Startseite, `/buchen/`, `/faq/` und die vier Leistungsseiten über „URL-Prüfung" zur Indexierung anmelden.
3. Im Google-Unternehmensprofil die Website-Adresse prüfen und den Buchungslink `https://mayorovmedia.com/buchen/` eintragen.
4. Nach zwei bis vier Wochen: Suchanfragen auswerten und Titel nachschärfen.

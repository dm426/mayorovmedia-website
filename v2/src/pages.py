"""Leistungsseiten, Fallbeispiele und Ratgeber (aus Use-Case-Content v6, 07.12.2026).

Jede Seite: path (Adresse), kind (leistung / projekt / ratgeber), h1, title + desc (für Google),
html (Inhalt), faq (Fragen und Antworten), videos (Vimeo-IDs), links (Weiterlesen), cta (event / firma).
{{ROOT}} = Weg zur Startseite, {{VID:ID}} = Videokachel (Film lädt erst nach Klick von Vimeo).
Was aus dem Entwurf noch nicht bestätigt ist, steht in OFFENE_PRUEFSTELLEN.md.
"""

FILME = {
 "885716472": {
  "title": "Eventfilm: CVENT im Spark, Frankfurt",
  "dur": "PT2M1S",
  "len": "2:01",
  "date": "2023-11-17"
 },
 "1053796329": {
  "title": "Firmenevent: Sommerfest Gauditours, Frankfurt",
  "dur": "PT2M8S",
  "len": "2:08",
  "date": "2025-02-05"
 },
 "1010291924": {
  "title": "Eventfilm: Hoteleröffnung CommerzReal",
  "dur": "PT2M8S",
  "len": "2:08",
  "date": "2024-09-17"
 },
 "987127540": {
  "title": "Eventfilm: Brand USA in der Gaia Lounge, Frankfurt",
  "dur": "PT1M4S",
  "len": "1:04",
  "date": "2024-07-19"
 },
 "850891077": {
  "title": "Eventfilm-Showreel – Mayorov Media Frankfurt",
  "dur": "PT0M37S",
  "len": "0:37",
  "date": "2023-08-02"
 },
 "1095708301": {
  "title": "Konferenzfilm: SER Summit 2025, Frankfurt",
  "dur": "PT2M30S",
  "len": "2:30",
  "date": "2025-06-23"
 },
 "866799621": {
  "title": "Same-Day-Eventfilm: Investment Management Exhibition 2023, Frankfurt",
  "dur": "PT2M35S",
  "len": "2:35",
  "date": "2023-09-21"
 },
 "915282007": {
  "title": "Kongressfilm: ESCRS Congress, Frankfurt",
  "dur": "PT2M44S",
  "len": "2:44",
  "date": "2024-02-21"
 },
 "893516099": {
  "title": "Konferenzfilm: GITC – Gulf Investment and Technology Conference 2023",
  "dur": "PT3M23S",
  "len": "3:23",
  "date": "2023-12-11"
 },
 "774902431": {
  "title": "Konferenzfilm: Commerzbank Innovation Summit",
  "dur": "PT2M51S",
  "len": "2:51",
  "date": "2022-11-24"
 },
 "1163336941": {
  "title": "Konferenzfilm mit Interviews: Eigenkapitalforum",
  "dur": "PT3M1S",
  "len": "3:01",
  "date": "2026-02-09"
 },
 "846428069": {
  "title": "Hinter den Kulissen: Eventfotografie",
  "dur": "PT0M21S",
  "len": "0:21",
  "date": "2023-07-18"
 },
 "954359975": {
  "title": "Recruitingfilm: Geiger – Ausbildung und Karriere (16:9)",
  "dur": "PT0M54S",
  "len": "0:54",
  "date": "2024-06-06"
 },
 "1064687077": {
  "title": "Recruitingfilm: Pflegefachkraft – Rheumazentrum RLP",
  "dur": "PT3M22S",
  "len": "3:22",
  "date": "2025-03-11"
 },
 "937465825": {
  "title": "Imagefilm: Capcora",
  "dur": "PT1M1S",
  "len": "1:01",
  "date": "2024-04-21"
 },
 "769673585": {
  "title": "Imagefilm: GEW – Gewerkschaft Erziehung und Wissenschaft",
  "dur": "PT2M50S",
  "len": "2:50",
  "date": "2022-11-10"
 },
 "769671330": {
  "title": "Recruitingfilm: Thinkport GmbH",
  "dur": "PT3M8S",
  "len": "3:08",
  "date": "2022-11-10"
 },
 "954360110": {
  "title": "Recruitingfilm Hochformat: Geiger – Lagerlogistik (9:16)",
  "dur": "PT0M35S",
  "len": "0:35",
  "date": "2024-06-06"
 },
 "1019813680": {
  "title": "Firmenevent: Geiger Wiesn",
  "dur": "PT1M31S",
  "len": "1:31",
  "date": "2024-10-15"
 },
 "490733983": {
  "title": "Wissenschaftsfilm: Magic Targets for Paul Ehrlich’s Magic Bullets – fbb biomed (Frankfurter Teil)",
  "dur": "PT6M9S",
  "len": "6:09",
  "date": "2020-12-14"
 },
 "777942527": {
  "title": "Ausstellungsteaser: „STREIT“ – Museum für Kommunikation Frankfurt",
  "dur": "PT1M33S",
  "len": "1:33",
  "date": "2022-12-04"
 },
 "480902768": {
  "title": "Ausstellungstrailer: Museum für Kommunikation Frankfurt",
  "dur": "PT2M15S",
  "len": "2:15",
  "date": "2020-11-18"
 },
 "751280973": {
  "title": "Eventfilm: Investment Management Exhibition 2022, Frankfurt",
  "dur": "PT1M36S",
  "len": "1:36",
  "date": "2022-09-19"
 },
 "891442064": {
  "title": "TV-Dokumentation: Mittendrin – Flughafen Frankfurt, Flugzeug-Lackierer (Hessischer Rundfunk)",
  "len": "15:54",
  "dur": "PT15M54S",
  "date": "2023-12-05"
 }
}

PAGES = [
 {
  'path': '/eventfilm-frankfurt/',
  'kind': 'leistung',
  'kicker': 'Leistung',
  'h1': 'Eventfilm Frankfurt',
  'title': 'Eventfilm Frankfurt – erster Schnitt in 48 h | Mayorov Media',
  'desc': 'Eventfilm für Konferenzen, Firmenevents und Feiern in Frankfurt und Rhein-Main. Feste Pakete ab {{PRICE:2h}} netto, erster Videoschnitt innerhalb von 48 Stunden nach dem Event.',
  'teaser': 'Sie planen ein Event in Frankfurt oder im Rhein-Main-Gebiet und möchten danach einen Film, der zeigt, wie es war? Wir begleiten Konferenzen, Firmenfeiern, Jubiläen und Abendveranstaltungen mit der Kamera und liefern den ersten Videoschnitt innerhalb von 48 Stunden nach dem Event – zum Festpreis.',
  'image': '',
  'cta': 'event',
  'videos': ['885716472', '1053796329', '1010291924', '987127540', '850891077'],
  'links': [['/projekte/eventfilm-same-day-edit-frankfurt/', 'Fallbeispiel: Eventfilm am selben Tag'], ['/projekte/ausstellungseroeffnung-museum-frankfurt/', 'Fallbeispiel: Ausstellungseröffnung im Museum'], ['/einblicke/eventtag-hinter-den-kulissen/', 'Fallbeispiel: So läuft ein Eventtag'], ['/ratgeber/eventvideo-verwendungen/', 'Ratgeber: Sechs Verwendungen für Ihr Eventmaterial'], ['/ratgeber/eventfilm-kosten/', 'Ratgeber: Was kostet ein Eventfilm?']],
  'faq': [],
  "html": """<p class="intro">Sie planen ein Event in Frankfurt oder im Rhein-Main-Gebiet und möchten danach einen Film, der zeigt, wie es war? Wir begleiten Konferenzen, Firmenfeiern, Jubiläen und Abendveranstaltungen mit der Kamera und liefern den ersten Videoschnitt innerhalb von 48 Stunden nach dem Event – zum Festpreis.</p>
<h2>Was Sie davon haben</h2>
<ul><li><strong>Schnell:</strong> Erster Videoschnitt innerhalb von 48 Stunden nach dem Event, solange das Event noch im Gespräch ist. Ein Schnitt am selben Tag ist auf Anfrage möglich – bitte sprechen Sie uns früh darauf an.</li><li><strong>Planbar:</strong> Drei Pakete mit festem Preis nach Drehzeit statt Stundenzetteln.</li><li><strong>Aus Frankfurt:</strong> Wir haben kurze Wege und kennen viele Eventlocations der Region aus früheren Produktionen.</li></ul>
<h2>Was wir drehen</h2>
<ul><li>Reden, Keynotes und Programmpunkte</li><li>Stimmung, Gäste und Networking</li><li>Kurze Interviews mit Gästen, Rednern oder der Geschäftsführung (auf Anfrage)</li><li>Details: Location, Branding, Catering, Sponsoren</li></ul>
<h2>So läuft es ab</h2>
<ul><li><strong>1. Unverbindliche Anfrage:</strong> Wir prüfen die Verfügbarkeit und schicken Ihnen ein Angebot. Der Auftrag kommt erst zustande, wenn Sie das Angebot bestätigen.</li><li><strong>2. Kurzes Vorgespräch:</strong> Ziel, Ablauf, wichtige Personen.</li><li><strong>3. Eventtag:</strong> Wir sind vor den Gästen da und drehen unauffällig.</li><li><strong>4. Erster Videoschnitt innerhalb von 48 Stunden nach dem Event:</strong> als Link zum Ansehen.</li><li><strong>5. Feinschliff:</strong> Korrekturrunden je nach Paket, dann die vereinbarten Formate (Hochformat für Social Media auf Anfrage).</li></ul>
<h2>Pakete</h2>
<p>Pakete ab {{PRICE:2h}} (2 Stunden Drehzeit) bis {{PRICE:8h}} (8 Stunden Drehzeit), alle Preise zzgl. MwSt. Dauert Ihr Event länger, sind zusätzliche Stunden auf Anfrage möglich. Alle Details und Beispielrechnungen stehen im <a href="{{ROOT}}ratgeber/eventfilm-kosten/">Ratgeber „Was kostet ein Eventfilm?“</a> und auf der Seite <a href="{{ROOT}}preise/">Preise</a>.</p>
<h3>Referenzfilme</h3>
<div class="vgrid">{{VID:885716472}}{{VID:1053796329}}{{VID:1010291924}}{{VID:987127540}}{{VID:850891077}}</div>
<p>Auf Anfrage geht es auch schneller: Bei der Investment Management Exhibition 2023 in Frankfurt entstand der Film noch am selben Tag – siehe <a href="{{ROOT}}projekte/eventfilm-same-day-edit-frankfurt/">Fallbeispiel „Eventfilm am selben Tag“</a>.</p>
<p><strong>Google: 5,0 von 5 Sternen aus 15 Bewertungen</strong> (Stand 18.12.2026) · Facebook: 5,0 aus 7 Bewertungen</p>
<blockquote class="quote"><p>„Mayorov Media ist, nach unserer Erfahrung, sehr professionell und liefert Top-Qualität. Kann herzlich empfehlen.“</p><footer>Vladimir D., Google-Bewertung</footer></blockquote>
<blockquote class="quote"><p>„Ich habe mit Mayorov Media mehrfach zusammengearbeitet und bin sehr zufrieden. Spannende Projekte, kreative Umsetzung, zuverlässige Kommunikation – immer wieder gern!“</p><footer>Nikita V., Google-Bewertung</footer></blockquote>
""",
 },
 {
  'path': '/konferenz-video-frankfurt/',
  'kind': 'leistung',
  'kicker': 'Leistung',
  'h1': 'Konferenz filmen & aufzeichnen',
  'title': 'Konferenz filmen & aufzeichnen Frankfurt | Mayorov Media',
  'desc': 'Konferenzen in Frankfurt filmen: Highlight-Film zum Paketpreis, komplette Vortragsaufzeichnung mit mehreren Kameras, Folien im Bild und Ton vom Saalpult auf Angebot.',
  'teaser': 'Vorträge, Panels und Keynotes sind das Kapital einer Konferenz – wenn sie gut aufgezeichnet sind. Je nach Ziel arbeiten wir mit einer Kamera für den Highlight-Film oder mit bis zu drei Kameras, Bildregie und Folien direkt vom Präsentationsrechner für die komplette Aufzeichnung; den Ton nehmen wir vom Saalpult. So entstehen Vortragsvideos, die Sie ohne lange Nachbearbeitung veröffentlichen können.',
  'image': '',
  'cta': 'event',
  'videos': ['1095708301', '866799621', '915282007', '893516099', '774902431', '1163336941'],
  'links': [['/projekte/konferenz-aufzeichnung-medizin-gipfel/', 'Fallbeispiel: Medizin-Gipfel mit drei Kameras'], ['/ratgeber/konferenz-filmen-checkliste/', 'Ratgeber: Konferenz filmen: Checkliste'], ['/ratgeber/eventfilm-kosten/', 'Ratgeber: Was kostet ein Eventfilm?']],
  'faq': [['Brauchen wir mehrere Kameras?', 'Für einen Highlight-Film reicht oft eine. Für komplette Vorträge sind zwei bis drei Kameras und Folien direkt im Bild deutlich besser.'], ['Was brauchen Sie von unserer Saaltechnik?', 'Einen festen Platz für die Kamera, die den ganzen Saal zeigt, einen Folien-Ausgang (HDMI oder SDI) und ein Tonsignal vom Saalpult.'], ['Was, wenn ein Redner nicht gefilmt werden möchte?', 'Dann schalten wir bei diesem Programmpunkt ab oder zeigen nur die Folien.']],
  "html": """<p class="intro">Vorträge, Panels und Keynotes sind das Kapital einer Konferenz – wenn sie gut aufgezeichnet sind. Je nach Ziel arbeiten wir mit einer Kamera für den Highlight-Film oder mit bis zu drei Kameras, Bildregie und Folien direkt vom Präsentationsrechner für die komplette Aufzeichnung; den Ton nehmen wir vom Saalpult. So entstehen Vortragsvideos, die Sie ohne lange Nachbearbeitung veröffentlichen können.</p>
<h2>Was Sie davon haben</h2>
<ul><li><strong>Lesbare Folien:</strong> direkt aus dem Präsentationsrechner statt abgefilmt.</li><li><strong>Sauberer Ton:</strong> vom Saalpult, nicht aus dem Raum.</li><li><strong>Mehrfach nutzbar:</strong> Aus einem Drehtag können komplette Vorträge, ein Highlight-Film und Speaker-Clips (Kurzclips der Redner) entstehen – was Sie brauchen, legen wir im Angebot fest.</li></ul>
<h2>Was wir aufzeichnen</h2>
<ul><li>Keynotes und Vorträge mit Folien</li><li>Panels und Diskussionen mit mehreren Personen</li><li>Publikumsfragen</li><li>Kurze Interviews mit Rednern am Rand der Konferenz (auf Anfrage)</li><li>Highlight-Film und Speaker-Clips für LinkedIn</li></ul>
<h2>So läuft es ab</h2>
<ul><li><strong>1. Vorgespräch:</strong> Programm, Ziel, Saaltechnik (Checkliste im <a href="{{ROOT}}ratgeber/konferenz-filmen-checkliste/">Ratgeber „Konferenz filmen: Checkliste“</a>).</li><li><strong>2. Abstimmung mit der Saaltechnik:</strong> Kamerapositionen, Folien-Ausgang, Tonsignal.</li><li><strong>3. Konferenztag:</strong> Aufbau vor Programmbeginn, Dreh – bei kompletten Aufzeichnungen mit Bildregie.</li><li><strong>4. Lieferung:</strong> erster Videoschnitt des Highlight-Films innerhalb von 48 Stunden nach dem Event; die Lieferzeit kompletter Vortragsaufzeichnungen legen wir im Angebot fest.</li></ul>
<h2>Pakete</h2>
<p><strong>Highlight-Film Ihrer Konferenz:</strong> mit unseren Event-Paketen – 2, 4 oder 8 Stunden Drehzeit ab {{PRICE:2h}} zzgl. MwSt., für einen ganzen Konferenztag z. B. das Ganztagspaket für {{PRICE:8h}}. <strong>Komplette Aufzeichnung aller Vorträge, einzelne Vorträge, mehrere Kameras mit Bildregie, parallele Bühnen oder Livestream:</strong> individuelles Angebot. Details im <a href="{{ROOT}}ratgeber/eventfilm-kosten/">Ratgeber „Was kostet ein Eventfilm?“</a>.</p>
<h3>Referenzfilme</h3>
<div class="vgrid">{{VID:1095708301}}{{VID:866799621}}{{VID:915282007}}{{VID:893516099}}{{VID:774902431}}{{VID:1163336941}}</div>
<p>Für Fachkongresse mit kurzen Interviews: „Eigenkapitalforum mit Interviews“ zeigt, wie Vorträge und kurze Interviews in einem Film zusammenkommen.</p>
<p><strong>Google: 5,0 von 5 Sternen aus 15 Bewertungen</strong> (Stand 18.12.2026) · Facebook: 5,0 aus 7 Bewertungen</p>
<blockquote class="quote"><p>„Sehr professionell mit tollen Ergebnissen! Individuelle Herangehensweise und ideenreiche Lösungsansätze!“</p><footer>Yuliya M., Google-Bewertung</footer></blockquote>
<blockquote class="quote"><p>„Mayorov Media ist, nach unserer Erfahrung, sehr professionell und liefert Top-Qualität. Kann herzlich empfehlen.“</p><footer>Vladimir D., Google-Bewertung</footer></blockquote>
<h2>Häufige Fragen</h2>
<h3>Brauchen wir mehrere Kameras?</h3>
<p>Für einen Highlight-Film reicht oft eine. Für komplette Vorträge sind zwei bis drei Kameras und Folien direkt im Bild deutlich besser.</p>
<h3>Was brauchen Sie von unserer Saaltechnik?</h3>
<p>Einen festen Platz für die Kamera, die den ganzen Saal zeigt, einen Folien-Ausgang (HDMI oder SDI) und ein Tonsignal vom Saalpult.</p>
<h3>Was, wenn ein Redner nicht gefilmt werden möchte?</h3>
<p>Dann schalten wir bei diesem Programmpunkt ab oder zeigen nur die Folien.</p>
""",
 },
 {
  'path': '/eventfotograf-frankfurt/',
  'kind': 'leistung',
  'kicker': 'Leistung',
  'h1': 'Eventfotograf Frankfurt',
  'title': 'Eventfotograf Frankfurt für Firmenevents | Mayorov Media',
  'desc': 'Eventfotografie für Konferenzen und Firmenevents in Frankfurt: Bühne, Publikum, Networking, Details – sortiert und bearbeitet geliefert.',
  'teaser': 'Gute Eventfotos zeigen nicht nur, wer auf der Bühne stand, sondern auch, wie das Publikum reagiert hat. Wir fotografieren Bühne, Gäste, Networking und Details und liefern die bearbeiteten Bilder als Galerie zum Download – passend für Presse, Website und Sponsoren.',
  'image': '',
  'cta': 'event',
  'videos': ['846428069'],
  'links': [['/projekte/konferenz-aufzeichnung-medizin-gipfel/', 'Fallbeispiel: Medizin-Gipfel mit drei Kameras'], ['/projekte/ausstellungseroeffnung-museum-frankfurt/', 'Fallbeispiel: Ausstellungseröffnung im Museum'], ['/ratgeber/eventvideo-verwendungen/', 'Ratgeber: Sechs Verwendungen für Ihr Eventmaterial']],
  'faq': [['Wie dürfen wir die Fotos nutzen?', 'Die Nutzungsrechte sind inklusive: für Social Media, Website, interne Kommunikation und die Bewerbung der nächsten Veranstaltung. Paid Media, TV/Kino oder Weitergabe an Dritte klären wir im Angebot.'], ['Was ist mit Gästen, die nicht fotografiert werden wollen?', 'Wir achten auf Kennzeichnungen und lassen diese Personen aus.']],
  "html": """<p class="intro">Gute Eventfotos zeigen nicht nur, wer auf der Bühne stand, sondern auch, wie das Publikum reagiert hat. Wir fotografieren Bühne, Gäste, Networking und Details und liefern die bearbeiteten Bilder als Galerie zum Download – passend für Presse, Website und Sponsoren.</p>
<h2>Was Sie davon haben</h2>
<ul><li><strong>Sortiert:</strong> Bilder nach Programmpunkten, damit Presse und Social Media sofort das Passende finden.</li><li><strong>Diskret:</strong> Wir fotografieren aus den Reihen heraus, ohne Redner und Gäste zu stören.</li><li><strong>Kombinierbar:</strong> Foto und Video aus einer Hand, ein Ansprechpartner.</li></ul>
<h2>Was wir fotografieren</h2>
<ul><li>Redner, Panels und Preisverleihungen</li><li>Publikum und Reaktionen</li><li>Networking und Pausen</li><li>Sponsoren, Stände und Branding</li><li>Location und Details</li></ul>
<h2>So läuft es ab</h2>
<ul><li><strong>1. Vorgespräch:</strong> Programm und Liste der wichtigsten Motive (wer muss unbedingt aufs Bild?).</li><li><strong>2. Eventtag:</strong> Fotos während der gebuchten Zeit.</li><li><strong>3. Bearbeitung:</strong> Auswahl, Farbe, Zuschnitt.</li><li><strong>4. Lieferung:</strong> die bearbeiteten Fotos in Web- und Druckqualität als Download-Galerie, spätestens am Tag nach dem Event.</li></ul>
<h2>Preise</h2>
<p>Eventfotos bieten wir als Ergänzung zu unseren Videopaketen an: 40 bearbeitete Fotos für {{PRICE:photos}} zzgl. MwSt., Lieferung spätestens am Tag nach dem Event. Sie brauchen nur Fotos ohne Film oder mehr als 40 Bilder? Dafür erstellen wir Ihnen ein individuelles Angebot.</p>
<h3>Hinter den Kulissen</h3>
<div class="vgrid">{{VID:846428069}}</div>
<p><strong>Google: 5,0 von 5 Sternen aus 15 Bewertungen</strong> (Stand 18.12.2026) · Facebook: 5,0 aus 7 Bewertungen</p>
<blockquote class="quote"><p>„Really great photographs, quick delivery and communication!“</p><footer>Karina S. (KI Park e.V.), Google-Bewertung (Original auf Englisch)</footer></blockquote>
<blockquote class="quote"><p>„Sehr professionell mit tollen Ergebnissen! Individuelle Herangehensweise und ideenreiche Lösungsansätze!“</p><footer>Yuliya M., Google-Bewertung</footer></blockquote>
<h2>Häufige Fragen</h2>
<h3>Wie dürfen wir die Fotos nutzen?</h3>
<p>Die Nutzungsrechte sind inklusive: für Social Media, Website, interne Kommunikation und die Bewerbung der nächsten Veranstaltung. Paid Media, TV/Kino oder Weitergabe an Dritte klären wir im Angebot.</p>
<h3>Was ist mit Gästen, die nicht fotografiert werden wollen?</h3>
<p>Wir achten auf Kennzeichnungen und lassen diese Personen aus.</p>
""",
 },
 {
  'path': '/imagefilm-frankfurt/',
  'kind': 'leistung',
  'kicker': 'Leistung',
  'h1': 'Imagefilm & Recruitingvideo',
  'title': 'Imagefilm & Recruitingvideo Frankfurt | Mayorov Media',
  'desc': 'Imagefilme mit Ihren echten Mitarbeitenden – im Büro, in der Halle, im Betrieb. Wir planen den Drehtag so, dass Ihr Betrieb weiterläuft.',
  'teaser': 'Ein Imagefilm wirkt, wenn er die Menschen zeigt, die wirklich bei Ihnen arbeiten. Wir planen den Drehtag mit Ihnen gemeinsam, holen Ihr Team vor der Kamera ab und drehen so, dass der Betrieb weiterlaufen kann.',
  'image': '',
  'cta': 'firma',
  'videos': ['954359975', '1064687077', '937465825', '769673585', '769671330'],
  'links': [['/projekte/recruitingfilm-geiger/', 'Fallbeispiel: Recruitingfilm mit echten Mitarbeitenden'], ['/projekte/videodreh-klinik-op/', 'Fallbeispiel: Videodreh in der Klinik'], ['/projekte/interviewfilm-frankfurt-mainufer/', 'Fallbeispiel: Interviewfilm am Mainufer'], ['/ratgeber/interview-video-unternehmen/', 'Ratgeber: Interview-Video fürs Unternehmen']],
  'faq': [['Müssen unsere Mitarbeitenden schauspielern?', 'Nein. Wir zeigen echte Handlungen und führen Gespräche, statt Texte auswendig lernen zu lassen.']],
  "html": """<p class="intro">Ein Imagefilm wirkt, wenn er die Menschen zeigt, die wirklich bei Ihnen arbeiten. Wir planen den Drehtag mit Ihnen gemeinsam, holen Ihr Team vor der Kamera ab und drehen so, dass der Betrieb weiterlaufen kann.</p>
<h2>Was Sie davon haben</h2>
<ul><li><strong>Echt statt gestellt:</strong> Ihre Mitarbeitenden, Ihre Räume, Ihre Abläufe.</li><li><strong>Ohne Stillstand:</strong> Drehplan mit festen Zeitfenstern pro Bereich.</li><li><strong>Mehr als ein Film:</strong> Aus einem Drehtag können neben dem Hauptfilm auch kurze Clips und Fotos für Social Media und Stellenanzeigen entstehen – was Sie brauchen, legen wir im Angebot fest.</li></ul>
<h2>Wofür Unternehmen uns buchen</h2>
<ul><li>Imagefilm für Website und Messe</li><li>Recruitingvideo für Stellenanzeigen und Karriereseite</li><li>Interviews mit Geschäftsführung und Mitarbeitenden</li><li>Jubiläumsfilme</li><li>Kurze Clips für LinkedIn und Instagram</li></ul>
<h2>So läuft es ab</h2>
<ul><li><strong>1. Konzept:</strong> Botschaft, Zielgruppe, Drehorte, Personen.</li><li><strong>2. Drehplan:</strong> Zeitfenster pro Bereich, Ansprechpersonen, Freiwillige vor der Kamera.</li><li><strong>3. Drehtag:</strong> Interviews, Arbeitsszenen, Schnittbilder.</li><li><strong>4. Schnitt und Korrekturen:</strong> erster Schnitt, Abstimmung, finale Formate.</li></ul>
<h2>Preise</h2>
<p>Imagefilme und Recruitingvideos kalkulieren wir individuell. <a href="{{ROOT}}buchen/?leistung=imagefilm">Fragen Sie Ihr Projekt an</a> und schreiben Sie uns kurz, was Sie vorhaben – Sie erhalten ein individuelles Angebot mit Festpreis und Lieferzeit.</p>
<h3>Referenzfilme</h3>
<div class="vgrid">{{VID:954359975}}{{VID:1064687077}}{{VID:937465825}}{{VID:769673585}}{{VID:769671330}}</div>
<p>Recruitingfilme gibt es auch im Hochformat für Instagram und TikTok, z. B. Geiger Lagerlogistik (<a href="https://vimeo.com/954360110" target="_blank" rel="noopener">Film bei Vimeo</a>).</p>
<p><strong>Google: 5,0 von 5 Sternen aus 15 Bewertungen</strong> (Stand 18.12.2026) · Facebook: 5,0 aus 7 Bewertungen</p>
<blockquote class="quote"><p>„Die Zusammenarbeit mit Daniel Mayorov und seinem Team lief hervorragend. Ich habe mehrfach gemeinsam mit Mayorov Media Recruiting-Videos für Unternehmen in ganz Deutschland produziert. Die Produktionen wurden immer gut geplant und professionell durchgeführt.“</p><footer>Niclas B., Google-Bewertung</footer></blockquote>
<blockquote class="quote"><p>„Meine Videos wurden von Daniel Mayorov rundherum gut betreut! Von den Dreharbeiten bis hin zu kleineren Aufträgen was Schnitt und Vertonung anging – Super!“</p><footer>Anja H., Google-Bewertung</footer></blockquote>
<h2>Häufige Fragen</h2>
<h3>Müssen unsere Mitarbeitenden schauspielern?</h3>
<p>Nein. Wir zeigen echte Handlungen und führen Gespräche, statt Texte auswendig lernen zu lassen.</p>
""",
 },
 {
  'path': '/projekte/konferenz-aufzeichnung-medizin-gipfel/',
  'kind': 'projekt',
  'kicker': 'Konferenz & Aufzeichnung',
  'h1': 'Medizin-Gipfel mit drei Kameras und Bildregie aufgezeichnet',
  'title': 'Konferenz mit 3 Kameras & Regie filmen | Mayorov Media',
  'desc': 'Projektbericht: Zweitägiger Medizin-Gipfel mit drei Kameras, Bildmischer und Folien direkt im Bild – mit Kameraplan und Fotos vom Aufbau.',
  'teaser': 'Ein Saal mit Kronleuchtern, zwei LED-Wände, ein Rednerpult, vier Panel-Sessel und ein eng getaktetes Programm: Bei einem Fachkongress muss jede Wortmeldung sauber im Bild sein, denn die Vorträge sollen danach weiter genutzt werden.',
  'image': 'konferenz-buehne-led-waende.jpg',
  'cta': 'event',
  'videos': ['915282007'],
  'links': [['/konferenz-video-frankfurt/', 'Konferenz filmen & aufzeichnen'], ['/ratgeber/konferenz-filmen-checkliste/', 'Ratgeber: Konferenz filmen: Checkliste']],
  'faq': [],
  "html": """<p class="intro">Ein Saal mit Kronleuchtern, zwei LED-Wände, ein Rednerpult, vier Panel-Sessel und ein eng getaktetes Programm: Bei einem Fachkongress muss jede Wortmeldung sauber im Bild sein, denn die Vorträge sollen danach weiter genutzt werden.</p>
<p class="glance"><strong>Auf einen Blick:</strong> 2 Tage · 3 Kameras · Bildregie vor Ort · Folien direkt aus dem Präsentationsrechner</p>
<dl class="facts"><dt>Event</dt><dd>Heart Failure and CKD Management Summit</dd><dt>Leistung</dt><dd>3 Kameras, Bildmischer, Aufzeichnung</dd><dt>Ergebnis</dt><dd>Vortragsaufzeichnungen</dd></dl>
<figure class="fig"><img src="{{ROOT}}assets/img/content/konferenz-buehne-led-waende.jpg" alt="Vor Programmbeginn: Testbilder auf beiden LED-Wänden, Bühne mit Pult und Panel-Sesseln." loading="lazy" width="1600" height="900"><figcaption>Vor Programmbeginn: Testbilder auf beiden LED-Wänden, Bühne mit Pult und Panel-Sesseln.</figcaption></figure>
<h3>Konferenzfilme aus anderen Projekten</h3>
<div class="vgrid">{{VID:915282007}}</div>
<p>Vom Summit gibt es keine veröffentlichte Aufzeichnung; dieser Beitrag ist ein Technik-Einblick in den Mehrkamera-Aufbau.</p>
<h2>Die Aufgabe</h2>
<p>Der Veranstalter wollte die Vorträge und Panels des „Heart Failure and CKD Management Summit“ so aufzeichnen, dass sie später ohne großen Aufwand als fertige Videos funktionieren: Redner im Bild, Folien lesbar, Ton direkt vom Saalpult.</p>
<p>Anders als bei einem Imagefilm gibt es keine zweite Chance. Ein Vortrag läuft einmal – wer in diesem Moment das falsche Bild hat, verliert die Aussage.</p>
<h2>Die Herausforderung</h2>
<p><strong>Licht:</strong> Die LED-Wände neben der Bühne sind deutlich heller als die Gesichter der Redner. Belichtet man auf die Wand, verschwinden die Menschen; belichtet man auf die Menschen, wird die Wand weiß.</p>
<p><strong>Wechselnde Formate:</strong> Einzelvortrag am Pult, dann ein Panel mit mehreren Personen in Sesseln, dann Fragen aus dem Publikum. Jedes Format braucht einen anderen Bildausschnitt.</p>
<p><strong>Folien:</strong> Abgefilmte Präsentationen sind fast immer unscharf und flimmern.</p>
<div class="figs"><figure class="fig"><img src="{{ROOT}}assets/img/content/konferenz-hauptkamera-kontrollmonitor.jpg" alt="Blick über die Hauptkamera mit Kontrollmonitor auf die Bühne." loading="lazy" width="1600" height="900"><figcaption>Blick über die Hauptkamera mit Kontrollmonitor auf die Bühne.</figcaption></figure><figure class="fig"><img src="{{ROOT}}assets/img/content/konferenz-bildmischer-multiview.jpg" alt="Multiview im Bildmischer: alle Kamerabilder auf einen Blick." loading="lazy" width="1600" height="900"><figcaption>Multiview im Bildmischer: alle Kamerabilder auf einen Blick.</figcaption></figure></div>
<h2>Unsere Lösung</h2>
<p>Wir haben mit <strong>drei Kameras</strong> gearbeitet: eine für die Gesamtansicht von hinten, eine mit Teleobjektiv auf das Rednerpult und eine dritte seitlich für Panel und Publikum. Alle liefen in eine kleine Regie neben der Bühne, wo ein <strong>Bildmischer</strong> live zwischen den Einstellungen schneidet. Im Multiview sieht der Regisseur alle Kameras gleichzeitig.</p>
<p>Die Folien haben wir nicht abgefilmt, sondern als Signal vom Präsentationsrechner in den Bildmischer geholt. So stehen Redner und Folie nebeneinander, oder das Bild schaltet bei einer Grafik ganz auf die Folie. Den Ton haben wir vom Saalpult übernommen.</p>
<p>Vor Programmbeginn liefen auf beiden LED-Wänden Testbilder – damit lassen sich Helligkeit und Farbe der Wände mit den Kameras abgleichen.</p>
<figure class="fig"><img src="{{ROOT}}assets/img/content/kameraplan-konferenz-drei-kameras.png" alt="So waren Kameras und Regie im Saal verteilt (Schema)." loading="lazy" width="1600" height="1019"><figcaption>So waren Kameras und Regie im Saal verteilt (Schema).</figcaption></figure>
<h2>Das Ergebnis</h2>
<p>Weil der Schnitt schon live im Bildmischer passiert, liegen die Vorträge kurz nach dem Event als fertige Aufzeichnungen vor. In der Nachbearbeitung kommen nur noch Titel, Logos und der Export dazu.</p>
<h2>Tipp für Veranstalter</h2>
<p>Planen Sie die Kameraposition gemeinsam mit der Saaltechnik und nicht erst am Eventtag. Die Kamera für die Gesamtansicht braucht einen festen Platz mit freier Sicht. Und fragen Sie nach einem Folien-Ausgang (HDMI oder SDI) am Regiepult – das ist die günstigste Einzelmaßnahme für deutlich bessere Vortragsvideos.</p>
<figure class="fig"><img src="{{ROOT}}assets/img/content/konferenz-regie-neben-buehne.jpg" alt="Die Regie neben der Bühne: Hier wird live geschnitten." loading="lazy" width="1600" height="900"><figcaption>Die Regie neben der Bühne: Hier wird live geschnitten.</figcaption></figure>
""",
 },
 {
  'path': '/projekte/videodreh-klinik-op/',
  'kind': 'projekt',
  'kicker': 'Medizin & Interview',
  'h1': 'Videodreh in der Klinik: Interviews und OP-Aufnahmen im laufenden Betrieb',
  'title': 'Videodreh in Klinik & OP: Praxisbericht | Mayorov Media',
  'desc': 'Interviews mit Ärztinnen und Ärzten, Aufnahmen im OP mit Robotik: So drehen wir in sensiblen Klinikbereichen – ruhig, sauber, mit gutem Licht.',
  'teaser': 'Im OP-Saal gelten andere Regeln als an jedem anderen Drehort: Kittel, Haube, Überschuhe, feste Zonen. Trotzdem braucht der Film Bilder, die zeigen, was hier Besonderes passiert.',
  'image': 'klinik-interview-set-flur.jpg',
  'cta': 'firma',
  'videos': [],
  'links': [['/imagefilm-frankfurt/', 'Imagefilm & Recruitingvideo'], ['/ratgeber/interview-video-unternehmen/', 'Ratgeber: Interview-Video fürs Unternehmen']],
  'faq': [],
  "html": """<p class="intro">Im OP-Saal gelten andere Regeln als an jedem anderen Drehort: Kittel, Haube, Überschuhe, feste Zonen. Trotzdem braucht der Film Bilder, die zeigen, was hier Besonderes passiert.</p>
<p class="glance"><strong>Auf einen Blick:</strong> Interviews in zwei Sets · Aufnahmen im OP mit Robotik · volle Schutzkleidung</p>
<dl class="facts"><dt>Ort</dt><dd>Universitätsklinik</dd><dt>Auftrag</dt><dd>Interviews und Bildmaterial für einen Fachfilm</dd><dt>Besonderheit</dt><dd>Dreh im laufenden OP-Betrieb</dd></dl>
<figure class="fig"><img src="{{ROOT}}assets/img/content/klinik-interview-set-flur.jpg" alt="Interview-Set auf dem Flur: weiches Licht, Tiefe im Hintergrund." loading="lazy" width="1600" height="800"><figcaption>Interview-Set auf dem Flur: weiches Licht, Tiefe im Hintergrund.</figcaption></figure>
<h2>Die Aufgabe</h2>
<p>Für einen Film über einen klinischen Fachbereich sollten wir Interviews mit Ärztinnen und Ärzten führen und den Alltag zeigen: den OP mit roboterassistierter Technik, die Monitore, die Teamarbeit.</p>
<h2>Die Herausforderung</h2>
<p><strong>Hygiene und Abläufe haben Vorrang.</strong> Das Team darf nicht im Weg stehen und keine sterilen Flächen berühren. Ein großes Lichtset kommt im OP nicht infrage.</p>
<p><strong>Schwieriges Licht:</strong> Im OP mischen sich blaues Raumlicht, sehr helle Monitore und punktuelle OP-Leuchten. Für Hauttöne ist das die schwierigste denkbare Kombination.</p>
<p><strong>Wenig Zeit:</strong> Ärztinnen und Ärzte haben im Klinikalltag kaum Zeit.</p>
<div class="figs"><figure class="fig"><img src="{{ROOT}}assets/img/content/klinik-op-robotik.jpg" alt="Roboterassistierte Operation: Das blaue Raumlicht wird bewusst als Stilmittel genutzt." loading="lazy" width="1600" height="800"><figcaption>Roboterassistierte Operation: Das blaue Raumlicht wird bewusst als Stilmittel genutzt.</figcaption></figure><figure class="fig"><img src="{{ROOT}}assets/img/content/klinik-interview-behandlungsraum.jpg" alt="Zweites Interview im Behandlungsraum, mit medizinischer Technik im Hintergrund." loading="lazy" width="1600" height="1200"><figcaption>Zweites Interview im Behandlungsraum, mit medizinischer Technik im Hintergrund.</figcaption></figure></div>
<h2>Unsere Lösung</h2>
<p>Die Interviews haben wir <strong>außerhalb des OPs</strong> aufgebaut: in einem Behandlungsraum mit medizinischer Technik im Hintergrund und auf einem hellen Flur mit viel Tiefe. Das Licht stand, bevor die Gesprächspartner kamen. Unseren Standard-Aufbau zeigt die Skizze im <a href="{{ROOT}}ratgeber/interview-video-unternehmen/">Ratgeber „Interview-Video fürs Unternehmen“</a>.</p>
<p>Im OP selbst haben wir mit leichter Ausrüstung gearbeitet und das vorhandene Licht genutzt. Statt das blaue Raumlicht zu bekämpfen, wird es zum Stilmittel: Es hebt die Monitore und die Robotik hervor und macht sofort klar, wo wir sind.</p>
<p>Unser Team trug die volle Schutzkleidung.</p>
<h2>Das Ergebnis</h2>
<p>Ruhige, gut ausgeleuchtete Interviews und Bilder aus dem OP, die den technischen Anspruch des Fachbereichs zeigen – ohne den Klinikbetrieb zu stören.</p>
<h2>Tipp für Kliniken und Verbände</h2>
<p>Klären Sie früh, wer die Drehgenehmigung erteilt (Klinikleitung, Pressestelle, Hygiene). Patientinnen und Patienten dürfen nur mit schriftlicher Einwilligung erkennbar sein – im Zweifel zeigen wir Hände, Monitore und Technik statt Gesichter. Und planen Sie Interviews als festen Termin mit Puffer, nicht „zwischendurch“.</p>
<figure class="fig"><img src="{{ROOT}}assets/img/content/klinik-kamerateam-schutzkleidung.jpg" alt="Im OP-Bereich gilt volle Schutzkleidung, auch für das Kamerateam." loading="lazy" width="800" height="1600"><figcaption>Im OP-Bereich gilt volle Schutzkleidung, auch für das Kamerateam.</figcaption></figure>
""",
 },
 {
  'path': '/projekte/recruitingfilm-geiger/',
  'kind': 'projekt',
  'kicker': 'Recruiting & Arbeitgebermarke',
  'h1': 'Recruitingfilm mit echten Mitarbeitenden: Lager, Werkstatt und Büro an einem Drehtag',
  'title': 'Recruitingvideo mit eigenen Mitarbeitern | Mayorov Media',
  'desc': 'Projektbericht: Recruitingfilm für Geiger mit echten Mitarbeitenden – im Lager, in der Werkstatt und im Büro, quer und hochkant.',
  'teaser': 'Ein guter Imagefilm zeigt nicht Stockfotos in Firmenfarben, sondern die Menschen, die dort wirklich arbeiten. Dafür muss sich das Team vor der Kamera wohlfühlen – und das Set trotzdem professionell aussehen.',
  'image': 'interview-dreh-lager-team.jpg',
  'cta': 'firma',
  'videos': ['954359975', '954360110', '1019813680'],
  'links': [['/imagefilm-frankfurt/', 'Imagefilm & Recruitingvideo'], ['/ratgeber/interview-video-unternehmen/', 'Ratgeber: Interview-Video fürs Unternehmen']],
  'faq': [],
  "html": """<p class="intro">Ein guter Imagefilm zeigt nicht Stockfotos in Firmenfarben, sondern die Menschen, die dort wirklich arbeiten. Dafür muss sich das Team vor der Kamera wohlfühlen – und das Set trotzdem professionell aussehen.</p>
<p class="glance"><strong>Auf einen Blick:</strong> Mehrere Drehorte im Unternehmen · echte Mitarbeitende statt Schauspieler · großes Licht und Gimbal</p>
<dl class="facts"><dt>Kunde</dt><dd>Alois Geiger Söhne, Aschaffenburg<span class="facts-sub">Großhandel für Holz, Holzböden und Bodenbeläge, seit über 165 Jahren, sechs Standorte</span></dd><dt>Umfang</dt><dd>Drehorte: Büro, Lager, Werkstatt, Pausenraum, Fuhrpark</dd><dt>Team</dt><dd>Regie, Kamera, Licht, Ton, Gimbal, Schnitt, Farbkorrektur</dd></dl>
<figure class="fig"><img src="{{ROOT}}assets/img/content/imagefilm-dreh-buero.jpg" alt="Szene im Büro: große, weiche Lichtquellen machen den Raum hell und freundlich." loading="lazy" width="1600" height="1069"><figcaption>Szene im Büro: große, weiche Lichtquellen machen den Raum hell und freundlich.</figcaption></figure>
<h3>Der Film zum Projekt</h3>
<div class="vgrid">{{VID:954359975}}{{VID:954360110}}</div>
<h3>Weiterer Film für Geiger</h3>
<div class="vgrid">{{VID:1019813680}}</div>
<p>Aus demselben Projekt stammen die Querformat-Fassung und die Hochformat-Fassung für Lagerlogistik.</p>
<h2>Die Aufgabe</h2>
<p>Die Alois Geiger Söhne GmbH &amp; Co. KG mit Stammsitz in Aschaffenburg ist Großhandelspartner für Holz, Holzböden, textile und elastische Bodenbeläge und deren Zubehör – seit über 165 Jahren, mit rund 10.000 Produkten und sechs Standorten. Geiger wollte einen Recruitingfilm, der zeigt, wie das Unternehmen arbeitet: vom Lager und der Werkstatt über das Büro bis zur Pause mit Kolleginnen und Kollegen. Ziel: Bewerberinnen und Bewerber für Ausbildung, duales Studium und Lagerlogistik gewinnen.</p>
<h2>Die Herausforderung</h2>
<p><strong>Laien vor der Kamera:</strong> Wer zum ersten Mal vor einer Kamera mit Licht und Team steht, wird schnell steif.</p>
<p><strong>Viele Orte:</strong> Hochregallager, Werkstatt, Büro, Pausenraum, Fuhrpark. Jeder Ort hat anderes Licht und Abläufe, die weiterlaufen müssen.</p>
<p><strong>Große Hallen:</strong> Mit Neonlicht und Hochregalen wirken Bilder schnell flach und grau.</p>
<div class="figs"><figure class="fig"><img src="{{ROOT}}assets/img/content/recruitingfilm-lager-regalgang.jpg" alt="Im Lager: Die Tiefe der Regalgänge gibt dem Bild Raum." loading="lazy" width="1600" height="1069"><figcaption>Im Lager: Die Tiefe der Regalgänge gibt dem Bild Raum.</figcaption></figure><figure class="fig"><img src="{{ROOT}}assets/img/content/recruitingfilm-gimbal-fuhrpark.jpg" alt="Mit dem Gimbal am Fuhrpark: Bewegung ohne Wackeln." loading="lazy" width="1600" height="1069"><figcaption>Mit dem Gimbal am Fuhrpark: Bewegung ohne Wackeln.</figcaption></figure></div>
<h2>Unsere Lösung</h2>
<p>Wir haben jede Szene <strong>gemeinsam mit den Mitarbeitenden</strong> aufgebaut: kurz erklären, was passiert, einmal ohne Kamera durchgehen, dann drehen. Kleine, echte Handlungen – ein Gespräch am Tisch, eine Runde Kicker, die Fahrt mit der Kehrmaschine – wirken natürlicher als gestellte Posen.</p>
<p>Im Büro haben wir mit großen, weichen Lichtquellen gearbeitet, damit der Raum hell und freundlich wirkt. Für Bewegung im Bild kam ein Gimbal zum Einsatz, in der Halle haben wir die Tiefe der Regalgänge genutzt.</p>
<h2>Das Ergebnis</h2>
<p>Ein Film mit echten Gesichtern und echten Orten, der das Unternehmen so zeigt, wie Bewerberinnen und Kunden es kennenlernen würden.</p>
<p>Aus einem Drehtag entstanden ein Recruitingfilm im Querformat (54 Sekunden) für Website und Karriereseite und kurze Hochformat-Clips für einzelne Berufe, z. B. Lagerlogistik (35 Sekunden) – fertig für Instagram, TikTok und Stellenanzeigen.</p>
<h2>Tipp für Unternehmen</h2>
<p>Fragen Sie vorher im Team, wer gern mitmacht – Freiwillige wirken vor der Kamera immer besser als Kolleginnen und Kollegen, die dazu verpflichtet wurden. Und benennen Sie pro Bereich eine Ansprechperson, die weiß, wann welche Maschine läuft.</p>
<figure class="fig"><img src="{{ROOT}}assets/img/content/recruitingfilm-handkamera-halle.jpg" alt="Handkamera mit Monitor in der Produktionshalle." loading="lazy" width="1600" height="1069"><figcaption>Handkamera mit Monitor in der Produktionshalle.</figcaption></figure>
""",
 },
 {
  'path': '/projekte/interviewfilm-frankfurt-mainufer/',
  'kind': 'projekt',
  'kicker': 'Interview & Porträt',
  'h1': 'Interviewfilm in Frankfurt: Mainufer draußen, historischer Raum drinnen',
  'title': 'Interviewfilm in Frankfurt: Praxisbericht | Mayorov Media',
  'desc': 'Frankfurter Teil eines Wissenschaftsfilms über Paul Ehrlich: Gespräch am Mainufer und Sitzinterview im historischen Raum. So haben wir es umgesetzt.',
  'teaser': 'Ein Interviewfilm wird lebendig, wenn er zwischen zwei Bildwelten wechselt: draußen offen und in Bewegung, drinnen ruhig und konzentriert. Frankfurt liefert mit dem Mainufer die passende Kulisse.',
  'image': 'interviewfilm-sitzinterview.jpg',
  'cta': 'firma',
  'videos': ['490733983'],
  'links': [['/imagefilm-frankfurt/', 'Imagefilm & Recruitingvideo'], ['/ratgeber/interview-video-unternehmen/', 'Ratgeber: Interview-Video fürs Unternehmen']],
  'faq': [],
  "html": """<p class="intro">Ein Interviewfilm wird lebendig, wenn er zwischen zwei Bildwelten wechselt: draußen offen und in Bewegung, drinnen ruhig und konzentriert. Frankfurt liefert mit dem Mainufer die passende Kulisse.</p>
<p class="glance"><strong>Auf einen Blick:</strong> Zwei Drehorte · Außenaufnahmen am Main · Sitzinterview mit seitlichem Licht · Teil eines 6-minütigen Wissenschaftsfilms</p>
<dl class="facts"><dt>Ort</dt><dd>Mainufer und Innenraum, Frankfurt</dd><dt>Datum</dt><dd>Film veröffentlicht am 14.12.2020</dd><dt>Auftrag</dt><dd>Frankfurter Teil des Wissenschaftsfilms „Magic Targets for Paul Ehrlich’s Magic Bullets“ (fbb biomed)</dd><dt>Format</dt><dd>Außenszene plus Sitzinterview, Gesamtfilm 6:09 Minuten</dd></dl>
<figure class="fig"><img src="{{ROOT}}assets/img/content/interviewfilm-sitzinterview.jpg" alt="Standbild aus dem fertigen Film: das Sitzinterview mit seitlichem Licht." loading="lazy" width="1600" height="844"><figcaption>Standbild aus dem fertigen Film: das Sitzinterview mit seitlichem Licht.</figcaption></figure>
<h3>Der Film zum Projekt</h3>
<div class="vgrid">{{VID:490733983}}</div>
<p>Mayorov Media hat den Frankfurter Teil dieses Wissenschaftsfilms gedreht.</p>
<h2>Die Aufgabe</h2>
<p>Für einen Wissenschaftsfilm über Paul Ehrlich und seine Idee der „Zauberkugeln“ (gezielt wirkende Medikamente) sollten wir den Frankfurter Teil drehen: ein Gespräch zweier Gesprächspartner am Mainufer und ein klassisches Interview in einem Raum mit historischem Bezug. Paul Ehrlich hat lange in Frankfurt geforscht – der Drehort ist deshalb Teil der Geschichte.</p>
<h2>Die Herausforderung</h2>
<p><strong>Ton draußen:</strong> Wind, Verkehr und Wasser machen Außenton schwierig.</p>
<p><strong>Wechselndes Licht:</strong> Draußen wechseln Sonne und Wolken schnell, die Szene muss im Schnitt trotzdem zusammenpassen.</p>
<h2>Unsere Lösung</h2>
<p>Am Mainufer haben wir die beiden Gesprächspartner am Geländer mit Blick auf den Fluss gefilmt, aus mehreren Perspektiven, damit im Schnitt Varianten zur Verfügung stehen. Für den Ton draußen sind Funkmikrofone mit Windschutz Standard.</p>
<p>Das Sitzinterview im Innenraum haben wir bewusst dunkler und ruhiger gestaltet: ein seitliches Licht, viel Raum im Hintergrund, das Porträt an der Wand als Bezug zum Thema.</p>
<h2>Das Ergebnis</h2>
<p>Zwei Bildwelten in einem Film. Gerade dieser Wechsel hält Zuschauer bei einem sechsminütigen Wissenschaftsfilm bei der Stange. Das Standbild oben zeigt das fertige Interview.</p>
<figure class="fig"><img src="{{ROOT}}assets/img/content/interviewfilm-mainufer-frankfurt.jpg" alt="Dreh am Mainufer: zwei Gesprächspartner am Geländer, die Kamera auf Augenhöhe." loading="lazy" width="1600" height="903"><figcaption>Dreh am Mainufer: zwei Gesprächspartner am Geländer, die Kamera auf Augenhöhe.</figcaption></figure>
""",
 },
 {
  'path': '/projekte/ausstellungseroeffnung-museum-frankfurt/',
  'kind': 'projekt',
  'kicker': 'Kultur & Ausstellungseröffnung',
  'h1': 'Ausstellungseröffnung im Museum filmen: Foyer, Reden und Exponate ohne Zusatzlicht',
  'title': 'Ausstellungseröffnung filmen: Praxisbericht | Mayorov Media',
  'desc': 'Volles Foyer, dunkle Ausstellungsräume: Wie wir die Eröffnung von „STREIT. Eine Annäherung“ im Museum für Kommunikation gefilmt haben.',
  'teaser': 'Bei einer Ausstellungseröffnung passiert alles gleichzeitig: Reden im Foyer, Gäste in den Räumen, Exponate, die erklärt werden wollen. Der Film soll beides zeigen – das Ereignis und den Inhalt.',
  'image': 'ausstellungseroeffnung-foyer.jpg',
  'cta': 'event',
  'videos': ['777942527', '480902768'],
  'links': [['/eventfilm-frankfurt/', 'Eventfilm Frankfurt'], ['/ratgeber/eventvideo-verwendungen/', 'Ratgeber: Sechs Verwendungen für Ihr Eventmaterial']],
  'faq': [],
  "html": """<p class="intro">Bei einer Ausstellungseröffnung passiert alles gleichzeitig: Reden im Foyer, Gäste in den Räumen, Exponate, die erklärt werden wollen. Der Film soll beides zeigen – das Ereignis und den Inhalt.</p>
<p class="glance"><strong>Auf einen Blick:</strong> Ausstellung vorab gedreht · Eröffnung ohne Zusatzlicht begleitet</p>
<dl class="facts"><dt>Ort</dt><dd>Museum für Kommunikation Frankfurt</dd><dt>Ausstellung</dt><dd>„STREIT. Eine Annäherung“</dd><dt>Lieferung</dt><dd>Ausstellungsteaser (1:33)</dd></dl>
<figure class="fig"><img src="{{ROOT}}assets/img/content/ausstellungseroeffnung-foyer.jpg" alt="Volles Foyer bei der Eröffnung: Reden ohne Zusatzlicht drehen." loading="lazy" width="1600" height="800"><figcaption>Volles Foyer bei der Eröffnung: Reden ohne Zusatzlicht drehen.</figcaption></figure>
<h3>Der Film zum Projekt</h3>
<div class="vgrid">{{VID:777942527}}</div>
<h3>Weiterer Film für das Museum</h3>
<div class="vgrid">{{VID:480902768}}</div>
<h2>Die Herausforderung</h2>
<p>Ein volles Foyer und dazu Ausstellungsräume mit Spotlicht auf den Exponaten. Mit großem Licht würden wir die Stimmung zerstören und die Gäste stören.</p>
<p>Die Ausstellung lebt von Texten und Objekten. Im Film müssen sie lesbar und verständlich sein, ohne dass er zur Führung wird.</p>
<h2>Unsere Lösung</h2>
<p>Die Ausstellungsräume haben wir <strong>in Ruhe gedreht</strong>: Kamera auf Stativ, langsame Bewegungen, Details der Objekte und Wandtexte. Bei der Eröffnung haben wir dann das Ereignis begleitet: Reden, Gesichter, Gespräche.</p>
<p>Gefilmt wurde ohne Zusatzlicht, damit die Atmosphäre erhalten bleibt.</p>
<div class="figs"><figure class="fig"><img src="{{ROOT}}assets/img/content/ausstellung-titel-im-raum.jpg" alt="Der Titel der Ausstellung im Raum." loading="lazy" width="800" height="1600"><figcaption>Der Titel der Ausstellung im Raum.</figcaption></figure><figure class="fig"><img src="{{ROOT}}assets/img/content/ausstellung-exponate-spotlicht.jpg" alt="Exponate mit Spotlicht: langsame Bewegungen vom Stativ." loading="lazy" width="1600" height="800"><figcaption>Exponate mit Spotlicht: langsame Bewegungen vom Stativ.</figcaption></figure></div>
<h2>Das Ergebnis</h2>
<p>Bilder, die Lust auf die Ausstellung machen und gleichzeitig den Eröffnungsabend festhalten.</p>
""",
 },
 {
  'path': '/einblicke/eventtag-hinter-den-kulissen/',
  'kind': 'projekt',
  'kicker': 'Hinter den Kulissen',
  'h1': 'So läuft ein Eventtag bei uns: vom Transportwagen bis zum Schnitt vor Ort',
  'title': 'Eventfilm: So läuft ein Drehtag ab | Mayorov Media',
  'desc': 'Packen, Aufbau, Dreh, Schnitt noch am Event: ein ehrlicher Blick hinter die Kulissen eines Eventtags von Mayorov Media.',
  'teaser': 'Ein Eventtag beginnt nicht mit dem ersten Vortrag, sondern am Abend vorher mit einem vollen Transportwagen. Ein Blick auf das, was Kunden normalerweise nicht sehen.',
  'image': 'eventtag-transportwagen-equipment.jpg',
  'cta': 'event',
  'videos': ['846428069'],
  'links': [['/eventfilm-frankfurt/', 'Eventfilm Frankfurt'], ['/ratgeber/eventfilm-kosten/', 'Ratgeber: Was kostet ein Eventfilm?']],
  'faq': [],
  "html": """<p class="intro">Ein Eventtag beginnt nicht mit dem ersten Vortrag, sondern am Abend vorher mit einem vollen Transportwagen. Ein Blick auf das, was Kunden normalerweise nicht sehen.</p>
<p class="glance"><strong>Auf einen Blick:</strong> Ablauf in vier Schritten · Schnittplatz auf Anfrage direkt in der Location · erster Videoschnitt innerhalb von 48 Stunden</p>
<dl class="facts"><dt>Für wen</dt><dd>Veranstalter, die wissen wollen, was am Eventtag passiert</dd><dt>Lieferzeit</dt><dd>Erster Videoschnitt innerhalb von 48 Stunden nach dem Event, gebuchte Fotos spätestens am Tag nach dem Event</dd><dt>Korrekturen</dt><dd>je nach Paket keine, 2 oder 3 Runden</dd></dl>
<figure class="fig"><img src="{{ROOT}}assets/img/content/eventtag-transportwagen-equipment.jpg" alt="Der Abend vorher: Alles kommt auf einen Wagen." loading="lazy" width="1200" height="1600"><figcaption>Der Abend vorher: Alles kommt auf einen Wagen.</figcaption></figure>
<h3>Kurzer Einblick im Film</h3>
<div class="vgrid">{{VID:846428069}}</div>
<h2>Am Vorabend: Packen</h2>
<p>Kameras, Objektive, Ton, Licht, Stative, Akkus und Speicherkarten kommen auf einen Transportwagen, damit wir mit einem Gang vom Auto in den Saal kommen. Doppelt dabei ist, was den Tag kosten würde, wenn es ausfällt.</p>
<h2>Am Eventtag: Drehen</h2>
<p>Wir sind vor den Gästen da, holen die Akkreditierung, sprechen mit der Saaltechnik und stellen die festen Kameras auf. Während des Programms arbeiten wir mobil: im Saal, auf der Fläche, bei Interviews draußen vor dem Gebäude.</p>
<div class="figs"><figure class="fig"><img src="{{ROOT}}assets/img/content/eventtag-interview-im-freien.jpg" alt="Interview im Freien – Ton und Kamera werden auch hier sauber aufgebaut." loading="lazy" width="1200" height="1600"><figcaption>Interview im Freien – Ton und Kamera werden auch hier sauber aufgebaut.</figcaption></figure><figure class="fig"><img src="{{ROOT}}assets/img/content/eventtag-schnittplatz-location.jpg" alt="Schnittplatz direkt in der Location für schnelle Clips." loading="lazy" width="900" height="1600"><figcaption>Schnittplatz direkt in der Location für schnelle Clips.</figcaption></figure></div>
<h2>Noch am Event: Schneiden</h2>
<p>Wenn der Kunde Material sehr schnell braucht, zum Beispiel für Social Media am selben Abend, richten wir auf Anfrage einen Schnittplatz direkt in der Location ein. So entstehen erste Clips, während das Event noch läuft.</p>
<p>Ein Beispiel ist das <a href="{{ROOT}}projekte/eventfilm-same-day-edit-frankfurt/">Fallbeispiel „Eventfilm am selben Tag“</a>: Bei der Investment Management Exhibition 2023 entstand der Film noch am selben Tag.</p>
<figure class="fig"><img src="{{ROOT}}assets/img/content/ablauf-erstgespraech-bis-lieferung.png" alt="Unser Ablauf vom Erstgespräch bis zur Lieferung." loading="lazy" width="1600" height="454"><figcaption>Unser Ablauf vom Erstgespräch bis zur Lieferung.</figcaption></figure>
<h2>Danach: Liefern</h2>
<p>Die bearbeiteten Fotos kommen – falls gebucht – spätestens am Tag nach dem Event, der erste Videoschnitt innerhalb von 48 Stunden nach dem Event. Wie viele Korrekturrunden enthalten sind, hängt vom Paket ab: keine beim 2-Stunden-Paket, zwei beim Halbtag, drei beim Ganztag.</p>
""",
 },
 {
  'path': '/projekte/eventfilm-same-day-edit-frankfurt/',
  'kind': 'projekt',
  'kicker': 'Schnitt am selben Tag',
  'h1': 'Eventfilm am selben Tag: Investment Management Exhibition 2023',
  'title': 'Schnitt am selben Tag: Eventfilm noch am Eventtag | Mayorov Media',
  'desc': 'Projektbericht: Eventfilm zur Investment Management Exhibition 2023 in Frankfurt – gedreht, geschnitten und geliefert am selben Tag.',
  'teaser': 'Ein Eventfilm wirkt am stärksten, solange das Event noch läuft: Er kann am Abend geteilt und am nächsten Morgen gezeigt werden. Dafür muss der Schnitt am selben Tag fertig sein.',
  'image': 'same-day-edit-ime-2023-ausstellerstand.jpg',
  'cta': 'event',
  'videos': ['866799621', '751280973'],
  'links': [['/eventfilm-frankfurt/', 'Eventfilm Frankfurt'], ['/ratgeber/eventfilm-kosten/', 'Ratgeber: Was kostet ein Eventfilm?']],
  'faq': [],
  "html": """<p class="intro">Ein Eventfilm wirkt am stärksten, solange das Event noch läuft: Er kann am Abend geteilt und am nächsten Morgen gezeigt werden. Dafür muss der Schnitt am selben Tag fertig sein.</p>
<p class="glance"><strong>Auf einen Blick:</strong> Fachausstellung der Investmentbranche · Film 2:35 Minuten · Dreh und Schnitt am selben Tag · wir begleiten die IME seit 2022</p>
<dl class="facts"><dt>Event</dt><dd>Investment Management Exhibition (IME) 2023, Motto „#buildingbridges“</dd><dt>Datum und Ort</dt><dd>14.–15.09.2023, Frankfurt am Main</dd><dt>Leistung</dt><dd>Eventfilm mit Schnitt und Lieferung am selben Tag · Kunde seit 2022</dd><dt>Ergebnis</dt><dd>Eventfilm, 2:35 Minuten</dd></dl>
<h3>Der Film zum Projekt</h3>
<div class="vgrid">{{VID:866799621}}</div>
<h3>Unser Film zur IME 2022</h3>
<div class="vgrid">{{VID:751280973}}</div>
<p>Wir begleiten die Investment Management Exhibition seit 2022 – derselbe Kunde hat uns 2023 wieder gebucht.</p>
<h2>Die Aufgabe</h2>
<p>Die Investment Management Exhibition ist eine Fachausstellung der Investmentbranche in Frankfurt. Gewünscht war ein Film, der noch während der Veranstaltung genutzt werden kann.</p>
<h2>Die Herausforderung</h2>
<p><strong>Zeit:</strong> Zwischen der letzten Aufnahme und der Lieferung liegen nur wenige Stunden. Jede Minute Schnitt, die vorher geplant werden kann, wird vorher geplant.</p>
<p><strong>Freigabe:</strong> Ein Film am selben Tag braucht eine Ansprechperson, die ihn auch am selben Tag freigibt.</p>
<h2>Unsere Lösung</h2>
<p>Vorab steht der Rahmen fest: Logo, Titel, Musik und die Programmpunkte, die auf jeden Fall in den Film gehören. Am Eventtag wird gedreht und parallel gesichtet; der Schnitt beginnt, sobald die wichtigsten Momente im Kasten sind – auf Wunsch an einem Schnittplatz direkt in der Location (siehe <a href="{{ROOT}}einblicke/eventtag-hinter-den-kulissen/">Fallbeispiel „So läuft ein Eventtag“</a>).</p>
<h2>Das Ergebnis</h2>
<p>Ein Eventfilm von 2:35 Minuten, geliefert am selben Tag. Der Veranstalter hatte uns schon 2022 gebucht und kam 2023 wieder – für uns die schönste Form von Feedback.</p>
<h2>Tipp für Veranstalter</h2>
<p>Ein Schnitt am selben Tag ist auf Anfrage möglich; Aufwand und Preis nennen wir Ihnen vorab im Angebot. Wenn Sie den Film am selben Tag brauchen, sprechen Sie es bitte schon bei der Anfrage an – nicht erst am Eventtag. Legen Sie fest, wer freigibt, und schicken Sie Logo, Farben und Programm vorab. Dann ist ein fertiger Film am Abend realistisch.</p>
""",
 },
 {
  'path': '/ratgeber/interview-video-unternehmen/',
  'kind': 'ratgeber',
  'kicker': 'Interview & Vorbereitung',
  'h1': 'Interview-Video fürs Unternehmen: So läuft der Dreh ab und so bereiten Sie Ihre Leute vor',
  'title': 'Interview-Video fürs Unternehmen: Ablauf | Mayorov Media',
  'desc': 'Wie ein Interview-Dreh abläuft, wie lange er dauert und wie sich Gesprächspartner vorbereiten – mit Skizze unseres Interview-Aufbaus.',
  'teaser': 'Interviews sind das Herz fast jedes Unternehmensfilms: Geschäftsführung, Fachleute, Mitarbeitende erzählen in eigenen Worten. Damit das vor der Kamera gelingt, braucht es zwei Dinge: einen ruhigen, professionellen Aufbau und Gesprächspartner, die wissen, was auf sie zukommt.',
  'image': 'klinik-interview-set-flur.jpg',
  'cta': 'firma',
  'videos': [],
  'links': [['/imagefilm-frankfurt/', 'Imagefilm & Recruitingvideo'], ['/projekte/recruitingfilm-geiger/', 'Fallbeispiel: Recruitingfilm mit echten Mitarbeitenden'], ['/projekte/interviewfilm-frankfurt-mainufer/', 'Fallbeispiel: Interviewfilm am Mainufer']],
  'faq': [['Bekommen die Gesprächspartner die Fragen vorher?', 'Ja, als Stichpunkte. Wörtlich vorbereitete Antworten klingen vor der Kamera fast immer abgelesen.'], ['Können wir das Interview vor der Veröffentlichung sehen?', 'Ja. Sie erhalten einen ersten Schnitt und können Änderungen wünschen. Wie viele Korrekturrunden enthalten sind, steht in Ihrem Angebot.']],
  "html": """<p class="intro">Interviews sind das Herz fast jedes Unternehmensfilms: Geschäftsführung, Fachleute, Mitarbeitende erzählen in eigenen Worten. Damit das vor der Kamera gelingt, braucht es zwei Dinge: einen ruhigen, professionellen Aufbau und Gesprächspartner, die wissen, was auf sie zukommt.</p>
<h2>So läuft ein Interview-Dreh ab</h2>
<ul><li><strong>Vorgespräch (15–30 Minuten, telefonisch):</strong> Wir klären Ziel des Films, Gesprächspartner und Themen. Die Fragen schicken wir als Stichpunkte vorab, nicht als fertigen Text.</li><li><strong>Aufbau:</strong> Wir bauen Kamera, Licht und Ton auf, bevor die Gesprächspartner kommen.</li><li><strong>Interview (15–30 Minuten pro Person):</strong> Ein lockeres Gespräch, kein Verhör. Versprecher sind kein Problem, wir schneiden sie heraus.</li><li><strong>Schnittbilder (30–60 Minuten):</strong> Die Person bei der Arbeit, am Arbeitsplatz, im Gespräch mit Kollegen – damit der Film nicht nur aus „Köpfen“ besteht.</li></ul>
<h2>Unser Aufbau: zwei Kameras, drei Lichter, Ansteckmikrofon</h2>
<p><strong>Die Person</strong> sitzt mit zwei bis drei Metern Abstand zum Hintergrund, damit der Hintergrund weich wird. <strong>Die A-Kamera</strong> steht frontal auf Augenhöhe, <strong>die B-Kamera</strong> etwa 45 Grad seitlich mit engerem Ausschnitt – so lassen sich Kürzungen im Schnitt unsichtbar machen. <strong>Das Licht</strong> kommt weich und schräg von vorn, dazu eine schwache Aufhellung und ein Kantenlicht von hinten. <strong>Der Ton</strong> läuft über ein Ansteckmikrofon und parallel über einen zweiten Recorder.</p>
<figure class="fig"><img src="{{ROOT}}assets/img/content/interview-aufbau-draufsicht.png" alt="Unser Standard-Aufbau für Interviews (Draufsicht)." loading="lazy" width="1561" height="1179"><figcaption>Unser Standard-Aufbau für Interviews (Draufsicht).</figcaption></figure>
<h2>So bereiten Sie Ihre Gesprächspartner vor</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Thema</strong></th><th><strong>Unsere Empfehlung</strong></th></tr></thead><tbody><tr><th scope="row">Kleidung</th><td>Einfarbig, keine feinen Streifen oder kleinen Karos (flimmern im Bild), nichts komplett Weißes oder Schwarzes</td></tr><tr><th scope="row">Vorbereitung</th><td>Stichpunkte lesen, nicht auswendig lernen. Frei erzählt wirkt glaubwürdiger</td></tr><tr><th scope="row">Blick</th><td>Zum Interviewer schauen, nicht in die Kamera</td></tr><tr><th scope="row">Antworten</th><td>In ganzen Sätzen antworten und die Frage aufgreifen („Bei uns im Lager …“), weil die Frage im Film nicht zu hören ist</td></tr><tr><th scope="row">Ort</th><td>Ein ruhiger Raum mit etwas Tiefe; Fenster lieber seitlich als im Rücken</td></tr></tbody></table></div>
<h2>Beispiele aus unserer Arbeit</h2>
<p>Interviews mit Mitarbeitenden: Recruitingfilm Pflegefachkraft für das Rheumazentrum RLP (3:22, <a href="https://vimeo.com/1064687077" target="_blank" rel="noopener">Film bei Vimeo</a>). Interviews mit Fachleuten an zwei Drehorten: der Wissenschaftsfilm über Paul Ehrlich (<a href="{{ROOT}}projekte/interviewfilm-frankfurt-mainufer/">Fallbeispiel „Interviewfilm am Mainufer“</a>, <a href="https://vimeo.com/490733983" target="_blank" rel="noopener">Film bei Vimeo</a>).</p>
<h2>Häufige Fragen</h2>
<h3>Bekommen die Gesprächspartner die Fragen vorher?</h3>
<p>Ja, als Stichpunkte. Wörtlich vorbereitete Antworten klingen vor der Kamera fast immer abgelesen.</p>
<h3>Können wir das Interview vor der Veröffentlichung sehen?</h3>
<p>Ja. Sie erhalten einen ersten Schnitt und können Änderungen wünschen. Wie viele Korrekturrunden enthalten sind, steht in Ihrem Angebot.</p>
""",
 },
 {
  'path': '/ratgeber/konferenz-filmen-checkliste/',
  'kind': 'ratgeber',
  'kicker': 'Konferenz & Checkliste',
  'h1': 'Konferenz filmen: Die Checkliste für Veranstalter',
  'title': 'Konferenz filmen: Checkliste | Mayorov Media',
  'desc': 'Was Veranstalter vor dem Dreh klären sollten: Programm, Kamerapositionen, Folien, Ton, Einwilligungen, Lieferformate – mit Zeitplan und Kosten.',
  'teaser': 'Die meisten Probleme bei Konferenzvideos entstehen nicht am Eventtag, sondern weil vorher eine Frage nicht gestellt wurde. Diese Checkliste gehen wir mit jedem Kunden im Vorgespräch durch – Sie können sie auch nutzen, wenn Sie mit einem anderen Team arbeiten.',
  'image': 'konferenz-hauptkamera-kontrollmonitor.jpg',
  'cta': 'event',
  'videos': [],
  'links': [['/konferenz-video-frankfurt/', 'Konferenz filmen & aufzeichnen'], ['/projekte/konferenz-aufzeichnung-medizin-gipfel/', 'Fallbeispiel: Medizin-Gipfel mit drei Kameras']],
  'faq': [['Brauchen wir für eine Konferenz mehrere Kameras?', 'Für einen Highlight-Film reicht oft eine Kamera. Wenn komplette Vorträge veröffentlicht werden sollen, sind zwei bis drei Kameras und Folien direkt im Bild deutlich besser.'], ['Was ist, wenn ein Redner nicht gefilmt werden möchte?', 'Dann schalten wir bei diesem Programmpunkt ab oder zeigen nur die Folien. Das sollte vorher im Programm vermerkt sein.']],
  "html": """<p class="intro">Die meisten Probleme bei Konferenzvideos entstehen nicht am Eventtag, sondern weil vorher eine Frage nicht gestellt wurde. Diese Checkliste gehen wir mit jedem Kunden im Vorgespräch durch – Sie können sie auch nutzen, wenn Sie mit einem anderen Team arbeiten.</p>
<h2>Der Zeitplan</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Wann</strong></th><th><strong>Was</strong></th></tr></thead><tbody><tr><th scope="row">6 Wochen vorher</th><td>Ziel festlegen (Highlight-Film, komplette Vorträge, Livestream, Social Media), Team anfragen, Budget klären</td></tr><tr><th scope="row">4 Wochen vorher</th><td>Hinweis auf Foto- und Videoaufnahmen in die Anmeldung aufnehmen</td></tr><tr><th scope="row">2 Wochen vorher</th><td>Programm mit Uhrzeiten und Rednernamen an das Team; Kontakt zur Saaltechnik herstellen</td></tr><tr><th scope="row">1 Woche vorher</th><td>Kamerapositionen, Folien-Ausgang und Tonsignal mit der Saaltechnik abstimmen; Interviewpartner festlegen</td></tr><tr><th scope="row">Am Vortag / Morgen</th><td>Aufbau, Testbild, Tonprobe; kurzer Abgleich mit der Moderation</td></tr><tr><th scope="row">Danach</th><td>Freigabe des ersten Schnitts, Verteilung der Formate an Presse, Sponsoren, Social Media</td></tr></tbody></table></div>
<h2>Die Checkliste</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Thema</strong></th><th><strong>Was zu klären ist</strong></th></tr></thead><tbody><tr><th scope="row">Ziel</th><td>Wofür wird das Material genutzt? Wer schaut es an?</td></tr><tr><th scope="row">Programm</th><td>Ablauf mit Uhrzeiten, Namen der Redner, wer ist besonders wichtig (Keynote, Sponsor, Vorstand)?</td></tr><tr><th scope="row">Kamerapositionen</th><td>Fester Platz für die Kamera, die den ganzen Saal zeigt, mit freier Sicht und Strom in der Nähe</td></tr><tr><th scope="row">Folien</th><td>Gibt es einen HDMI- oder SDI-Ausgang am Regiepult der Saaltechnik?</td></tr><tr><th scope="row">Ton</th><td>Bekommen wir ein Signal vom Saalpult? Gibt es Handmikrofone für Publikumsfragen?</td></tr><tr><th scope="row">Licht</th><td>Ist die Bühne ausgeleuchtet? Sind LED-Wände sehr hell?</td></tr><tr><th scope="row">Interviews</th><td>Mit wem, wann, wo? Ein ruhiger Raum für 30 Minuten reicht.</td></tr><tr><th scope="row">Lieferung</th><td>Welche Formate (16:9, 9:16, Untertitel), bis wann, an wen?</td></tr></tbody></table></div>
<p>Wie ein Aufbau mit drei Kameras und Regie konkret aussieht, zeigt die Skizze im <a href="{{ROOT}}projekte/konferenz-aufzeichnung-medizin-gipfel/">Fallbeispiel „Medizin-Gipfel mit drei Kameras“</a>.</p>
<h2>Einwilligungen und Datenschutz</h2>
<p>Auf Veranstaltungen gelten für Foto- und Videoaufnahmen das Kunsturhebergesetz und die DSGVO. Bewährt haben sich ein klarer Hinweis bei der Anmeldung und am Eingang, ein Bereich ohne Kamera und eine Möglichkeit für Gäste, sich zu kennzeichnen, wenn sie nicht ins Bild möchten. Die genaue Ausgestaltung sollten Veranstalter mit ihrer Rechtsberatung klären – wir unterstützen mit Hinweistexten.</p>
<h2>Was kostet die Aufzeichnung einer Konferenz?</h2>
<p>Für einen Highlight-Film Ihrer Konferenz nutzen Sie unsere Event-Pakete: 2, 4 oder 8 Stunden Drehzeit ab {{PRICE:2h}} zzgl. MwSt., für einen ganzen Konferenztag z. B. das Ganztagspaket für {{PRICE:8h}}. Komplette Aufzeichnungen aller Vorträge, einzelne Vorträge, mehrere Kameras mit Bildregie, parallele Bühnen oder Livestream kalkulieren wir individuell. Alle Details und Beispielrechnungen stehen im <a href="{{ROOT}}ratgeber/eventfilm-kosten/">Ratgeber „Was kostet ein Eventfilm?“</a>.</p>
<h2>Häufige Fragen</h2>
<h3>Brauchen wir für eine Konferenz mehrere Kameras?</h3>
<p>Für einen Highlight-Film reicht oft eine Kamera. Wenn komplette Vorträge veröffentlicht werden sollen, sind zwei bis drei Kameras und Folien direkt im Bild deutlich besser.</p>
<h3>Was ist, wenn ein Redner nicht gefilmt werden möchte?</h3>
<p>Dann schalten wir bei diesem Programmpunkt ab oder zeigen nur die Folien. Das sollte vorher im Programm vermerkt sein.</p>
""",
 },
 {
  'path': '/ratgeber/eventvideo-verwendungen/',
  'kind': 'ratgeber',
  'kicker': 'Eventmaterial & Verwendung',
  'h1': 'Was bekommen Sie aus einem Drehtag? Sechs Verwendungen für Ihr Eventmaterial',
  'title': 'Eventvideo: 6 Verwendungen für einen Drehtag | Mayorov Media',
  'desc': 'Highlight-Film, Speaker-Clips, Pressefotos, Sponsoren-Report, Teaser, Dokumentation: Wie Veranstalter aus einem Drehtag Material für Monate gewinnen.',
  'teaser': 'Viele Veranstalter buchen einen Eventfilm und nutzen am Ende genau einen Film. Dabei steckt in einem Drehtag Material für Monate – wenn man vorher daran denkt.',
  'image': 'bts-kameramann-gimbal-messehalle-frankfurt.jpg',
  'cta': 'event',
  'videos': [],
  'links': [['/eventfilm-frankfurt/', 'Eventfilm Frankfurt'], ['/projekte/ausstellungseroeffnung-museum-frankfurt/', 'Fallbeispiel: Ausstellungseröffnung im Museum']],
  'faq': [['Bekommen wir auch Hochformat?', 'Hochformat ist auf Anfrage möglich, wenn wir es vorher wissen – ob es im Paket enthalten ist oder als Zusatz berechnet wird, steht in Ihrem Angebot. Dann achten wir schon beim Dreh darauf, dass das Wichtige in die Bildmitte passt.']],
  "html": """<p class="intro">Viele Veranstalter buchen einen Eventfilm und nutzen am Ende genau einen Film. Dabei steckt in einem Drehtag Material für Monate – wenn man vorher daran denkt.</p>
<figure class="fig"><img src="{{ROOT}}assets/img/content/drehtag-sechs-verwendungen.png" alt="Ein Drehtag, sechs Verwendungen." loading="lazy" width="1590" height="980"><figcaption>Ein Drehtag, sechs Verwendungen.</figcaption></figure>
<h2>1. Highlight-Film</h2>
<p>Meist ein bis drei Minuten, je nach Event – für Website, Newsletter und die Einladung zum nächsten Jahr. Er zeigt Atmosphäre, Menschen und die wichtigsten Momente. Beispiel: Sommerfest Gauditours (2:08, <a href="https://vimeo.com/1053796329" target="_blank" rel="noopener">Film bei Vimeo</a>).</p>
<h2>2. Speaker-Clips</h2>
<p>30 bis 60 Sekunden pro Redner mit dem stärksten Satz des Vortrags. Ideal für LinkedIn – und Redner teilen ihren eigenen Clip gern, was die Reichweite des Events vervielfacht. Wie kurze Interviews mit Rednern in einen Eventfilm eingebaut werden, zeigt „Eigenkapitalforum mit Interviews“ (<a href="https://vimeo.com/1163336941" target="_blank" rel="noopener">Film bei Vimeo</a>).</p>
<h2>3. Fotos für Presse und Website</h2>
<p>Bühne, Publikum, Networking, Details wie Namensschilder oder Catering. Sortiert nach Programmpunkten, damit Presse und Social Media sofort das Passende finden.</p>
<h2>4. Sponsoren-Report</h2>
<p>Bilder, auf denen Logos und Stände der Sponsoren sichtbar sind. Damit belegen Sie die vereinbarte Präsenz – und erleichtern die Verlängerung im nächsten Jahr. Die Weitergabe an Sponsoren als Dritte klären wir im Angebot.</p>
<h2>5. Teaser für das nächste Event</h2>
<p>Mit dem Material von diesem Jahr wird das nächste Event beworben. Ein 15-Sekunden-Teaser im Hochformat eignet sich für Stories; Hochformat und die Nutzung für bezahlte Anzeigen klären wir im Angebot.</p>
<h2>6. Interne Dokumentation</h2>
<p>Gerade bei geschlossenen Veranstaltungen oft der wichtigste Zweck: Vorträge für Mitarbeitende, die nicht dabei sein konnten, oder als Nachweis gegenüber Fördergebern.</p>
<h2>Was das für die Planung bedeutet</h2>
<p>Damit das klappt, sprechen wir vorher ab, welche Verwendungen geplant sind. Ein Speaker-Clip für LinkedIn braucht zum Beispiel ein Hochformat und einen kurzen, klaren Satz – darauf achten wir dann schon beim Dreh.</p>
<h2>Häufige Fragen</h2>
<h3>Bekommen wir auch Hochformat?</h3>
<p>Hochformat ist auf Anfrage möglich, wenn wir es vorher wissen – ob es im Paket enthalten ist oder als Zusatz berechnet wird, steht in Ihrem Angebot. Dann achten wir schon beim Dreh darauf, dass das Wichtige in die Bildmitte passt.</p>
""",
 },
 {
  'path': '/ratgeber/eventfilm-kosten/',
  'kind': 'ratgeber',
  'kicker': 'Kosten & Pakete',
  'h1': 'Was kostet ein Eventfilm? Pakete, Preise und was den Preis beeinflusst',
  'title': 'Was kostet ein Eventfilm? Preise erklärt | Mayorov Media',
  'desc': 'Eventfilm ab {{PRICE:2h}} netto: Was in unseren Paketen steckt, welche Faktoren den Preis bestimmen und wie Sie das passende Paket für Ihr Event finden.',
  'teaser': '„Was kostet das?“ ist die erste Frage fast jedes Veranstalters – und die Antwort „kommt drauf an“ hilft niemandem. Deshalb arbeiten wir mit festen Paketen und sagen offen, was drinsteckt.',
  'image': 'bts-kameramann-dreh-kongress-frankfurt.jpg',
  'cta': 'event',
  'videos': [],
  'links': [['/eventfilm-frankfurt/', 'Eventfilm Frankfurt'], ['/projekte/eventfilm-same-day-edit-frankfurt/', 'Fallbeispiel: Eventfilm am selben Tag']],
  'faq': [['Gibt es versteckte Kosten?', 'Nein. Was im Paket steckt, steht in der Tabelle oben. Alles darüber hinaus – zum Beispiel weitere Drehstunden, eine zweite Kamera oder Anfahrtskosten – nennen wir Ihnen vorab im Angebot. Sie zahlen nur, was vereinbart ist.'], ['Können wir mehrere Tage buchen?', 'Ja. Für mehrtägige Konferenzen erstellen wir ein individuelles Angebot.']],
  "html": """<p class="intro">„Was kostet das?“ ist die erste Frage fast jedes Veranstalters – und die Antwort „kommt drauf an“ hilft niemandem. Deshalb arbeiten wir mit festen Paketen und sagen offen, was drinsteckt.</p>
<h2>Unsere drei Pakete</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th></th><th><strong>Kompakt</strong></th><th><strong>Halbtag</strong></th><th><strong>Ganztag</strong></th></tr></thead><tbody><tr><th scope="row">Preis</th><td>{{PRICE:2h}}</td><td>{{PRICE:4h}}</td><td>{{PRICE:8h}}</td></tr><tr><th scope="row">Drehzeit</th><td>2 Stunden</td><td>4 Stunden</td><td>8 Stunden</td></tr><tr><th scope="row">Qualität</th><td>Full HD</td><td>4K</td><td>4K</td></tr><tr><th scope="row">Postproduktion</th><td>inklusive</td><td>inklusive</td><td>inklusive</td></tr><tr><th scope="row">Korrekturrunden</th><td>keine</td><td>2</td><td>3</td></tr><tr><th scope="row">Musik</th><td>lizenziert</td><td>lizenziert</td><td>lizenziert</td></tr><tr><th scope="row">Typischer Einsatz</th><td>Kurzer Clip, wenige Eindrücke</td><td>Abendevent mit Reden und Networking</td><td>Konferenz, Townhall, Teamevent</td></tr></tbody></table></div>
<p>Alle Preise zzgl. MwSt. 40 bearbeitete Fotos können Sie zu jedem Paket für {{PRICE:photos}} hinzubuchen; sie kommen spätestens am Tag nach dem Event. Der erste Videoschnitt kommt innerhalb von 48 Stunden nach dem Event. Dauert Ihr Event länger als die gebuchte Drehzeit, sind zusätzliche Stunden auf Anfrage möglich.</p>
<h2>Was den Preis eines Eventfilms bestimmt</h2>
<ul><li><strong>Drehzeit:</strong> Der größte Faktor. Ein Abendempfang braucht weniger Zeit als eine ganztägige Konferenz.</li><li><strong>Anzahl der Kameras:</strong> Für komplette Vortragsaufzeichnungen oder Livestreams braucht es mehr Technik und Personal als für einen Highlight-Film.</li><li><strong>Umfang der Postproduktion:</strong> Ein Highlight-Film ist schneller geschnitten als zwölf einzelne Vorträge mit Folien und Bauchbinden.</li><li><strong>Zusatzleistungen auf Anfrage:</strong> zum Beispiel weitere Drehstunden, eine zweite Kamera, Interviews, Untertitel oder Hochformat-Versionen für Social Media.</li></ul>
<h2>Drei Beispielrechnungen</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Event</strong></th><th><strong>Paket</strong></th><th><strong>Preis zzgl. MwSt.</strong></th></tr></thead><tbody><tr><th scope="row">Ganztägige Konferenz mit Fotos</th><td>Ganztag + 40 Fotos</td><td>{{PRICE:8h}} + {{PRICE:photos}} = {{PRICE:8h+p}}</td></tr><tr><th scope="row">Abendempfang mit Reden und Networking</th><td>Halbtag</td><td>{{PRICE:4h}}</td></tr><tr><th scope="row">Kurzer Social-Media-Clip vom Firmenevent</th><td>Kompakt</td><td>{{PRICE:2h}}</td></tr></tbody></table></div>
<h2>Welches Paket passt zu Ihrem Event?</h2>
<ul><li><strong>Sie brauchen nur ein paar Eindrücke für Social Media?</strong> Kompakt.</li><li><strong>Abendevent mit Reden, Buffet und Networking?</strong> Halbtag.</li><li><strong>Konferenz oder Tagesveranstaltung mit Programm?</strong> Ganztag – bei Bedarf mit Fotos.</li></ul>
<h2>Beispiele aus unserer Arbeit</h2>
<p>So sehen die Ergebnisse aus: ein Firmen-Sommerfest (<a href="https://vimeo.com/1053796329" target="_blank" rel="noopener">Film bei Vimeo</a>), eine Fachausstellung mit Schnitt am selben Tag (<a href="https://vimeo.com/866799621" target="_blank" rel="noopener">Film bei Vimeo</a>) und eine Hoteleröffnung (<a href="https://vimeo.com/1010291924" target="_blank" rel="noopener">Film bei Vimeo</a>).</p>
<h2>Häufige Fragen</h2>
<h3>Gibt es versteckte Kosten?</h3>
<p>Nein. Was im Paket steckt, steht in der Tabelle oben. Alles darüber hinaus – zum Beispiel weitere Drehstunden, eine zweite Kamera oder Anfahrtskosten – nennen wir Ihnen vorab im Angebot. Sie zahlen nur, was vereinbart ist.</p>
<h3>Können wir mehrere Tage buchen?</h3>
<p>Ja. Für mehrtägige Konferenzen erstellen wir ein individuelles Angebot.</p>
""",
 },
]

# Nachtrag 08.12.2026: Behind-the-Scenes-Clips und Fußball-Beispiel (Daniel)
FILME.update({'790785844': {'title': 'Hinter den Kulissen: So entsteht eine Show (Kurzfassung)', 'dur': 'PT1M22S', 'len': '1:22', 'date': '2023-01-19'}, '783682791': {'title': 'Hinter den Kulissen: So entsteht eine Show', 'dur': 'PT3M54S', 'len': '3:54', 'date': '2022-12-22'}, '718310627': {'title': 'Eventfilm: Pokalfinale im Carl-Benz-Stadion, Mannheim', 'dur': 'PT2M29S', 'len': '2:29', 'date': '2022-06-08'}})
for _p in PAGES:
    if _p["path"] == "/einblicke/eventtag-hinter-den-kulissen/":
        _p["videos"] = ["562393646", "783682791", "846428069"]
        _p["html"] = _p["html"].replace('<h3>Kurzer Einblick im Film</h3>\n<div class="vgrid">{{VID:846428069}}</div>',
            '<h3>Unser Team bei der Arbeit</h3>\n<div class="vgrid">{{VID:562393646}}{{VID:783682791}}{{VID:846428069}}</div>\n'
            '<p>Das Making-of der Ceratizit-Show und „So entsteht eine Show“ zeigen unser Team bei einer Show-Produktion, der dritte Clip beim Fotografieren auf einem Event.</p>')
        assert "562393646" in _p["html"]
    if _p["path"] == "/eventfilm-frankfurt/":
        _p["videos"] = ["885716472", "1053796329", "1010291924", "987127540", "718310627", "850891077"]
        _p["html"] = _p["html"].replace("{{VID:987127540}}{{VID:850891077}}", "{{VID:987127540}}{{VID:718310627}}{{VID:850891077}}")
        _p["html"] = _p["html"].replace("<li>Details: Location, Branding, Catering, Sponsoren</li>",
            "<li>Details: Location, Branding, Catering, Sponsoren</li><li>Sportevents, zum Beispiel ein Pokalfinale im Stadion</li>")
        assert "718310627" in _p["html"] and "Sportevents" in _p["html"]

# Nachtrag 08.12.2026: vier Clips „How we work“ (Postproduktion, quadratisch)
FILME.update({'793651980': {'title': 'So arbeiten wir: Light ’em up! – Lichtakzente setzen', 'len': '0:38', 'dur': 'PT0M38S', 'date': '2023-01-28'}, '793651930': {'title': 'So arbeiten wir: Focus Fix – Schärfe korrigieren', 'len': '0:19', 'dur': 'PT0M19S', 'date': '2023-01-28'}, '793652229': {'title': 'So arbeiten wir: Transitions – Übergänge im Schnitt', 'len': '0:29', 'dur': 'PT0M29S', 'date': '2023-01-28'}, '793652156': {'title': 'So arbeiten wir: Logo clean up – Logos bereinigen', 'len': '0:36', 'dur': 'PT0M36S', 'date': '2023-01-28'}})
HWW = ['793651980', '793651930', '793652229', '793652156']

# 08.12.2026: Ceratizit-Film ersetzt das erste Behind-the-Scenes-Video (Daniel)
FILME["562393646"] = {"title": "Industriefilm: Ceratizit – Making-of der Show", "len": "4:50", "dur": "PT4M50S", "date": "2021-06-13"}


# ---------------------------------------------------------------------------
# SEO-Ausbau 10.12.2026 (Konkurrenzvergleich Frankfurt/Rhein-Main)
# Nur bestätigte Fakten: Pakete, 48 h, Sprachen, Abnahme-Regeln, Kunden aus den Referenzfilmen.
# ---------------------------------------------------------------------------

KUNDEN = ('<h2>Für wen wir schon gearbeitet haben</h2>\n<p>Eine Auswahl aus unseren Referenzfilmen: Commerzbank, CommerzReal, Cvent, Brand USA, '
          'ESCRS Congress, SER Summit, GITC, Eigenkapitalforum, Investment Management Exhibition, Museum für Kommunikation Frankfurt, '
          'Capcora, GEW, Thinkport, Geiger und der Hessische Rundfunk (Doku-Reihe „Mittendrin – Flughafen Frankfurt“).</p>\n')

REGION = ('<h2>Einsatzgebiet: Frankfurt und Rhein-Main</h2>\n<p>Wir arbeiten von Frankfurt aus und drehen in der ganzen Stadt – '
          'im Kongresssaal, in der Firmenzentrale, in Eventlocations wie dem Spark oder der Gaia Lounge und im Museum für Kommunikation am Museumsufer. '
          'Genauso kommen wir zu Ihnen nach Offenbach, Wiesbaden, Mainz, Darmstadt, Hanau, Bad Homburg und in den Taunus. '
          'Mehr dazu: <a href="{{ROOT}}eventfilm-rhein-main/">Eventfilm im Rhein-Main-Gebiet</a>.</p>\n')

REGELN = ('<h2>Was in jedem Paket gilt</h2>\n<ul><li><strong>Ihre Abnahme:</strong> Sie sehen den ersten Videoschnitt vor der Fertigstellung. Personen, die nicht gezeigt werden möchten, nehmen wir in jedem Paket heraus; weitere Änderungswünsche sind im Halbtags- und Ganztagspaket in zwei bzw. drei Korrekturrunden enthalten, im Kompakt-Paket nicht.</li>'
          '<li><strong>Postproduktion inklusive:</strong> Schnitt, Farbe, Ton und lizenzierte Musik sind im Festpreis enthalten.</li>'
          '<li><strong>Klarer Ablauf:</strong> Ihre Anfrage ist unverbindlich. Wir prüfen die Verfügbarkeit und schicken Ihnen ein Angebot; der Auftrag kommt erst mit Ihrer Bestätigung zustande.</li>'
          '<li><strong>Nutzungsrechte inklusive:</strong> für Social Media, Website, interne Kommunikation und die Bewerbung der nächsten Veranstaltung; Paid Media, TV/Kino oder Weitergabe an Dritte klären wir im Angebot.</li>'
          '<li><strong>Zwei Sprachen:</strong> Interviews und Absprachen auf Deutsch oder Englisch.</li></ul>\n')

F_PREIS = ['Was kostet ein Eventfilm bei Ihnen?', 'Es gibt drei feste Pakete nach Drehzeit vor Ort: 2 Stunden {{PRICE:2h}}, 4 Stunden {{PRICE:4h}} und 8 Stunden {{PRICE:8h}}, jeweils zzgl. MwSt. Postproduktion und lizenzierte Musik sind enthalten. Dauert Ihr Event länger, sind zusätzliche Stunden auf Anfrage möglich.']
F_PREIS_KONF = ['Was kostet die Aufzeichnung unserer Konferenz?', 'Für einen Highlight-Film nutzen Sie unsere Event-Pakete: 2 Stunden {{PRICE:2h}}, 4 Stunden {{PRICE:4h}} oder 8 Stunden {{PRICE:8h}} Drehzeit, jeweils zzgl. MwSt. Die komplette Aufzeichnung aller Vorträge, einzelne Vorträge, mehrere Kameras mit Bildregie, parallele Bühnen und Livestream kalkulieren wir individuell.']
F_SCHNELL_KONF = ['Wie schnell bekommen wir die Aufnahmen?', 'Den ersten Videoschnitt des Highlight-Films liefern wir innerhalb von 48 Stunden nach dem Event. Die Lieferzeit für komplette Vortragsaufzeichnungen legen wir im Angebot fest.']
F_SCHNELL = ['Wie schnell bekommen wir den Film?', 'Den ersten Videoschnitt liefern wir innerhalb von 48 Stunden nach dem Event. Ein Schnitt noch am selben Tag ist auf Anfrage möglich – bitte sprechen Sie uns früh darauf an.']
F_ENTFERNEN = ['Können wir Personen oder Aufnahmen entfernen lassen?', 'Personen, die nicht gezeigt werden möchten, nehmen wir in jedem Paket heraus. Weitere Änderungen sind im Halbtags- und Ganztagspaket in zwei bzw. drei Korrekturrunden enthalten, im Kompakt-Paket nicht.']
F_ENTFERNEN_FOTO = ['Können wir einzelne Fotos aussortieren lassen?', 'Ja. Bilder von Personen, die nicht gezeigt werden möchten, nehmen wir heraus. Welche Fotos Sie anschließend veröffentlichen, entscheiden Sie.']
F_SPRACHE = ['In welchen Sprachen arbeiten Sie?', 'Auf Deutsch und Englisch – für Absprachen und, auf Anfrage, für Interviews mit internationalen Gästen und Rednern.']
F_ZAHLUNG = ['Wie läuft die Anfrage ab?', 'Ihre Anfrage ist unverbindlich. Wir prüfen die Verfügbarkeit und schicken Ihnen ein Angebot mit allen Konditionen. Der Auftrag kommt erst zustande, wenn Sie das Angebot bestätigen.']
F_FOTOS = ['Können wir Fotos dazubuchen?', 'Ja. Zu jedem Videopaket gibt es 40 bearbeitete Fotos für {{PRICE:photos}} zzgl. MwSt., Lieferung spätestens am Tag nach dem Event. Mehr Fotos oder nur Fotos ohne Film bieten wir mit individuellem Angebot an.']
REGION_IMG = ('<h2>Einsatzgebiet: Frankfurt und Rhein-Main</h2>\n<p>Wir drehen bei Ihnen im Unternehmen – in Frankfurt, im Rhein-Main-Gebiet '
              'und nach Absprache auch darüber hinaus.</p>\n')  # C-069: Imagefilm ohne Event-Text
F_REGION = ['Kommen Sie auch außerhalb von Frankfurt?', 'Ja, im ganzen Rhein-Main-Gebiet, zum Beispiel nach Offenbach, Wiesbaden, Mainz, Darmstadt, Hanau oder Bad Homburg. Ob für Ihren Veranstaltungsort Anfahrtskosten anfallen, nennen wir Ihnen vorab im Angebot.']
F_BLITZ = ['Fotografieren Sie mit Blitz?', 'Nur im Notfall in sehr dunklen Räumen – stört er, schalten wir ihn sofort aus.']
F_MENGE = ['Wie viele Fotos bekommen wir?', 'Als Ergänzung zu einem Videopaket erhalten Sie 40 bearbeitete Fotos. Brauchen Sie mehr Fotos oder nur Fotos ohne Film, machen wir Ihnen ein individuelles Angebot.']
F_LIEFER_FOTO = ['Wann bekommen wir die Fotos?', 'Spätestens am Tag nach dem Event.']

EXTRA = {
    '/eventfilm-frankfurt/': {
        'title': 'Eventfilm Frankfurt ab {{PRICE:2h}} – erster Schnitt in 48 h | Mayorov Media',
        'faq': [F_PREIS, F_SCHNELL, F_ENTFERNEN, F_FOTOS, F_SPRACHE, F_REGION, F_ZAHLUNG],
        'before': '<h2>Pakete</h2>', 'insert': REGELN + REGION,
        'end': KUNDEN,
    },
    '/konferenz-video-frankfurt/': {
        'faq': [F_PREIS_KONF, F_SCHNELL_KONF, F_SPRACHE, F_ENTFERNEN, F_REGION],
        'before': '<h2>Pakete</h2>', 'insert': REGELN + REGION,
        'end': KUNDEN,
    },
    '/eventfotograf-frankfurt/': {
        'title': 'Eventfotograf Frankfurt für Firmenevents | Mayorov Media',
        'faq': [F_MENGE, F_LIEFER_FOTO, F_BLITZ, F_ENTFERNEN_FOTO, F_REGION],
        'before': '<h2>Preise</h2>', 'insert': REGION,
        'end': KUNDEN,
    },
    '/imagefilm-frankfurt/': {
        'title': 'Imagefilm Frankfurt mit echten Mitarbeitenden | Mayorov Media',
        'faq': [['Wer sieht den Film vor der Veröffentlichung?', 'Sie. Sie erhalten einen ersten Schnitt und können Änderungen wünschen; wie viele Korrekturrunden enthalten sind, steht in Ihrem Angebot. Personen, die nicht gezeigt werden möchten, nehmen wir heraus.'], F_SPRACHE, F_REGION],
        'before': '<h2>Preise</h2>', 'insert': REGION_IMG,
        'end': KUNDEN,
    },
}


def _faq_html(items):
    return "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in items)


for _p in PAGES:
    _x = EXTRA.get(_p['path'])
    if not _x:
        continue
    if 'title' in _x:
        _p['title'] = _x['title']
    _h = _p['html'].replace(_x['before'], _x['insert'] + _x['before'], 1)
    _new = [f for f in _x['faq'] if f[0] not in [q for q, _ in _p['faq']]]
    _p['faq'] = _p['faq'] + _new
    if '<h2>Häufige Fragen</h2>' in _h:
        _h = _h.rstrip() + "\n" + _faq_html(_new)
    else:
        _h = _h.rstrip() + "\n<h2>Häufige Fragen</h2>\n" + _faq_html(_new)
    _p['html'] = _h + _x['end']


# Neue Seiten nur auf Deutsch (de_only): build.py lässt sie in EN/ES weg und setzt keine Sprachverweise.
PAGES += [
 {
  'path': '/videograf-frankfurt/',
  'kind': 'leistung',
  'de_only': True,
  'kicker': 'Leistung',
  'h1': 'Videograf in Frankfurt',
  'title': 'Videograf Frankfurt: Eventvideo ab {{PRICE:2h}} | Mayorov Media',
  'desc': 'Videograf für Events und Konferenzen in Frankfurt: feste Pakete ab {{PRICE:2h}} netto, erster Videoschnitt innerhalb von 48 Stunden nach dem Event, 40 Fotos auf Wunsch dazu.',
  'teaser': '',
  'image': '',
  'cta': 'event',
  'videos': ['850891077', '885716472', '866799621', '937465825'],
  'links': [['/eventfilm-frankfurt/', 'Eventfilm Frankfurt'], ['/konferenz-video-frankfurt/', 'Konferenz filmen & aufzeichnen'], ['/eventfotograf-frankfurt/', 'Eventfotograf Frankfurt'], ['/imagefilm-frankfurt/', 'Imagefilm & Recruitingvideo'], ['/ratgeber/eventfilm-kosten/', 'Ratgeber: Was kostet ein Eventfilm?']],
  'faq': [F_PREIS, F_SCHNELL, F_FOTOS, F_ENTFERNEN, F_SPRACHE, F_REGION],
  'html': """<p class="intro">Sie suchen einen Videografen in Frankfurt, der pünktlich da ist, unauffällig dreht und schnell liefert? Wir filmen Konferenzen und Firmenevents zu festen Paketpreisen, mit erstem Videoschnitt innerhalb von 48 Stunden nach dem Event und auf Wunsch mit Fotos aus derselben Hand. Interviews und Imagefilme kalkulieren wir individuell.</p>
<h2>Videograf oder Filmproduktion?</h2>
<p>Bei uns müssen Sie sich nicht entscheiden: Wir stellen das Team passend zu Ihrem Projekt zusammen und arbeiten bei Events mit festen Paketpreisen statt langer Angebotsschleifen. Sie haben einen Ansprechpartner von der Anfrage bis zur Lieferung.</p>
<h2>Wofür Sie uns buchen</h2>
<ul><li><a href="{{ROOT}}eventfilm-frankfurt/">Eventfilm</a> für Firmenfeiern, Jubiläen, Eröffnungen und Abendveranstaltungen</li><li><a href="{{ROOT}}konferenz-video-frankfurt/">Konferenzfilm</a>: Highlight-Film zum Paketpreis, komplette Aufzeichnung mit mehreren Kameras, Folien und Ton vom Saalpult auf Angebot</li><li><a href="{{ROOT}}eventfotograf-frankfurt/">Eventfotos</a> zusätzlich zum Film</li><li><a href="{{ROOT}}imagefilm-frankfurt/">Imagefilm und Recruitingvideo</a> mit Ihren echten Mitarbeitenden</li><li>Interviews und kurze Clips für LinkedIn und Instagram (auf Anfrage)</li></ul>
<h2>Pakete und Preise</h2>
<ul><li><strong>2 Stunden – {{PRICE:2h}}:</strong> kurzer Event-Clip mit allgemeinen Eindrücken, Full HD, ohne Korrekturrunde</li><li><strong>4 Stunden – {{PRICE:4h}}:</strong> typisches Abendevent mit Reden und Networking, 4K, zwei Korrekturrunden</li><li><strong>8 Stunden – {{PRICE:8h}}:</strong> Konferenz oder ganztägiges Event, 4K, drei Korrekturrunden</li><li><strong>+ {{PRICE:photos}}:</strong> 40 bearbeitete Fotos zu jedem Paket</li></ul>
<p>Alle Preise zzgl. MwSt. Mehr zu Kosten und Beispielen im <a href="{{ROOT}}ratgeber/eventfilm-kosten/">Ratgeber „Was kostet ein Eventfilm?“</a>.</p>
""" + REGELN + """<h3>Referenzfilme</h3>
<div class="vgrid">{{VID:850891077}}{{VID:885716472}}{{VID:866799621}}{{VID:937465825}}</div>
<p>Auch fürs Fernsehen: Für den Hessischen Rundfunk haben wir an der Doku-Reihe „Mittendrin – Flughafen Frankfurt“ mitgearbeitet.</p>
""" + KUNDEN + REGION + """<p><strong>Google: 5,0 von 5 Sternen aus 15 Bewertungen</strong> (Stand 18.12.2026) · Facebook: 5,0 aus 7 Bewertungen</p>
<blockquote class="quote"><p>„Mayorov Media ist, nach unserer Erfahrung, sehr professionell und liefert Top-Qualität. Kann herzlich empfehlen.“</p><footer>Vladimir D., Google-Bewertung</footer></blockquote>
<h2>Häufige Fragen</h2>
""" + _faq_html([F_PREIS, F_SCHNELL, F_FOTOS, F_ENTFERNEN, F_SPRACHE, F_REGION]),
 },
 {
  'path': '/eventfilm-rhein-main/',
  'kind': 'leistung',
  'de_only': True,
  'kicker': 'Einsatzgebiet',
  'h1': 'Eventfilm im Rhein-Main-Gebiet',
  'title': 'Eventfilm Rhein-Main: Wiesbaden, Mainz, Darmstadt | Mayorov Media',
  'desc': 'Eventfilm und Eventfotos in Wiesbaden, Mainz, Darmstadt, Offenbach, Hanau und Bad Homburg – aus Frankfurt, mit festen Paketen ab {{PRICE:2h}}.',
  'teaser': '',
  'image': '',
  'cta': 'event',
  'videos': ['1019813680', '718310627', '1053796329'],
  'links': [['/eventfilm-frankfurt/', 'Eventfilm Frankfurt'], ['/konferenz-video-frankfurt/', 'Konferenz filmen & aufzeichnen'], ['/videograf-frankfurt/', 'Videograf in Frankfurt'], ['/buchen/', 'Projekt unverbindlich anfragen']],
  'faq': [F_REGION, F_PREIS, F_SCHNELL, F_SPRACHE],
  'html': """<p class="intro">Ihr Event findet nicht in Frankfurt statt, sondern in Wiesbaden, Mainz, Darmstadt oder Offenbach? Kein Problem: Von Frankfurt aus sind wir schnell im ganzen Rhein-Main-Gebiet – mit denselben festen Paketen und dem ersten Videoschnitt innerhalb von 48 Stunden nach dem Event.</p>
<h2>Hier sind wir im Einsatz</h2>
<ul><li><strong>Frankfurt am Main:</strong> Konferenzen, Firmenevents, Eröffnungen – siehe <a href="{{ROOT}}eventfilm-frankfurt/">Eventfilm Frankfurt</a></li><li><strong>Offenbach:</strong> Firmenevents und Veranstaltungen direkt vor den Toren Frankfurts</li><li><strong>Wiesbaden:</strong> Kongresse, Empfänge und Galas in der Landeshauptstadt</li><li><strong>Mainz:</strong> Firmenfeiern, Konferenzen und Jubiläen</li><li><strong>Darmstadt:</strong> Wissenschafts- und Tech-Veranstaltungen, Firmenevents</li><li><strong>Hanau, Bad Homburg und Taunus:</strong> Tagungen, Sommerfeste und Teamevents</li></ul>
<p>Auch darüber hinaus waren wir schon unterwegs – zum Beispiel beim Pokalfinale im Carl-Benz-Stadion in Mannheim.</p>
<h2>Was wir drehen</h2>
<ul><li><a href="{{ROOT}}eventfilm-frankfurt/">Eventfilme</a> von Firmenfeiern, Jubiläen und Abendveranstaltungen</li><li><a href="{{ROOT}}konferenz-video-frankfurt/">Konferenzaufzeichnungen</a> mit mehreren Kameras</li><li><a href="{{ROOT}}eventfotograf-frankfurt/">Eventfotos</a> zusätzlich zum Film</li><li><a href="{{ROOT}}imagefilm-frankfurt/">Imagefilme und Recruitingvideos</a> bei Ihnen im Unternehmen</li></ul>
<h2>Pakete</h2>
<p>2 Stunden {{PRICE:2h}}, 4 Stunden {{PRICE:4h}}, 8 Stunden {{PRICE:8h}}, jeweils zzgl. MwSt.; 40 bearbeitete Fotos für {{PRICE:photos}} dazu. Ob für Ihren Veranstaltungsort Anfahrtskosten anfallen, nennen wir Ihnen vorab im Angebot.</p>
""" + REGELN + """<h3>Referenzfilme</h3>
<div class="vgrid">{{VID:1019813680}}{{VID:718310627}}{{VID:1053796329}}</div>
""" + KUNDEN + """<p><strong>Google: 5,0 von 5 Sternen aus 15 Bewertungen</strong> (Stand 18.12.2026) · Facebook: 5,0 aus 7 Bewertungen</p>
<h2>Häufige Fragen</h2>
""" + _faq_html([F_REGION, F_PREIS, F_SCHNELL, F_SPRACHE]),
 },
]


# ---------------------------------------------------------------------------
# Ausbau 10.12.2026 (abends): Leistungsseiten auf Konkurrenzniveau (900+ Wörter).
# Ratschläge und Einordnung – keine neuen Zusagen. Livestream: laut Daniel auf Anfrage, ohne Festpreis.
# ---------------------------------------------------------------------------

F_LIVE = ['Können Sie die Veranstaltung auch live streamen?', 'Ja, auf Anfrage. Einen Festpreis gibt es dafür nicht – wir erstellen Ihnen ein individuelles Angebot.']

MORE = {
'/eventfilm-frankfurt/': """<h2>Typische Anlässe</h2>
<ul><li><strong>Konferenzen und Kongresse:</strong> Highlight-Film mit Rednern, Publikum und Atmosphäre</li><li><strong>Firmenjubiläen:</strong> Reden, Gäste und Momente, die man später wieder zeigen möchte</li><li><strong>Sommerfeste und Weihnachtsfeiern:</strong> Stimmung für Intranet, Karriereseite und Social Media</li><li><strong>Eröffnungen und Produktlaunches:</strong> der Moment der Enthüllung und die ersten Reaktionen</li><li><strong>Townhall-Meetings und Teamevents:</strong> Botschaften der Geschäftsführung für alle, die nicht dabei waren</li><li><strong>Empfänge und Abendveranstaltungen:</strong> Location, Gäste, Networking</li></ul>
<h2>Welches Paket passt zu Ihrem Event?</h2>
<p>Der Paketpreis richtet sich nach der Drehzeit vor Ort; dauert Ihr Event länger, sind zusätzliche Stunden auf Anfrage möglich. Als Faustregel:</p>
<ul><li><strong>2 Stunden ({{PRICE:2h}}):</strong> wenn Sie allgemeine Eindrücke brauchen und sich das Programm wiederholt – etwa bei einem Stand oder einer Ausstellung. Ergebnis ist ein kurzer Clip in Full HD.</li><li><strong>4 Stunden ({{PRICE:4h}}):</strong> das typische Abendevent mit Begrüßung, Reden, Buffet und Networking. In 4K, mit zwei Korrekturrunden.</li><li><strong>8 Stunden ({{PRICE:8h}}):</strong> Konferenz, Townhall oder ein ganzer Eventtag mit wechselndem Programm. In 4K, mit drei Korrekturrunden.</li></ul>
<p>Unsicher? Schicken Sie uns kurz Datum und Ablauf – wir sagen Ihnen, welches Paket reicht.</p>
<h2>Tipps für einen guten Eventfilm</h2>
<ul><li><strong>Wichtige Personen vorher nennen:</strong> Wer muss unbedingt im Film vorkommen – Geschäftsführung, Ehrengäste, Sponsoren?</li><li><strong>Kurze Interviews anfragen:</strong> Wenn Sie Stimmen von Gästen im Film möchten, sagen Sie es vorher – zehn ruhige Minuten mit zwei oder drei Gästen machen den Film persönlicher.</li><li><strong>Gäste informieren:</strong> Ein Hinweis in der Einladung oder am Eingang, dass gefilmt wird, erspart Diskussionen.</li><li><strong>Formate früh festlegen:</strong> Brauchen Sie zusätzlich Hochformat für Instagram oder LinkedIn (auf Anfrage)? Dann planen wir das beim Dreh mit ein.</li><li><strong>Programm schicken:</strong> Mit dem Ablaufplan wissen wir, wann wir wo sein müssen.</li></ul>
<p>Was Sie aus einem Drehtag noch alles machen können, steht im <a href="{{ROOT}}ratgeber/eventvideo-verwendungen/">Ratgeber „Sechs Verwendungen für Ihr Eventmaterial“</a>.</p>
""",
'/konferenz-video-frankfurt/': """<h2>Wofür sich eine Konferenzaufzeichnung lohnt</h2>
<ul><li><strong>Mediathek:</strong> Vorträge für Teilnehmende zum Nachschauen und für alle, die kein Ticket hatten</li><li><strong>Sponsoren und Partner:</strong> Belegmaterial, wie präsent ihre Marke auf der Bühne war</li><li><strong>Speaker-Clips:</strong> kurze Ausschnitte, die Redner selbst auf LinkedIn teilen – zusätzliche Reichweite für Ihre Konferenz</li><li><strong>Werbung fürs nächste Jahr:</strong> ein Highlight-Film, der zeigt, warum man dabei sein sollte</li><li><strong>Interne Weiterbildung:</strong> Fachvorträge für Kolleginnen und Kollegen, die nicht anreisen konnten</li></ul>
<h2>Highlight-Film oder komplette Aufzeichnung?</h2>
<p>Ein <strong>Highlight-Film</strong> fasst die Konferenz meist in ein bis drei Minuten zusammen: Stimmung, Kernaussagen, Gäste. Dafür reicht oft eine Kamera. Eine <strong>komplette Aufzeichnung</strong> zeigt jeden Vortrag in voller Länge – dann lohnen sich zwei bis drei Kameras, eine Bildregie und die Folien direkt aus dem Präsentationsrechner. Viele Veranstalter kombinieren beides: Aus demselben Drehtag können der Highlight-Film, die Vortragsvideos und kurze Clips entstehen – was Sie brauchen, legen wir im Angebot fest.</p>
<h2>Livestream auf Anfrage</h2>
<p>Sie möchten die Konferenz zusätzlich live übertragen – für Teilnehmende im Homeoffice oder an anderen Standorten? Das ist auf Anfrage möglich. Weil Technik und Aufwand stark vom Saal und vom Programm abhängen, gibt es dafür keinen Festpreis: Sie bekommen ein individuelles Angebot.</p>
<h2>Internationale Konferenzen</h2>
<p>Frankfurt ist eine internationale Konferenzstadt – viele Programme laufen auf Englisch. Wir arbeiten auf Deutsch und Englisch und führen Interviews mit Rednern auf Deutsch oder Englisch. Beispiele sind der ESCRS Congress, die GITC und die Investment Management Exhibition.</p>
""",
'/eventfotograf-frankfurt/': """<h2>Typische Einsätze</h2>
<ul><li><strong>Konferenzen und Kongresse:</strong> Redner, Panels, Publikum, Sponsorenflächen</li><li><strong>Preisverleihungen und Galas:</strong> Bühne, Übergaben, Gruppenbilder</li><li><strong>Firmenevents:</strong> Jubiläen, Sommerfeste, Weihnachtsfeiern</li><li><strong>Eröffnungen und Empfänge:</strong> Gäste, Location, Details</li><li><strong>Ausstellungen:</strong> Exponate, Besucher, Eröffnungsrede</li></ul>
<h2>Foto und Video aus einer Hand</h2>
<p>Wenn Sie ohnehin einen Eventfilm planen, lohnt es sich, die Fotos gleich mitzubuchen: Sie haben einen Ansprechpartner und eine abgestimmte Bildsprache. Die Fotos bekommen Sie spätestens am Tag nach dem Event, den ersten Videoschnitt innerhalb von 48 Stunden nach dem Event – so haben Sie für Pressemitteilung, LinkedIn-Beitrag und Newsletter alles beisammen, solange das Event noch Thema ist.</p>
<h2>Tipps für Ihre Eventfotos</h2>
<ul><li><strong>Wunschliste für Motive schicken:</strong> Wer muss unbedingt aufs Bild – Vorstand, Sponsoren, Ehrengäste?</li><li><strong>Gruppenfoto einplanen:</strong> Fünf Minuten im Programm reichen, wenn alle wissen, wann und wo.</li><li><strong>Licht bedenken:</strong> Wir fotografieren mit dem vorhandenen Licht und setzen Blitz nur im Notfall in sehr dunklen Räumen ein – stört er, schalten wir ihn sofort aus. Gut beleuchtete Bühnen und Räume bringen die schönsten Bilder.</li><li><strong>Kennzeichnung anbieten:</strong> Ein Hinweis oder ein Sticker für Gäste, die nicht fotografiert werden möchten, macht es für alle einfacher.</li><li><strong>Verwendung klären:</strong> Presse, Website, Social Media, Sponsoren – dann wählen wir die passenden Motive und Formate.</li></ul>
""",
'/imagefilm-frankfurt/': """<h2>Imagefilm, Recruitingvideo oder Interview – was passt?</h2>
<ul><li><strong>Imagefilm:</strong> zeigt, wer Sie sind und was Sie ausmacht – für Website, Messe und Vertrieb.</li><li><strong>Recruitingvideo:</strong> zeigt den Arbeitsalltag aus Sicht der Mitarbeitenden – für Stellenanzeigen, Karriereseite und Social Media; Hochformat auf Anfrage.</li><li><strong>Interviewfilm:</strong> lässt Geschäftsführung, Fachleute oder Kunden zu Wort kommen – glaubwürdig und mit überschaubarem Aufwand produziert.</li><li><strong>Jubiläumsfilm:</strong> erzählt die Geschichte des Unternehmens mit Menschen von heute.</li></ul>
<h2>So bereiten Sie den Drehtag vor</h2>
<ul><li><strong>Eine Ansprechperson festlegen,</strong> die am Drehtag Türen öffnet und Fragen klärt.</li><li><strong>Freiwillige fragen:</strong> Wer gern vor der Kamera steht, wirkt am natürlichsten.</li><li><strong>Einwilligungen einholen</strong> von allen, die erkennbar im Film zu sehen sind.</li><li><strong>Drehorte aufräumen:</strong> Arbeitsplätze, Hallen, Besprechungsräume – Ordnung sieht man im Bild sofort.</li><li><strong>Zeitfenster blocken,</strong> damit der Betrieb in den anderen Bereichen weiterläuft.</li></ul>
<h2>Wo der Film eingesetzt wird</h2>
<p>Ein guter Unternehmensfilm arbeitet lange für Sie: auf der Startseite und der Karriereseite, auf Messen, in Präsentationen, im Onboarding neuer Mitarbeitender und als kurze Clips auf LinkedIn und Instagram. Deshalb planen wir von Anfang an mit, welche Formate Sie brauchen – Querformat für Website und Messe, Hochformat für Social Media, Untertitel für Videos ohne Ton.</p>
""",
'/videograf-frankfurt/': """<h2>Livestream auf Anfrage</h2>
<p>Neben Film und Foto ist auch ein Livestream möglich – zum Beispiel für Konferenzen mit Teilnehmenden an mehreren Standorten. Dafür gibt es keinen Festpreis; Sie bekommen ein individuelles Angebot.</p>
""",
}

for _p in PAGES:
    _m = MORE.get(_p['path'])
    if not _m:
        continue
    for _mark in ('<h2>Was in jedem Paket gilt</h2>', '<h2>Einsatzgebiet', '<h3>Referenzfilme</h3>'):
        if _mark in _p['html']:
            _p['html'] = _p['html'].replace(_mark, _m + _mark, 1)
            break
    if _p['path'] in ('/konferenz-video-frankfurt/', '/videograf-frankfurt/'):
        _p['faq'] = _p['faq'] + [F_LIVE]
        if _p['html'].rstrip().endswith(KUNDEN.rstrip()):
            _p['html'] = _p['html'].rstrip()[:-len(KUNDEN.rstrip())] + _faq_html([F_LIVE]) + KUNDEN
        else:
            _p['html'] = _p['html'].rstrip() + "\n" + _faq_html([F_LIVE])


MORE2 = {
'/eventfilm-rhein-main/': ("<h2>Was wir drehen</h2>", """<h2>So läuft es ab</h2>
<ul><li><strong>1. Anfrage:</strong> Datum, Ort und grober Ablauf genügen – per Formular, Mail oder Telefon.</li><li><strong>2. Angebot und Bestätigung:</strong> Wir prüfen die Verfügbarkeit und schicken Ihnen ein Angebot mit dem passenden Paket zum Festpreis; der Auftrag kommt erst zustande, wenn Sie es bestätigen.</li><li><strong>3. Vorgespräch:</strong> wichtige Personen, Programmpunkte, gewünschte Formate.</li><li><strong>4. Eventtag:</strong> Wir sind vor den Gästen da und drehen unauffällig.</li><li><strong>5. Lieferung:</strong> erster Videoschnitt innerhalb von 48 Stunden nach dem Event, gebuchte Fotos spätestens am Tag nach dem Event.</li></ul>
<h2>Warum ein Team aus Frankfurt?</h2>
<p>Die meisten Eventlocations im Rhein-Main-Gebiet erreichen wir von Frankfurt aus in weniger als einer Stunde. Sie bekommen dieselbe Arbeitsweise wie bei einem Event in der Stadt: feste Pakete, kurze Abstimmung, schnelle Lieferung – und auf Anfrage Interviews auf Englisch für internationale Gäste.</p>
"""),
'/eventfotograf-frankfurt/': ("<h2>Einsatzgebiet", """<h2>Wofür Sie die Fotos nutzen</h2>
<ul><li>Pressemitteilung und Nachbericht am Tag nach dem Event</li><li>LinkedIn- und Instagram-Beiträge, auch als Bildserie</li><li>Website, Newsletter und Jahresbericht</li><li>Belegbilder für Sponsoren und Partner (die Weitergabe an Dritte klären wir im Angebot)</li><li>Bildmaterial für die Einladung zur nächsten Ausgabe</li></ul>
"""),
'/imagefilm-frankfurt/': ("<h2>Einsatzgebiet", """<h2>Warum echte Mitarbeitende statt Schauspieler?</h2>
<p>Bewerberinnen und Kunden merken schnell, ob ein Film gestellt ist. Wenn Ihre eigenen Leute zeigen, was sie täglich tun, wird der Film glaubwürdig – und Ihr Team erkennt sich wieder. Niemand muss dafür Texte auswendig lernen: Wir drehen echte Arbeitsabläufe und führen Gespräche statt Interviews vom Blatt. Wie das in der Praxis aussieht, zeigt das <a href="{{ROOT}}projekte/recruitingfilm-geiger/">Fallbeispiel Recruitingfilm mit eigenen Mitarbeitenden</a>.</p>
"""),
}
for _p in PAGES:
    if _p['path'] in MORE2:
        _mk, _tx = MORE2[_p['path']]
        _p['html'] = _p['html'].replace(_mk, _tx + _mk, 1)

"""Alle Texte der Website. Deutsch = Originaltexte der bisherigen Seite, Englisch = Übersetzung."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
REVIEWS = json.load(open(os.path.join(HERE, "reviews.json"), encoding="utf-8"))

VIDEOS = [
    {"id": "1053796329", "de": "Eventfilm Sommerfest Gauditours", "en": "Event film: Gauditours summer party"},
    {"id": "987127540", "de": "Eventfilm Brand USA Independence Day Celebration", "en": "Event film: Brand USA Independence Day Celebration"},
    {"id": "1010291924", "de": "Eventfilm CommerzReal Hoteleröffnung", "en": "Event film: CommerzReal hotel opening"},
    {"id": "1019813680", "h": "c2aaeb342a", "de": "Eventfilm Geiger Firmenfeier", "en": "Event film: Geiger company party"},
    {"id": "718310627", "de": "Eventfilm Pokalfinale Fußballbund", "en": "Event film: football cup final"},
    {"id": "751280973", "de": "Eventfilm Investment Management Exhibition im Steigenberger Frankfurt", "en": "Event film: Investment Management Exhibition, Steigenberger Frankfurt"},
    {"id": "885716472", "de": "CVENT in Spark – Kundenevent", "en": "CVENT at Spark – customer event"},
]

GALLERY = [
    ("konferenz-joschka-fischer.jpg", "Eventfotografie Joschka Fischer Konferenz", "Event photography: conference with Joschka Fischer"),
    ("achema-messe-frankfurt.jpg", "Eventfotografie ACHEMA Messe Frankfurt, Teamfoto am Stand", "Event photography: ACHEMA trade fair Frankfurt, team photo at the booth"),
    ("konferenz-uebersetzerkabine.jpg", "Eventfotografie Konferenz, Übersetzerkabine", "Event photography: conference, interpreter booth"),
    ("lesung-katerina-gordeeva.jpg", "Eventfotografie Katerina Gordeeva, öffentliche Lesung", "Event photography: public reading with Katerina Gordeeva"),
    ("lesung-publikum.jpg", "Eventfotografie öffentliche Lesung, Publikum", "Event photography: public reading, audience"),
    ("brand-usa-sommerfest-rooftop.jpg", "Eventfotografie Brand USA Sommerfest im GAIA Frankfurt Rooftop Bar", "Event photography: Brand USA summer party at GAIA rooftop bar, Frankfurt"),
    ("recruitingfilm-geiger.jpg", "Videoproduktion Recruitingfilm für Geiger", "Video production: recruiting film for Geiger"),
    ("investmentkonferenz-steigenberger.jpg", "Eventfotografie im Steigenberger, Investmentkonferenz", "Event photography: investment conference at Steigenberger"),
    ("commerzbank-meetup-techquartier.jpg", "Eventfotografie Commerzbank MeetUp Frankfurt TechQuartier", "Event photography: Commerzbank meetup at TechQuartier Frankfurt"),
    ("food-ingredients-messe.jpg", "Eventfotografie Food Ingredients Messe, Produkte", "Event photography: Food Ingredients trade fair, products"),
    ("heimtextil-frankfurt.jpg", "Eventfotografie auf der Heimtextil Frankfurt", "Event photography at Heimtextil Frankfurt"),
    ("messe-stand.jpg", "Eventfotografie Messe, Besucher am Stand", "Event photography: trade fair, visitors at a booth"),
]

LOGOS = [("Webex", "webex.webp"), ("IBU International Biathlon Union", "ibu-international-biathlon-union.webp"),
         ("Commerzbank", "commerzbank.webp"), ("GIZ", "giz.webp"), ("hr", "hr.svg"),
         ("Amnesty International", "amnesty-international.webp"), ("Fresenius Kabi", "fresenius-kabi.webp"),
         ("ISB Rheinland-Pfalz", "isb-rheinland-pfalz.webp"), ("Messe Frankfurt", "messe-frankfurt.webp"),
         ("Lufthansa", "lufthansa.webp"), ("Pictet", "pictet.webp")]

T = {
 "de": {
  "title": "Eventfilm Frankfurt in 48 Stunden | Mayorov Media",
  "desc": "Die smarte Event-Videoproduktion in Frankfurt. Ergebnisse in 48 Stunden, Foto- und Videopakete zu festen Preisen und transparenten Leistungen. Ein Team mit viel Erfahrung im Rhein-Main-Gebiet.",
  "nav_label": "Hauptnavigation", "nav_service": "Service", "nav_films": "Filme", "nav_prices": "Preise", "nav_reviews": "Stimmen", "nav_contact": "Kontakt",
  "imprint": "Impressum", "privacy": "Datenschutz", "cookies": "Cookie-Einstellungen",
  "btn_contact": "Kontakt", "btn_book": "Paket buchen", "play": "Video abspielen", "stars": "5 von 5 Sternen",
  "h1": "Unkompliziert Eventfilme buchen.",
  "kicker": "In 48 Stunden zum Eventfilm!",
  "sub": "Messen – Konferenzen – Firmenfeiern",
  "lead": "Garantierte Ergebnisse in 48 Stunden. Einfach in der Kommunikation, effizient in der Umsetzung, Foto- und Videopakete zu festen Preisen mit transparenten Leistungen. Ein Team mit viel Erfahrung im Rhein-Main-Gebiet. Auch an Ihrer Location haben wir schon mal gedreht!",
  "lead2": "Gutes Handwerk statt Künstlerattitüde.",
  "track_h": "Unser Track Record",
  "track_big": "10 Jahre, 400+ Events.",
  "track_p": "Offiziell gelisteter Dienstleister der Messe Frankfurt. Zu unseren Kunden zählen Commerzbank, Fresenius, Lufthansa, Webex, Worldbank, GIZ. Trailer für Ausstellungen des Museums für Kommunikation laufen im Kino. Wir sind Zulieferer für TV.",
  "logos_label": "Kunden",
  "service_h": "Unser Service",
  "service_intro": "Sie organisieren eine Messe? Sie halten eine Konferenz oder ein Teamevent? Es gibt etwas zu feiern?",
  "service_points": [
   "Bei Events jagt heutzutage das eine das nächste und niemand schaut sich Bilder von vor zwei Wochen an. Selbstverständlich bekommen Sie die Ergebnisse schnell geliefert – <strong>Fotos spätestens am Folgetag der Veranstaltung, einen ersten Videoschnitt maximal 48 Stunden nach dem Event</strong>.",
   "Wie groß das Team ist, richtet sich nach Ihrem Projekt. Das Equipment ist kompakt – dadurch versperren wir keine Wege, sind <strong>unauffällig und schnell bei jedem Highlight</strong>.",
   "<strong>Wir kennen fast jede Eventlocation der Region</strong>, haben dort bereits produziert. Das bedeutet für Sie: Sie müssen uns keine Fotos der Location schicken und keine Vorab-Besichtigung organisieren.",
   "Wir sind extrem einfach in der Preisgestaltung – <strong>uns interessiert lediglich die Eventdauer</strong>, daraus können wir gut ableiten, wie viel wir produzieren werden und nachbearbeiten müssen.",
   "Auch hinsichtlich der Nutzungsrechte gibt es nichts zu bereden – <strong>nutzen Sie es, wie Sie wollen</strong>. Gern geschehen!"],
  "films_h": "Eventfilme",
  "films_note": "Ein Klick auf ein Video lädt es von Vimeo.",
  "value_h": "Unser Mehrwert",
  "value_points": [
   "Mit Fotos und Videos die coolen Momente einer Veranstaltung festhalten und sie später mit anderen teilen. Damit können Sie die Folgeveranstaltung bewerben oder denen, die dabei waren, eine Erinnerung schenken – Firmenevents profitieren davon, wenn ihre Mitarbeiter im Nachgang Content zum Teilen haben – das ist <strong>kostenlose Werbung und Branding für Ihr Unternehmen</strong>.",
   "Social-Media-Algorithmus-Boost: Fotos und Videos sind <strong>perfekt, um Ihre Veranstaltung auf Social Media zu pushen</strong>. Sie sind interaktiver Content, ziehen Aufmerksamkeit auf sich, sorgen für Likes und Shares und bringen, wenn unterhaltsam gemacht, vielleicht sogar neue Follower.",
   "Bilder und Videos fangen die Stimmung und Atmosphäre der Veranstaltung ein. Sie zeigen, wie viel Spaß die Leute hatten und <strong>machen andere neugierig, selbst dabei zu sein</strong>.",
   "Indem wir die Veranstaltung für Sie dokumentieren, haben Sie auch einen ganz praktischen Mehrwert: Hinterher können Sie schauen, was gut lief und was verbessert werden könnte. Fotos und Videos geben wertvolle Hinweise über beliebte Programmpunkte, überlastete oder unterbeworbene Aktivitäten, Dekoration und Service. <strong>So können Sie zukünftige Events noch besser machen!</strong>"],
  "gallery_h": "Eindrücke",
  "prices_h": "Unsere Preise",
  "prices_intro": "Feste Pakete für Event-Videografie. Entscheidend ist nur die Dauer Ihres Events.",
  "packages": [
   {"name": "Paket Kompakt", "price": "890", "price_raw": "890", "cal": "eventbegleitung-2h", "btn": "2 Std. buchen",
    "desc": "Kurzer Event-Clip, wenn Sie nur ein paar allgemeine Eindrücke sammeln wollen und das Event-Programm sich wiederholt.",
    "features": ["2 Std. Dreh", "Full-HD-Qualität", "Postproduktion", "Keine Korrekturen", "Lizenzierte Musik"]},
   {"name": "Paket Halbtag", "price": "1.490", "price_raw": "1490", "cal": "eventbegleitung-4h", "btn": "4 Std. buchen",
    "desc": "Ein typisches Abendevent: schöne Location, ein paar Statements, Buffet und Networking. Wir kümmern uns um alles.",
    "features": ["4 Std. Dreh", "4K-Qualität", "Postproduktion", "2 Korrekturrunden", "Lizenzierte Musik"]},
   {"name": "Paket Ganztag", "price": "1.990", "price_raw": "1990", "cal": "eventbegleitung-8h", "btn": "8 Std. buchen",
    "desc": "Konferenz, Townhall-Meeting, Teamevent. Zeigen Sie Ihr ausgefallenes Programm, Geschäftsführung und Gäste.",
    "features": ["8 Std. Dreh", "4K-Qualität", "Postproduktion", "3 Korrekturrunden", "Lizenzierte Musik"]}],
  "prices_note": "Sie können 40 Fotos zu jedem Paket für 400 € extra hinzufügen. Alle Preise zzgl. MwSt.",
  "reviews_h": "Unsere Kunden sagen", "reviews_sub": "5,0 aus 15 Bewertungen bei Google", "reviews_all": "Alle Bewertungen auf Google ansehen",
  "closing_1": "Wir fangen die besten Augenblicke Ihrer Veranstaltung ein – professionell, unkompliziert, in 48 Stunden geliefert.",
  "closing_q": "Was bringt’s Ihnen?",
  "closing_points": ["Mehr Reichweite &amp; Interaktion auf Social Media.", "Erinnerungen, die Sie und Ihre Gäste teilen können.", "Einsichten, wie Sie Ihr nächstes Event noch besser machen."],
  "closing_2": "Content, der für Sie arbeitet. Sind Sie bereit, Ihr Event unvergesslich zu machen?",
  "contact_h": "Unkompliziert Eventfilme buchen.",
  "f_name": "Name", "f_email": "E-Mail", "f_phone": "Telefonnummer", "f_msg": "Nachricht", "f_send": "Absenden",
  "f_consent": 'Ich habe die <a href="HREF">Datenschutzerklärung</a> gelesen und bin einverstanden, dass meine Angaben zur Beantwortung meiner Anfrage verarbeitet werden.',
  "f_done": "Danke! Ihre Nachricht ist unterwegs. Wir melden uns schnell bei Ihnen.",
 },
 "en": {
  "title": "Event Film & Photography in Frankfurt – Delivered in 48 Hours | Mayorov Media",
  "desc": "Local event video and photo team in Frankfurt, Germany. Fixed-price packages, photos the day after the event, a first video cut within 48 hours. 10 years, 400+ events.",
  "nav_label": "Main navigation", "nav_service": "Service", "nav_films": "Films", "nav_prices": "Prices", "nav_reviews": "Reviews", "nav_contact": "Contact",
  "imprint": "Legal notice (DE)", "privacy": "Privacy (DE)", "cookies": "Cookie settings",
  "btn_contact": "Contact", "btn_book": "Book a package", "play": "Play video", "stars": "5 out of 5 stars",
  "h1": "Event films in Frankfurt, booked without the hassle.",
  "kicker": "Your event film in 48 hours!",
  "sub": "Trade fairs – Conferences – Corporate events",
  "lead": "Guaranteed results within 48 hours. Easy to talk to, efficient on site, photo and video packages at fixed prices with clear deliverables. A team with years of experience in the Frankfurt Rhine-Main area. Chances are we have already filmed at your venue!",
  "lead2": "Solid craftsmanship instead of artistic attitude.",
  "track_h": "Our track record",
  "track_big": "10 years, 400+ events.",
  "track_p": "Officially listed service provider of Messe Frankfurt. Our clients include Commerzbank, Fresenius, Lufthansa, Webex, World Bank and GIZ. Our trailers for exhibitions of the Museum für Kommunikation run in cinemas. We also supply footage for TV.",
  "logos_label": "Clients",
  "service_h": "Our service",
  "service_intro": "Organising a trade fair? Hosting a conference or a team event? Something to celebrate?",
  "service_points": [
   "Events move fast, and nobody looks at pictures from two weeks ago. So you get your results quickly – <strong>photos by the day after the event at the latest, and a first video cut no more than 48 hours after the event</strong>.",
   "The size of the team depends on your project. Our equipment is compact – we don't block any aisles, <strong>stay unobtrusive and are quick to reach every highlight</strong>.",
   "<strong>We know almost every event venue in the region</strong> and have produced there before. For you that means: no need to send venue photos or arrange a site visit in advance.",
   "Our pricing is extremely simple – <strong>all we need to know is how long your event runs</strong>. From that we know how much we will produce and edit.",
   "Usage rights are just as simple – <strong>use the material however you like</strong>. You're welcome!"],
  "films_h": "Event films",
  "films_note": "Clicking a video loads it from Vimeo.",
  "value_h": "What you get out of it",
  "value_points": [
   "Capture the best moments of your event in photos and video and share them afterwards. Promote the next edition or give attendees something to remember – corporate events benefit when staff have content to share. That is <strong>free advertising and branding for your company</strong>.",
   "A boost on social media: photos and videos are <strong>ideal for pushing your event online</strong>. They attract attention, generate likes and shares and, if they are entertaining, may even bring new followers.",
   "Pictures and video capture the mood and atmosphere of your event. They show how much people enjoyed it and <strong>make others curious to be there next time</strong>.",
   "Documenting your event also has a very practical benefit: afterwards you can see what went well and what could be improved. Photos and videos tell you a lot about popular sessions, crowded or under-promoted activities, decoration and service – <strong>so your next event gets even better</strong>."],
  "gallery_h": "Impressions",
  "prices_h": "Our prices",
  "prices_intro": "Fixed packages for event videography. All that matters is how long your event runs.",
  "packages": [
   {"name": "Compact package", "price": "890", "price_raw": "890", "cal": "eventbegleitung-2h", "btn": "Book 2 hours",
    "desc": "A short event clip – for when you just want a few general impressions and the programme repeats.",
    "features": ["2 hours of filming", "Full HD quality", "Post-production", "No revision rounds", "Licensed music"]},
   {"name": "Half-day package", "price": "1,490", "price_raw": "1490", "cal": "eventbegleitung-4h", "btn": "Book 4 hours",
    "desc": "A typical evening event: a beautiful venue, a few statements, buffet and networking. We take care of everything.",
    "features": ["4 hours of filming", "4K quality", "Post-production", "2 revision rounds", "Licensed music"]},
   {"name": "Full-day package", "price": "1,990", "price_raw": "1990", "cal": "eventbegleitung-8h", "btn": "Book 8 hours",
    "desc": "Conference, town hall meeting, team event. Show your programme, your management and your guests.",
    "features": ["8 hours of filming", "4K quality", "Post-production", "3 revision rounds", "Licensed music"]}],
  "prices_note": "Add 40 photos to any package for an extra €400. All prices plus VAT.",
  "reviews_h": "What our clients say", "reviews_sub": "5.0 from 15 reviews on Google", "reviews_all": "See all reviews on Google",
  "closing_1": "We capture the best moments of your event – professional, uncomplicated, delivered within 48 hours.",
  "closing_q": "What's in it for you?",
  "closing_points": ["More reach &amp; interaction on social media.", "Memories you and your guests can share.", "Insights that make your next event even better."],
  "closing_2": "Content that works for you. Ready to make your event unforgettable?",
  "contact_h": "Book your event film.",
  "f_name": "Name", "f_email": "Email", "f_phone": "Phone", "f_msg": "Message", "f_send": "Send",
  "f_consent": 'I have read the <a href="HREF">privacy policy</a> (in German) and agree that my details are processed to answer my enquiry.',
  "f_done": "Thank you! Your message is on its way. We will get back to you quickly.",
 },
}

LEGAL = {
 "formular_mail": """<h2>6. Kontaktformular, Buchungsformular, E-Mail und Telefon</h2>
<p>Wenn Sie uns über ein Formular, per E-Mail oder telefonisch kontaktieren, verarbeiten wir Ihre Angaben (z. B. Name, Firma, E-Mail, Telefon, Eventdatum, Ort, gewähltes Paket, Nachricht) zur Bearbeitung der Anfrage oder Buchung. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn es um einen Auftrag geht, sonst Art. 6 Abs. 1 lit. f DSGVO. Die Formulare übergeben Ihre Angaben an Ihr E-Mail-Programm; die Nachricht erreicht uns als gewöhnliche E-Mail.</p>""",
 "formular_dienst": """<h2>6. Kontaktformular, Buchungsformular, E-Mail und Telefon</h2>
<p>Wenn Sie uns über ein Formular, per E-Mail oder telefonisch kontaktieren, verarbeiten wir Ihre Angaben (z. B. Name, Firma, E-Mail, Telefon, Eventdatum, Ort, gewähltes Paket, Nachricht) zur Bearbeitung der Anfrage oder Buchung. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn es um einen Auftrag geht, sonst Art. 6 Abs. 1 lit. f DSGVO.</p>
<p>Für den Versand der Formulare nutzen wir den Dienst Web3Forms (web3forms.com), betrieben von Web3Creative, einem in Kerala, Indien, registrierten Unternehmen. Beim Absenden werden Ihre Formularangaben und Ihre IP-Adresse verschlüsselt (HTTPS) an Web3Forms übertragen, dort auf Spam geprüft und als E-Mail an uns weitergeleitet. Web3Forms speichert die Einsendungen nach eigenen Angaben für einen begrenzten Zeitraum auf Servern eines Cloud-Anbieters; die Verarbeitung findet damit außerhalb der Europäischen Union statt. Web3Forms wird für uns als Auftragsverarbeiter tätig; die Vereinbarung zur Auftragsverarbeitung des Anbieters, die für Übermittlungen in Drittländer Standardvertragsklauseln der EU-Kommission vorsieht, finden Sie unter <a href="https://web3forms.com/dpa" target="_blank" rel="noopener">web3forms.com/dpa</a>. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Anfragen zu einem Auftrag) bzw. Art. 6 Abs. 1 lit. f DSGVO (unser Interesse an zuverlässiger Zustellung und Schutz vor Spam). Wenn Sie das nicht möchten, erreichen Sie uns jederzeit direkt per E-Mail oder Telefon.</p>
<p>Zum Schutz vor Spam enthalten die Formulare außerdem unsichtbare Prüffelder, und Ihr Browser merkt sich für eine Stunde die Zahl der gesendeten Anfragen (lokaler Speicher, keine Weitergabe an Dritte).</p>""",
 "impressum": """<h1>Impressum</h1>
<p>Angaben gemäß § 5 DDG</p>
<p data-nosnippet>Daniel Mayorov<br>Mayorov Media<br>Seehofstr. 35<br>60594 Frankfurt am Main<br>Deutschland</p>
<h2>Kontakt</h2>
<p>Telefon: {{PHONE}}<br>E-Mail: {{MAIL}}</p>
<h2>Umsatzsteuer-ID</h2>
<p>Umsatzsteuer-Identifikationsnummer gemäß § 27a Umsatzsteuergesetz: DE310074257</p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>Daniel Mayorov, Anschrift wie oben</p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>""",
 "datenschutz": """<h1>Datenschutzerklärung</h1>
<h2>1. Verantwortlicher</h2>
<p data-nosnippet>Daniel Mayorov, Mayorov Media, Seehofstr. 35, 60594 Frankfurt am Main, Deutschland. Telefon {{PHONE}}, E-Mail {{MAIL}}.</p>
<h2>2. Allgemeines</h2>
<p>Wir verarbeiten personenbezogene Daten nur, soweit das für den Betrieb dieser Website, die Beantwortung von Anfragen und die Durchführung von Aufträgen nötig ist. Die Daten werden gelöscht, sobald der Zweck entfällt und keine gesetzlichen Aufbewahrungspflichten bestehen. Die Übertragung dieser Website ist per SSL/TLS verschlüsselt.</p>
<h2>3. Hosting</h2>
<p>Diese Website wird bei GitHub Pages gehostet, einem Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf werden technisch notwendige Daten verarbeitet (IP-Adresse, Datum und Uhrzeit, Browser, Betriebssystem, aufgerufene Seite). Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren und stabilen Website). Übermittlungen in die USA stützen sich auf das EU-US Data Privacy Framework bzw. Standardvertragsklauseln. Schriften und Bilder liegen auf demselben Server; es werden dafür keine Verbindungen zu Dritten aufgebaut.</p>
<h2>4. Cookies und Einwilligung</h2>
<p>Für die Verwaltung Ihrer Einwilligung nutzen wir das Cookie-Consent-Werkzeug von FreePrivacyPolicy.com. Ohne Ihre Einwilligung werden nur technisch notwendige Cookies gesetzt. Ihre Auswahl können Sie jederzeit über den Link „Cookie-Einstellungen“ am Seitenende ändern. Rechtsgrundlage: § 25 Abs. 2 TDDDG und Art. 6 Abs. 1 lit. f DSGVO, für einwilligungspflichtige Dienste § 25 Abs. 1 TDDDG und Art. 6 Abs. 1 lit. a DSGVO.</p>
<h2>5. Google Analytics</h2>
<p>Nur mit Ihrer Einwilligung nutzen wir Google Analytics 4, einen Dienst der Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland, um die Nutzung dieser Website auszuwerten. Dabei können Cookies gesetzt und Nutzungsdaten (z. B. gekürzte IP-Adresse, besuchte Seiten, Gerät, ungefährer Standort) an Google übertragen werden, auch in die USA. Ausgewertet wird dabei auch, über welchen Weg Sie auf unsere Website gekommen sind, zum Beispiel über eine Suchmaschine oder über einen gekennzeichneten Link in einem unserer Beiträge in sozialen Netzwerken. Rechtsgrundlage ist Ihre Einwilligung nach Art. 6 Abs. 1 lit. a DSGVO und § 25 Abs. 1 TDDDG, die Sie jederzeit widerrufen können. Google ist unter dem EU-US Data Privacy Framework zertifiziert. Werbe-Tracking (z. B. Google Ads) setzen wir nicht ein.</p>
{{FORMULAR}}
<h2>7. Vimeo und YouTube</h2>
<p>Videos auf dieser Website stammen von Vimeo (Vimeo.com, Inc., USA). Ein Video wird erst geladen, wenn Sie es anklicken. Erst dann wird eine Verbindung zu Vimeo hergestellt und Ihre IP-Adresse übertragen; die Einbindung erfolgt mit der Einstellung „Do Not Track“. Rechtsgrundlage ist Ihre Einwilligung durch den Klick (Art. 6 Abs. 1 lit. a DSGVO).</p>
<p>Einzelne Videos stammen von YouTube (Google Ireland Limited, Irland). Auch sie werden erst geladen, wenn Sie sie anklicken; die Einbindung erfolgt im erweiterten Datenschutzmodus über youtube-nocookie.com. Erst mit dem Klick wird eine Verbindung zu YouTube hergestellt und Ihre IP-Adresse übertragen. Rechtsgrundlage ist Ihre Einwilligung durch den Klick (Art. 6 Abs. 1 lit. a DSGVO).</p>
<h2>8. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit sowie Widerspruch gegen die Verarbeitung (Art. 15–21 DSGVO). Eine erteilte Einwilligung können Sie jederzeit widerrufen. Sie können sich bei einer Datenschutz-Aufsichtsbehörde beschweren, z. B. beim Hessischen Beauftragten für Datenschutz und Informationsfreiheit.</p>
<p>Stand: Dezember 2026</p>""",
}

POSTS = [
 {"slug": "neue-website-jahreswechsel", "date": "2026-12-22", "date_h": "22.12.2026",
  "title": "Neue Website: Mayorov Media zum Jahreswechsel neu gestaltet",
  "teaser": "Pünktlich zu Weihnachten zeigt sich mayorovmedia.com in neuem Design. Was neu ist, was gleich bleibt und wo Sie was finden.",
  "image": "neue-website-rechner-handy.jpg", "image_alt": "Die neue Startseite von Mayorov Media auf dem Rechner und auf dem Handy: Kameramann im Gegenlicht, daneben der Satz „Unkompliziert Eventfilme buchen.“",
  "html": """<p>Zum Jahresende hat Mayorov Media ein neues Gesicht bekommen. Unsere Website ist in neuem Design online: dunkler, ruhiger und mit deutlich mehr Platz für Bilder und Filme. Wer uns kennt, findet alles Gewohnte wieder, nur übersichtlicher. Wer uns noch nicht kennt, sieht in wenigen Sekunden, wie wir arbeiten.</p>
<h2>Was sich am Auftritt geändert hat</h2>
<p>Ganz oben steht jetzt ein Kameramann im Gegenlicht statt langer Texte. Die Seite arbeitet mit einem klaren Markenrot und einer neuen, kräftigen Titelschrift. Statt vieler Kästen gliedern breite helle und dunkle Bänder die Startseite, sodass Fotos und Filme mehr Raum bekommen.</p>
<p>Besonders viel Arbeit steckt in der Handy-Ansicht. Viele Veranstalter schauen sich einen Dienstleister zuerst unterwegs an. Menü, Paketauswahl und der Knopf zum Buchen sind deshalb auf dem Handy genauso gut erreichbar wie am Rechner. Die englischen und spanischen Leistungsseiten haben wir auf denselben Stand gebracht wie die deutschen.</p>
<h2>Die Kernaussagen auf einen Blick</h2>
<p>An unserem Angebot hat sich nichts geändert. Es steht jetzt nur dort, wo man zuerst hinschaut:</p>
<ul><li><strong>Schnelle Lieferung:</strong> Fotos spätestens am Folgetag der Veranstaltung, ein erster Videoschnitt nach höchstens 48 Stunden.</li><li><strong>Festpreis nach Eventdauer:</strong> drei Pakete mit 2, 4 oder 8 Stunden Dreh. Postproduktion und lizenzierte Musik sind immer enthalten.</li><li><strong>Nutzungsrechte inklusive:</strong> Sie setzen Fotos und Film so ein, wie Sie möchten.</li><li><strong>Ortskenntnis:</strong> In fast jeder Eventlocation im Rhein-Main-Gebiet haben wir schon produziert. Fotos der Location oder eine Vorab-Besichtigung brauchen wir deshalb in der Regel nicht.</li></ul>
<figure><img src="{{ROOT}}assets/img/gallery/neue-website-preise.jpg" alt="Ausschnitt der neuen Website: drei Pakete Kompakt, Halbtag und Ganztag nebeneinander mit Leistungen und Buchen-Knöpfen" loading="lazy" width="1200" height="916"><figcaption>Die drei Pakete stehen nebeneinander, die Leistungen jeweils auf gleicher Höhe.</figcaption></figure>
<h2>Neu: Filme, die sich schon vor dem Klick bewegen</h2>
<p>Unter „Eventfilme“ zeigen die Kacheln jetzt kurze Vorschau-Clips. So sehen Sie schon vor dem Abspielen, welche Stimmung ein Film hat, ob Sommerfest, Hoteleröffnung oder Firmenfeier. Auf dem Rechner starten die Clips, wenn Sie mit der Maus darüberfahren. Den ganzen Film lädt die Seite erst, wenn Sie ihn anklicken.</p>
<figure><img src="{{ROOT}}assets/img/gallery/neue-website-eventfilme.jpg" alt="Ausschnitt der neuen Website: Raster mit Eventfilmen, ein großer Film links, zwei kleinere rechts" loading="lazy" width="1200" height="650"><figcaption>Der Bereich „Eventfilme“ auf der neuen Startseite.</figcaption></figure>
<h2>Hinter die Kulissen schauen</h2>
<p>Im Abschnitt <a href="{{ROOT}}#team">„So arbeiten wir“</a> sehen Sie Fotos und kurze Filme vom Set: Interview-Dreh mit Kontrollmonitor, Teamfotos und Making-of-Clips. Dazu kommen vier kurze Clips aus der Postproduktion, die zeigen, was nach dem Dreh am Schnittplatz passiert. Wie ein kompletter Eventtag bei uns abläuft, lesen Sie auf der Seite <a href="{{ROOT}}einblicke/eventtag-hinter-den-kulissen/">„Eventtag hinter den Kulissen“</a>.</p>
<h2>Was unsere Kunden sagen</h2>
<p>Die Google-Note steht jetzt schon ganz oben auf der Startseite: 5,0 Sterne aus 15 Bewertungen. Weiter unten lesen Sie einige Bewertungen im Wortlaut. Dafür bedanken wir uns herzlich bei allen, die sich die Zeit genommen haben. Wenn Sie schon mit uns gearbeitet haben und noch keine Bewertung abgegeben haben, freuen wir uns über ein paar Zeilen auf Google.</p>
<h2>Schauen Sie vorbei</h2>
<p>Am besten wirkt die neue Seite live, auf dem Rechner und auf dem Handy. Starten Sie auf der <a href="{{ROOT}}">Startseite</a>, sehen Sie sich die <a href="{{ROOT}}#preise">Pakete</a> an oder planen Sie direkt Ihr nächstes Event über die <a href="{{ROOT}}buchen/">Buchungsseite</a>. Wir wünschen Ihnen schöne Feiertage und einen guten Start ins neue Jahr.</p>"""},
 {"slug": "interview-licht-seitlich", "date": "2026-12-18", "date_h": "18.12.2026",
  "title": "Interview-Licht: Warum wir selten frontal beleuchten",
  "teaser": "Licht schräg von vorn statt direkt ins Gesicht: wie wir Interviews ausleuchten und was Sie bei der Raumwahl beachten können.",
  "image": "interview-licht-kontrollmonitor.jpg", "image_alt": "Kontrollmonitor an der Kamera zeigt ein Sitzinterview mit seitlichem Licht, im Hintergrund ein gerahmtes Porträt an einer Holzwand",
  "html": """<p>Eine Lampe neben die Kamera stellen, einschalten, fertig: So lässt sich ein Gesicht hell machen. Gut sieht es selten aus. Licht, das genau aus der Richtung der Kamera kommt, nimmt dem Gesicht die Form. In einem Interview, in dem das Gesicht oft minutenlang das Hauptmotiv ist, fällt das besonders auf. Deshalb kommt unser wichtigstes Licht fast immer schräg von vorn.</p>
<h2>Was frontales Licht mit einem Gesicht macht</h2>
<p>Räumlich wirkt ein Gesicht durch den Übergang von hell zu dunkel: an der Nase, an den Wangen, am Kinn. Kommt das Licht frontal, verschwinden diese Übergänge, und das Bild wirkt flach, ähnlich wie bei einem Foto mit direktem Blitz. Dazu kommen praktische Nachteile: Die Person schaut in die Richtung der Lampe und blinzelt eher, in Brillengläsern spiegelt sich die Leuchte leichter, und ein Schatten kann direkt auf die Wand dahinter fallen.</p>
<h2>Unser Aufbau: drei Lichter mit klaren Aufgaben</h2>
<p>Für ein Sitzinterview arbeiten wir im Standard mit drei Lichtern:</p>
<ul><li><strong>Das Hauptlicht</strong> kommt weich und schräg von vorn. Es formt das Gesicht.</li><li><strong>Die Aufhellung</strong> ist deutlich schwächer. Sie sorgt dafür, dass die Schattenseite nicht zuläuft.</li><li><strong>Das Kantenlicht</strong> kommt von hinten. Es trennt Haare und Schultern vom Hintergrund.</li></ul>
<p>Weich wird Licht, wenn die leuchtende Fläche groß ist, zum Beispiel durch einen Diffusor oder hellen Stoff vor der Lampe. Die Person sitzt außerdem zwei bis drei Meter vor dem Hintergrund, damit dieser in der Unschärfe liegt. Eine Skizze des ganzen Aufbaus mit zwei Kameras finden Sie im Ratgeber <a href="{{ROOT}}ratgeber/interview-video-unternehmen/">„Interview-Video fürs Unternehmen“</a>.</p>
<figure><img src="{{ROOT}}assets/img/gallery/interview-licht-softbox-kamera.jpg" alt="Kameramann filmt eine Frau am Flipchart, hinter ihm leuchtet eine große runde Softbox" loading="lazy" width="1200" height="800"><figcaption>Dreh des Recruitingfilms für Geiger: Die große Softbox hinter der Kamera sorgt für weiches Licht.</figcaption></figure>
<h2>Wie dunkel darf die Schattenseite sein?</h2>
<p>Das hängt davon ab, was der Film erzählen soll. Für ein Recruitingvideo passt meist ein helles, freundliches Bild mit wenig Schatten. Ein ruhiges Gespräch über ein ernstes oder historisches Thema verträgt mehr Kontrast.</p>
<p>Das Titelbild zeigt so einen Fall: ein Sitzinterview für einen Wissenschaftsfilm über Paul Ehrlich. Wir haben es bewusst dunkler gestaltet, mit seitlichem Licht und dem Porträt an der Wand als Bezug zum Thema. Wie der Dreh ablief, lesen Sie im <a href="{{ROOT}}projekte/interviewfilm-frankfurt-mainufer/">Fallbeispiel „Interviewfilm am Mainufer“</a>.</p>
<h2>Wenn kein Platz für Stative ist</h2>
<p>Nicht jede Szene lässt sich ausleuchten wie ein Sitzinterview. Wenn sich Menschen bewegen oder der Raum eng ist, stehen Lichtstative schnell im Weg oder im Bild. Dann hilft eine leichte LED-Röhre, die jemand aus dem Team in der Hand hält. Sie lässt sich mitführen und kommt trotzdem von der Seite oder von oben statt aus der Kamerarichtung.</p>
<figure><img src="{{ROOT}}assets/img/gallery/interview-licht-led-roehre.jpg" alt="Teammitglied hält eine LED-Röhre über Kopf, im Hintergrund zwei Klinikmitarbeitende im Gespräch, rechts eine Kamera auf dem Gimbal" loading="lazy" width="1200" height="800"><figcaption>Dreh in einer Klinik: Die LED-Röhre wird von Hand geführt, die Kamera läuft auf dem Gimbal.</figcaption></figure>
<h2>Was Sie bei der Raumwahl beachten können</h2>
<p>Um das Licht kümmern wir uns. Mit dem passenden Raum machen Sie es aber allen leichter:</p>
<ul><li><strong>Tiefe vor Größe:</strong> Wichtig ist, dass die Person nicht direkt vor der Wand sitzen muss.</li><li><strong>Fenster zur Seite:</strong> Ein Fenster im Rücken macht das Gesicht dunkel, ein seitliches Fenster kann als Lichtquelle helfen.</li><li><strong>Jalousien oder Vorhänge:</strong> Wechseln draußen Sonne und Wolken, verändert sich sonst das Bild mitten im Satz.</li><li><strong>Deckenlicht schaltbar:</strong> Licht von oben wirft Schatten unter die Augen. Gut, wenn man es ausschalten kann.</li><li><strong>Zeit für den Aufbau:</strong> Das Licht sollte stehen, bevor Ihre Gesprächspartner den Raum betreten.</li></ul>
<p>Der letzte Punkt hilft auch den Menschen vor der Kamera: Wer in einen fertigen Aufbau kommt, kann sich auf das Gespräch konzentrieren.</p>
<h2>Kurz gesagt</h2>
<p>Gutes Interview-Licht fällt nicht auf. Man sieht nur ein Gesicht, dem man gern zuhört. Mehr über Imagefilme, Recruitingvideos und Interviewfilme lesen Sie auf der Seite <a href="{{ROOT}}imagefilm-frankfurt/">Imagefilm Frankfurt</a>. Die Pakete mit festen Preisen finden Sie <a href="{{ROOT}}#preise">auf der Startseite</a>.</p>"""},
 {"slug": "gimbal-stativ-handkamera", "date": "2026-12-15", "date_h": "15.12.2026",
  "title": "Gimbal, Stativ, Handkamera: Welches Werkzeug wofür?",
  "teaser": "Stativ für Reden, Handkamera fürs Gedränge, Gimbal für Bewegung: Wann wir bei Events in Frankfurt welches Werkzeug einsetzen und warum.",
  "image": "kamera-handkamera-eroeffnung.jpg", "image_alt": "Kamera aus der Hand mit ausgeklapptem Monitor bei einer Ausstellungseröffnung",
  "html": """<p>Wie ruhig oder lebendig ein Eventfilm wirkt, entscheidet sich nicht erst im Schnitt. Es entscheidet sich schon bei der Frage, worauf die Kamera steht – oder ob sie überhaupt steht. Stativ, Handkamera und Gimbal sind keine Geschmacksfrage, sondern Werkzeuge für unterschiedliche Situationen. Hier erklären wir, wann wir welches einsetzen.</p>
<h2>Das Stativ: wenn jedes Wort zählt</h2>
<p>Sobald jemand spricht – eine Keynote, ein Grußwort, ein Interview –, steht die Kamera bei uns auf dem Stativ. Der Grund ist einfach: Ein ruhiges Bild sehen Zuschauer auch über viele Minuten gern an, ein wackelndes nicht. Auf dem Stativ können wir mit langer Brennweite nah an den Redner heran, ohne ihm auf der Bühne im Weg zu stehen, und Schwenks bleiben weich.</p>
<figure><img src="{{ROOT}}assets/img/gallery/kamera-stativ-konferenz-saalrand.jpg" alt="Kameramann mit Kamera auf Stativ am Rand eines Konferenzsaals, im Vordergrund ein Regiemonitor" loading="lazy" width="1200" height="800"><figcaption>Medizin-Gipfel: Kamera auf dem Stativ am Saalrand, im Vordergrund der Regiemonitor.</figcaption></figure>
<p>Bei Konferenzen planen wir die Stativpositionen deshalb vorab mit der Saaltechnik: eine Kamera für die Gesamtansicht von hinten, eine Position mit Blick aufs Rednerpult. Wie ein solcher Aufbau mit mehreren Kameras aussieht, zeigt unser <a href="{{ROOT}}projekte/konferenz-aufzeichnung-medizin-gipfel/">Fallbeispiel „Medizin-Gipfel mit drei Kameras“</a>.</p>
<p>Auch bei ruhigen Motiven arbeiten wir gern vom Stativ: Exponate, Räume, Details. Ein langsamer Schwenk über eine Ausstellungswand wirkt nur dann hochwertig, wenn er gleichmäßig ist.</p>
<figure><img src="{{ROOT}}assets/img/gallery/kamera-stativ-ausstellung.jpg" alt="Kamera auf Stativ vor Ausstellungswänden in einem Museum" loading="lazy" width="1200" height="800"><figcaption>Vor der Eröffnung: Raumaufnahmen in der Ausstellung, solange noch keine Gäste da sind.</figcaption></figure>
<h2>Die Handkamera: mitten im Geschehen</h2>
<p>Wenn sich die Gäste bewegen, bewegen wir uns mit. Beim Empfang, im Foyer, beim Rundgang ist ein Stativ eher Hindernis als Hilfe: Es braucht Platz, und bis es steht, ist der Moment vorbei. Mit einer kompakten Kamera in der Hand kommen wir durch Menschengruppen, wechseln schnell die Perspektive und fangen Begegnungen ein, die nicht wiederkommen.</p>
<p>Eine Handkamera darf leicht atmen – das gibt dem Bild Nähe und Lebendigkeit. Wichtig ist, dass es Absicht ist und nicht Zufall: ruhige Hände, kurze Einstellungen, eher kurze Brennweite. Bei Ausstellungseröffnungen, Empfängen und Firmenfeiern kommt sie deshalb oft zum Einsatz. Ein Beispiel ist die <a href="{{ROOT}}projekte/ausstellungseroeffnung-museum-frankfurt/">Ausstellungseröffnung im Museum</a>.</p>
<h2>Der Gimbal: Bewegung ohne Wackeln</h2>
<p>Ein Gimbal stabilisiert die Kamera elektronisch. Damit sind fließende Fahrten möglich: durch eine Halle gehen, eine Person begleiten, um ein Objekt herum. Für Image- und Recruitingfilme ist das ideal, etwa wenn wir Arbeitsplätze zeigen. Beim <a href="{{ROOT}}projekte/recruitingfilm-geiger/">Recruitingfilm für Geiger</a> haben wir den Gimbal zum Beispiel am Fuhrpark eingesetzt.</p>
<p>Auf Events setzen wir ihn gezielt ein, nicht dauerhaft. Er braucht etwas Vorbereitung, und in vollen Räumen ist eine lange Fahrt selten möglich. Schon eine einzelne Gimbal-Fahrt, etwa beim Gang in den Saal oder über die Gäste hinweg, kann dem Film Tempo geben.</p>
<h2>Die Mischung macht den Film</h2>
<p>Ein guter Eventfilm lebt vom Wechsel: ruhige Stativbilder für Inhalte, Handkamera für Atmosphäre, einzelne Fahrten für Übergänge. Welches Werkzeug wann zum Einsatz kommt, entscheiden wir nach Ablauf und Situation vor Ort. Für Sie als Veranstalter heißt das: Sie müssen sich darum nicht kümmern. Hilfreich ist nur ein Ablaufplan, damit wir wissen, wann gesprochen und wann gefeiert wird.</p>
<p>Mehr dazu, wie wir Events in Frankfurt und Rhein-Main filmen, lesen Sie auf der Seite <a href="{{ROOT}}eventfilm-frankfurt/">Eventfilm Frankfurt</a>. Die Pakete mit festen Preisen finden Sie <a href="{{ROOT}}#preise">auf der Startseite</a>, buchen können Sie direkt <a href="{{ROOT}}buchen/">online</a>.</p>"""},
 {"slug": "how-we-work-postproduktion", "date": "2026-12-08", "date_h": "08.12.2026",
  "title": "How we work: Vier Handgriffe aus unserer Postproduktion",
  "teaser": "Lichtakzente, Schärfe, Übergänge, Logos: Vier kurze Clips zeigen, was nach dem Dreh am Schnittplatz mit Ihrem Eventfilm passiert.",
  "image": "how-we-work-postproduktion.jpg", "image_alt": "Standbild aus dem Clip „How we work: Light ’em up!“",
  "html": """<p>Ein Eventfilm entsteht nur zur Hälfte am Drehtag. Die andere Hälfte passiert danach am Schnittplatz. Was dort geschieht, sieht der Kunde normalerweise nicht. Deshalb haben wir vier kurze Clips gemacht, jeder unter 40 Sekunden lang.</p>
<p class="note left">Ein Klick auf ein Video lädt es von Vimeo.</p>
<div class="vgrid four">{{SQ:793651980}}{{SQ:793651930}}{{SQ:793652229}}{{SQ:793652156}}</div>
<h2>1. Light ’em up! – Lichtakzente setzen</h2>
<p>Mit Effekten arbeiten, Lichtakzente setzen. Heben Sie hervor, was wichtig ist.</p>
<h2>2. Focus Fix – Schärfe korrigieren</h2>
<p>Bei Interviews im laufenden Betrieb sitzt die Schärfe nicht in jeder Sekunde perfekt. Der Clip zeigt, wie wir das im Schnitt nachführen.</p>
<h2>3. Transitions – Übergänge</h2>
<p>Übergänge geben einem Eventfilm Tempo. Gut gemacht fallen sie nicht auf, sondern tragen von einer Szene in die nächste.</p>
<h2>4. Logo clean up – Logos bereinigen</h2>
<p>Manchmal ist im Bild ein Logo zu sehen, das dort nicht hingehört. Der Clip zeigt, wie wir solche Stellen bereinigen.</p>
<h2>Was das für Ihren Film bedeutet</h2>
<p>Diese Arbeit steckt in jedem unserer <a href="{{ROOT}}#preise">Pakete</a>: Die Postproduktion ist immer inklusive, der erste Schnitt kommt innerhalb von 48 Stunden. Wie ein Drehtag davor abläuft, lesen Sie unter <a href="{{ROOT}}einblicke/eventtag-hinter-den-kulissen/">So läuft ein Eventtag bei uns</a>.</p>"""},
 {"slug": "eventfilm-in-48-stunden-ablauf", "date": "2026-12-07", "date_h": "07.12.2026",
  "title": "Eventfilm in 48 Stunden: So läuft die Zusammenarbeit ab",
  "teaser": "Von der Buchung bis zum fertigen Film: Was Sie vor, während und nach Ihrem Event in Frankfurt von uns erwarten können.",
  "image": "konferenz-uebersetzerkabine.jpg", "image_alt": "Eventfotografie bei einer Konferenz in Frankfurt",
  "html": """<p>Bei Events jagt heute das eine das nächste. Bilder, die erst zwei Wochen später kommen, schaut sich niemand mehr an. Deshalb ist unser Ablauf auf Tempo gebaut: Fotos spätestens am Folgetag der Veranstaltung, ein erster Videoschnitt nach höchstens 48 Stunden. So läuft das in der Praxis.</p>
<h2>1. Buchung: Es zählt nur die Dauer</h2>
<p>Für ein Angebot brauchen wir kein langes Briefing. Entscheidend ist, wie lange Ihr Event dauert. Daraus leiten wir ab, wie viel wir drehen und nachbearbeiten. Es gibt drei feste Pakete: 2 Stunden (890 €), 4 Stunden (1.490 €) und 8 Stunden (1.990 €), jeweils zuzüglich MwSt. Zu jedem Paket können Sie 40 Fotos für 400 € dazubuchen. Ihr Paket buchen Sie direkt <a href="{{ROOT}}buchen/">online</a> oder Sie schreiben uns kurz über das <a href="{{ROOT}}#kontakt">Kontaktformular</a>.</p>
<h2>2. Vor dem Event: keine Besichtigung nötig</h2>
<p>Wir kennen fast jede Eventlocation im Rhein-Main-Gebiet und haben dort schon produziert. Sie müssen uns deshalb keine Fotos der Location schicken und keine Vorab-Besichtigung organisieren. Hilfreich sind nur der Ablaufplan und ein Hinweis, welche Programmpunkte oder Personen auf keinen Fall fehlen dürfen.</p>
<h2>3. Am Eventtag: kleines Team, kompaktes Equipment</h2>
<p>Wie groß das Team ist, richtet sich nach Ihrem Projekt. Das Equipment ist kompakt. Dadurch versperren wir keine Wege, bleiben unauffällig und sind schnell bei jedem Highlight.</p>
<h2>4. Nach dem Event: Fotos am Tag danach, Film nach 48 Stunden</h2>
<p>Die Fotos bekommen Sie spätestens am Tag nach dem Event. Den ersten Videoschnitt liefern wir innerhalb von 48 Stunden. Je nach Paket sind zwei oder drei Korrekturrunden enthalten, die Musik ist lizenziert.</p>
<h2>5. Nutzung: ohne Einschränkungen</h2>
<p>Bei den Nutzungsrechten gibt es nichts zu verhandeln. Sie können Fotos und Film so einsetzen, wie Sie möchten: auf Social Media, auf der Website, intern oder für die Bewerbung der nächsten Veranstaltung.</p>
<h2>Kurz gesagt</h2>
<ul><li>Festpreis nach Eventdauer</li><li>Keine Vorab-Besichtigung</li><li>Fotos am Tag nach dem Event, Videoschnitt nach 48 Stunden</li><li>Freie Nutzung aller Inhalte</li></ul>
<p><a class="btn" href="{{ROOT}}#preise">Pakete ansehen</a></p>"""},
]

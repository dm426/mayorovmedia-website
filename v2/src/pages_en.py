# -*- coding: utf-8 -*-
"""Englische Fassung der Leistungsseiten, Fallbeispiele und Ratgeber.

Schlüssel ist immer der deutsche Pfad aus pages.py. Kurzformen, die build.py auflöst:
  {{P:/deutscher/pfad/}}   Link auf die Seite in dieser Sprache
  {{FIG:datei|Bildtext}}   Bild mit Unterschrift (Maße kommen aus der deutschen Seite)
  {{VID:nummer}}           Videokachel
  {{RATING}}               Zeile mit den Google-Bewertungen
  {{Q:name}}               Kundenstimme aus QUOTES
"""

SLUGS = {
    "/eventfilm-frankfurt/": "/en/event-video-frankfurt/",
    "/konferenz-video-frankfurt/": "/en/conference-video-frankfurt/",
    "/eventfotograf-frankfurt/": "/en/event-photographer-frankfurt/",
    "/imagefilm-frankfurt/": "/en/corporate-video-frankfurt/",
    "/projekte/konferenz-aufzeichnung-medizin-gipfel/": "/en/projects/conference-recording-medical-summit/",
    "/projekte/videodreh-klinik-op/": "/en/projects/hospital-video-shoot/",
    "/projekte/recruitingfilm-geiger/": "/en/projects/recruiting-video-geiger/",
    "/projekte/interviewfilm-frankfurt-mainufer/": "/en/projects/interview-film-frankfurt/",
    "/projekte/ausstellungseroeffnung-museum-frankfurt/": "/en/projects/exhibition-opening-museum-frankfurt/",
    "/einblicke/eventtag-hinter-den-kulissen/": "/en/insights/event-day-behind-the-scenes/",
    "/projekte/eventfilm-same-day-edit-frankfurt/": "/en/projects/same-day-edit-event-video-frankfurt/",
    "/ratgeber/interview-video-unternehmen/": "/en/guides/corporate-interview-video/",
    "/ratgeber/konferenz-filmen-checkliste/": "/en/guides/filming-a-conference-checklist/",
    "/ratgeber/eventvideo-verwendungen/": "/en/guides/event-video-uses/",
    "/ratgeber/eventfilm-kosten/": "/en/guides/event-video-cost/",
    "/projekte/": "/en/projects/",
    "/ratgeber/": "/en/guides/",
}

UI = {
    "home": "Home", "projects": "Projects", "guides": "Guides", "more": "Read more", "faq": "FAQ",
    "vimeo_note": "Clicking a video loads it from Vimeo.", "play": "Play video", "book_btn": "Check availability",
    "rating": "<strong>Google: 5.0 out of 5 stars from 15 reviews</strong> (as of 18 December 2026) · Facebook: 5.0 from 7 reviews",
    "case": "Case study", "guide": "Guide",
    "projects_title": "Projects: Event & Corporate Video Frankfurt | Mayorov Media",
    "projects_intro": "Case studies from our work in Frankfurt and the Rhine-Main region: conference recording, recruiting video, interview film and same-day event video.",
    "guides_title": "Event Video Guides: Cost, Process, Checklists | Mayorov Media",
    "guides_intro": "Answers to the questions organisers and companies have before a shoot: cost, process and checklists.",
    "author": ("<aside class=\"author\"><strong>About the author:</strong> Daniel Mayorov is the founder of Mayorov Media in Frankfurt and films "
               "conferences, corporate events, corporate videos and TV reports, among others for the German public broadcaster Hessischer Rundfunk "
               "(documentary series “Mittendrin – Flughafen Frankfurt”). He teaches video at the Deutsche Akademie für Change &amp; Kommunikation (DEACK) "
               "and works in Frankfurt with partners such as business photographer Jens Braune.</aside>"),
    "cta": {
        "event": ("Planning a conference or corporate event in Frankfurt or the Rhine-Main region?",
                  "Send us a non-binding request with the date and programme – we check availability and send you a quote. Packages from {{PRICE:2h}} plus VAT (2 hours of filming) · first video cut within 48 hours after the event · photos on request.",
                  "Check availability", "@book", "Request a quote"),
        "firma": ("Want to show your company with the people who really work there?",
                  "We plan the shooting day with you so that your business keeps running. Tell us briefly what you have in mind.",
                  "Tell us about your project", "#kontakt", ""),
    },
}

QUOTES = {
    "vladimir": ("In our experience, Mayorov Media is very professional and delivers top quality. Highly recommended.", "Vladimir D., Google review (translated from German)"),
    "nikita": ("I have worked with Mayorov Media several times and am very satisfied. Exciting projects, creative execution, reliable communication – always a pleasure!", "Nikita V., Google review (translated from German)"),
    "yuliya": ("Very professional with great results! An individual approach and imaginative solutions!", "Yuliya M., Google review (translated from German)"),
    "karina": ("Really great photographs, quick delivery and communication!", "Karina S. (KI Park e.V.), Google review (original in English)"),
    "niclas": ("Working with Daniel Mayorov and his team went extremely well. I have produced recruiting videos with Mayorov Media several times for companies all over Germany. The productions were always well planned and professionally carried out.", "Niclas B., Google review (translated from German)"),
    "anja": ("Daniel Mayorov looked after my videos really well from start to finish! From the shoot to smaller jobs such as editing and sound – great!", "Anja H., Google review (translated from German)"),
}

FILMS = {
    "885716472": "Event video: CVENT at Spark, Frankfurt",
    "1053796329": "Corporate event: Gauditours summer party, Frankfurt",
    "1010291924": "Event video: CommerzReal hotel opening",
    "987127540": "Event video: Brand USA at Gaia Lounge, Frankfurt",
    "850891077": "Event video showreel – Mayorov Media Frankfurt",
    "1095708301": "Conference video: SER Summit 2025, Frankfurt",
    "866799621": "Same-day event video: Investment Management Exhibition 2023, Frankfurt",
    "915282007": "Congress video: ESCRS Congress, Frankfurt",
    "893516099": "Conference video: GITC – Gulf Investment and Technology Conference 2023",
    "774902431": "Conference video: Commerzbank Innovation Summit",
    "1163336941": "Conference video with interviews: Eigenkapitalforum",
    "846428069": "Behind the scenes: event photography",
    "954359975": "Recruiting video: Geiger – training and careers (16:9)",
    "1064687077": "Recruiting video: nursing staff – Rheumazentrum RLP",
    "937465825": "Corporate video: Capcora",
    "769673585": "Corporate video: GEW – German Education Union",
    "769671330": "Recruiting video: Thinkport GmbH",
    "954360110": "Vertical recruiting video: Geiger – warehouse logistics (9:16)",
    "1019813680": "Corporate event: Geiger Wiesn",
    "490733983": "Science film: Magic Targets for Paul Ehrlich’s Magic Bullets – fbb biomed (Frankfurt part)",
    "777942527": "Exhibition teaser: “STREIT” – Museum für Kommunikation Frankfurt",
    "480902768": "Exhibition trailer: Museum für Kommunikation Frankfurt",
    "751280973": "Event video: Investment Management Exhibition 2022, Frankfurt",
    "891442064": "TV documentary: Mittendrin – Frankfurt Airport, aircraft painters (Hessischer Rundfunk)",
    "790785844": "Behind the scenes: how a show is made (short version)",
    "783682791": "Behind the scenes: how a show is made",
    "718310627": "Event video: cup final at Carl-Benz-Stadion, Mannheim",
}

PAGES = {}

PAGES["/eventfilm-frankfurt/"] = {
    "kicker": "Service", "h1": "Event Video Frankfurt",
    "title": "Event Video Frankfurt – First Video Cut in 48 h | Mayorov Media",
    "desc": "Event videos for conferences, corporate events and celebrations in Frankfurt and Rhine-Main. Fixed packages from {{PRICE:2h}} plus VAT, first video cut within 48 hours after the event.",
    "faq": [],
    "html": r"""<p class="intro">Are you planning an event in Frankfurt or the Rhine-Main region and want a film afterwards that shows what it was like? We film conferences, company parties, anniversaries and evening events and deliver the first video cut within 48 hours after the event – at a fixed price.</p>
<h2>What you get out of it</h2>
<ul><li><strong>Fast:</strong> First video cut within 48 hours after the event, while people are still talking about it. An edit on the same day is possible on request – please ask us early.</li><li><strong>Predictable:</strong> Three packages with a fixed price based on filming time instead of timesheets.</li><li><strong>Based in Frankfurt:</strong> We are close by and know many event venues in the region from previous productions.</li></ul>
<h2>What we film</h2>
<ul><li>Speeches, keynotes and programme items</li><li>Atmosphere, guests and networking</li><li>Short interviews with guests, speakers or management (on request)</li><li>Details: venue, branding, catering, sponsors</li><li>Sports events, for example a cup final in the stadium</li></ul>
<h2>How it works</h2>
<ul><li><strong>1. Non-binding request:</strong> Your request is non-binding: we check availability and send you a quote; the order is only placed once you confirm the quote.</li><li><strong>2. Short briefing call:</strong> goal, schedule, key people.</li><li><strong>3. Event day:</strong> We arrive before the guests and film unobtrusively.</li><li><strong>4. First video cut within 48 hours after the event:</strong> as a link to watch.</li><li><strong>5. Fine-tuning:</strong> revision rounds depending on the package, then the agreed formats (vertical for social media on request).</li></ul>
<h2>Packages</h2>
<p>Packages from {{PRICE:2h}} (2 hours of filming) to {{PRICE:8h}} (8 hours of filming), all prices plus VAT. If your event runs longer, additional hours are available on request. All details and sample calculations are in our <a href="{{P:/ratgeber/eventfilm-kosten/}}">guide “How much does an event video cost?”</a> and on our <a href="{{ROOT}}en/prices/">prices page</a>.</p>
<h3>Reference videos</h3>
<div class="vgrid">{{VID:885716472}}{{VID:1053796329}}{{VID:1010291924}}{{VID:987127540}}{{VID:718310627}}{{VID:850891077}}</div>
<p>On request it can be even faster: at the Investment Management Exhibition 2023 in Frankfurt the film was finished on the same day – see the <a href="{{P:/projekte/eventfilm-same-day-edit-frankfurt/}}">case study “Same-day event video”</a>.</p>
<p>{{RATING}}</p>
{{Q:vladimir}}
{{Q:nikita}}
""",
}

PAGES["/konferenz-video-frankfurt/"] = {
    "kicker": "Service", "h1": "Conference Filming & Recording",
    "title": "Conference Filming & Recording Frankfurt | Mayorov Media",
    "desc": "Filming conferences in Frankfurt: highlight video at package prices; complete recordings of talks with several cameras, slides in the picture and sound from the venue desk on individual quote.",
    "faq": [["Do we need several cameras?", "One is often enough for a highlight video. For complete talks, two to three cameras and slides directly in the picture are much better."],
            ["What do you need from our venue technicians?", "A fixed position for the wide shot, a slide output (HDMI or SDI) and an audio signal from the venue desk."],
            ["What if a speaker does not want to be filmed?", "Then we stop recording for that item or show only the slides."]],
    "html": r"""<p class="intro">Talks, panels and keynotes are the capital of a conference – if they are recorded well. Depending on the goal, we work with one camera for the highlight video or with up to three cameras, live vision mixing and slides straight from the presentation computer for a complete recording; the sound comes from the venue desk. The result is talk videos you can publish without lengthy post-production.</p>
<h2>What you get out of it</h2>
<ul><li><strong>Readable slides:</strong> straight from the presentation computer instead of filmed off the screen.</li><li><strong>Clean sound:</strong> from the venue desk, not from the room.</li><li><strong>Reusable:</strong> one shooting day can produce complete talks, a highlight video and speaker clips – we define what you need in the quote.</li></ul>
<h2>What we record</h2>
<ul><li>Keynotes and talks with slides</li><li>Panels and discussions with several people</li><li>Questions from the audience</li><li>Short interviews with speakers on the sidelines of the conference (on request)</li><li>Highlight video and speaker clips for LinkedIn</li></ul>
<h2>How it works</h2>
<ul><li><strong>1. Briefing call:</strong> programme, goal, venue technology (checklist in our <a href="{{P:/ratgeber/konferenz-filmen-checkliste/}}">guide “Filming a conference: checklist”</a>).</li><li><strong>2. Coordination with the venue technicians:</strong> camera positions, slide output, audio signal.</li><li><strong>3. Conference day:</strong> set-up before the programme starts, filming – with live vision mixing for complete recordings.</li><li><strong>4. Delivery:</strong> first video cut of the highlight video within 48 hours after the event; the delivery time for complete recordings of talks is set out in the quote.</li></ul>
<h2>Packages</h2>
<p><strong>Highlight video of your conference:</strong> with our event packages – 2, 4 or 8 hours of filming from {{PRICE:2h}} plus VAT; for a full conference day, for example, the full-day package for {{PRICE:8h}}. <strong>Complete recording of all talks, individual talks, several cameras with live vision mixing, parallel stages or livestream:</strong> individual quote. Details in our <a href="{{P:/ratgeber/eventfilm-kosten/}}">guide “How much does an event video cost?”</a>.</p>
<h3>Reference videos</h3>
<div class="vgrid">{{VID:1095708301}}{{VID:866799621}}{{VID:915282007}}{{VID:893516099}}{{VID:774902431}}{{VID:1163336941}}</div>
<p>For specialist congresses with short interviews: “Eigenkapitalforum with interviews” shows how talks and short interviews come together in one film.</p>
<p>{{RATING}}</p>
{{Q:yuliya}}
{{Q:vladimir}}
<h2>Frequently asked questions</h2>
<h3>Do we need several cameras?</h3>
<p>One is often enough for a highlight video. For complete talks, two to three cameras and slides directly in the picture are much better.</p>
<h3>What do you need from our venue technicians?</h3>
<p>A fixed position for the wide shot, a slide output (HDMI or SDI) and an audio signal from the venue desk.</p>
<h3>What if a speaker does not want to be filmed?</h3>
<p>Then we stop recording for that item or show only the slides.</p>
""",
}

PAGES["/eventfotograf-frankfurt/"] = {
    "kicker": "Service", "h1": "Event Photographer Frankfurt",
    "title": "Event Photographer Frankfurt | Mayorov Media",
    "desc": "Event photography for conferences and corporate events in Frankfurt: stage, audience, networking, details – delivered sorted and edited.",
    "faq": [["How may we use the photos?", "Usage rights are included for social media, your website, internal communication and promoting your next event. Paid media, TV/cinema or passing material on to third parties are agreed in the quote."],
            ["What about guests who do not want to be photographed?", "We look out for markers and leave those people out."]],
    "html": r"""<p class="intro">Good event photos show not only who was on stage but also how the audience reacted. We photograph the stage, guests, networking and details and deliver the edited pictures as a download gallery – ready for press, website and sponsors.</p>
<h2>What you get out of it</h2>
<ul><li><strong>Sorted:</strong> pictures arranged by programme item, so press and social media find the right one straight away.</li><li><strong>Discreet:</strong> we shoot from among the rows without disturbing speakers or guests.</li><li><strong>Combinable:</strong> photo and video from one team, one contact person.</li></ul>
<h2>What we photograph</h2>
<ul><li>Speakers, panels and award ceremonies</li><li>Audience and reactions</li><li>Networking and breaks</li><li>Sponsors, stands and branding</li><li>Venue and details</li></ul>
<h2>How it works</h2>
<ul><li><strong>1. Briefing call:</strong> programme and a list of must-have pictures (who absolutely has to be in the picture?).</li><li><strong>2. Event day:</strong> photos during the booked time.</li><li><strong>3. Editing:</strong> selection, colour, cropping.</li><li><strong>4. Delivery:</strong> the edited photos in web and print quality as a download gallery, the day after the event at the latest.</li></ul>
<h2>Prices</h2>
<p>We offer event photos as an add-on to our video packages: 40 edited photos for {{PRICE:photos}} plus VAT, delivered the day after the event at the latest. You only need photos without a video, or more than 40 pictures? We will prepare an individual quote.</p>
<h3>Behind the scenes</h3>
<div class="vgrid">{{VID:846428069}}</div>
<p>{{RATING}}</p>
{{Q:karina}}
{{Q:yuliya}}
<h2>Frequently asked questions</h2>
<h3>How may we use the photos?</h3>
<p>Usage rights are included for social media, your website, internal communication and promoting your next event. Paid media, TV/cinema or passing material on to third parties are agreed in the quote.</p>
<h3>What about guests who do not want to be photographed?</h3>
<p>We look out for markers and leave those people out.</p>
""",
}

PAGES["/imagefilm-frankfurt/"] = {
    "kicker": "Service", "h1": "Corporate & Recruiting Video",
    "title": "Corporate & Recruiting Video Frankfurt | Mayorov Media",
    "desc": "Corporate videos with your real employees – in the office, on the shop floor, on site. We plan the shooting day so that your business keeps running.",
    "faq": [["Do our employees have to act?", "No. We show real activities and have conversations instead of making people learn lines by heart."]],
    "html": r"""<p class="intro">A corporate video works when it shows the people who really work for you. We plan the shooting day together with you, put your team at ease in front of the camera and film in a way that lets your business keep running.</p>
<h2>What you get out of it</h2>
<ul><li><strong>Real instead of staged:</strong> your employees, your rooms, your processes.</li><li><strong>No downtime:</strong> a shooting schedule with fixed time slots per area.</li><li><strong>More than one video:</strong> besides the main video, one shooting day can also produce short clips and photos for social media and job adverts – we define what you need in the quote.</li></ul>
<h2>What companies book us for</h2>
<ul><li>Corporate video for website and trade fairs</li><li>Recruiting video for job adverts and careers page</li><li>Interviews with management and employees</li><li>Anniversary films</li><li>Short clips for LinkedIn and Instagram</li></ul>
<h2>How it works</h2>
<ul><li><strong>1. Concept:</strong> message, target group, locations, people.</li><li><strong>2. Shooting schedule:</strong> time slots per area, contact persons, volunteers in front of the camera.</li><li><strong>3. Shooting day:</strong> interviews, work scenes, cutaway shots.</li><li><strong>4. Editing and revisions:</strong> first cut, feedback, final formats.</li></ul>
<h2>Prices</h2>
<p>We calculate corporate and recruiting videos individually. <a href="{{ROOT}}en/booking/?leistung=imagefilm">Tell us about your project</a> – you will receive an individual quote with a fixed price and delivery time.</p>
<h3>Reference videos</h3>
<div class="vgrid">{{VID:954359975}}{{VID:1064687077}}{{VID:937465825}}{{VID:769673585}}{{VID:769671330}}</div>
<p>On request, recruiting videos are also available in vertical format for Instagram and TikTok, e.g. Geiger warehouse logistics (<a href="https://vimeo.com/954360110" target="_blank" rel="noopener">film on Vimeo</a>).</p>
<p>{{RATING}}</p>
{{Q:niclas}}
{{Q:anja}}
<h2>Frequently asked questions</h2>
<h3>Do our employees have to act?</h3>
<p>No. We show real activities and have conversations instead of making people learn lines by heart.</p>
""",
}

PAGES["/projekte/konferenz-aufzeichnung-medizin-gipfel/"] = {
    "kicker": "Conference & recording", "h1": "Medical summit recorded with three cameras and live vision mixing",
    "title": "Filming a Conference with 3 Cameras | Mayorov Media",
    "desc": "Project report: two-day medical summit with three cameras, vision mixer and slides directly in the picture – with camera plan and set-up photos.",
    "faq": [],
    "html": r"""<p class="intro">A hall with chandeliers, two LED walls, a lectern, four panel armchairs and a tightly timed programme: at a specialist congress every contribution has to be cleanly in the picture, because the talks are meant to be used afterwards.</p>
<p class="glance"><strong>At a glance:</strong> 2 days · 3 cameras · live vision mixing on site · slides straight from the presentation computer</p>
<dl class="facts"><dt>Event</dt><dd>Heart Failure and CKD Management Summit</dd><dt>Service</dt><dd>3 cameras, vision mixer, recording</dd><dt>Result</dt><dd>Recordings of the talks</dd></dl>
{{FIG:konferenz-buehne-led-waende.jpg|Before the programme starts: test patterns on both LED walls, stage with lectern and panel armchairs.}}
<h3>Conference videos from other projects</h3>
<div class="vgrid">{{VID:915282007}}</div>
<p>There is no published recording of the summit; this article is a technical look at the multi-camera set-up.</p>
<h2>The brief</h2>
<p>The organiser wanted to record the talks and panels of the “Heart Failure and CKD Management Summit” so that they would later work as finished videos without much effort: speaker in the picture, slides readable, sound directly from the venue desk.</p>
<p>Unlike a corporate video, there is no second take. A talk happens once – if you have the wrong shot at that moment, you lose the statement.</p>
<h2>The challenge</h2>
<p><strong>Light:</strong> The LED walls next to the stage are much brighter than the speakers’ faces. Expose for the wall and the people disappear; expose for the people and the wall turns white.</p>
<p><strong>Changing formats:</strong> A single talk at the lectern, then a panel with several people in armchairs, then questions from the audience. Each format needs a different framing.</p>
<p><strong>Slides:</strong> Presentations filmed off the screen are almost always blurred and flicker.</p>
<div class="figs">{{FIG:konferenz-hauptkamera-kontrollmonitor.jpg|View over the main camera with control monitor towards the stage.}}{{FIG:konferenz-bildmischer-multiview.jpg|Multiview in the vision mixer: all camera images at a glance.}}</div>
<h2>Our solution</h2>
<p>We worked with <strong>three cameras</strong>: a wide shot from the back, a camera with a long lens on the lectern and a third from the side for panel and audience. All of them fed into a small control desk next to the stage, where a <strong>vision mixer</strong> cuts live between the shots. In the multiview the director sees all cameras at once.</p>
<p>We did not film the slides off the screen but took them as a signal from the presentation computer into the vision mixer. That way speaker and slide appear side by side, or the picture switches entirely to the slide for a chart. The sound came from the venue desk.</p>
<p>Before the programme started, test patterns ran on both LED walls – they allow brightness and colour of the walls to be matched with the cameras.</p>
{{FIG:kameraplan-konferenz-drei-kameras.png|How cameras and control desk were positioned in the hall (diagram, labels in German).}}
<h2>The result</h2>
<p>Because the edit already happens live in the vision mixer, the talks are available as finished recordings shortly after the event. Post-production only adds titles, logos and the export.</p>
<h2>Tip for organisers</h2>
<p>Plan the camera position together with the venue technicians, not on the event day. The wide shot needs a fixed place with a clear view. And ask for a slide output (HDMI or SDI) at the control desk – it is the cheapest single measure for much better talk videos.</p>
{{FIG:konferenz-regie-neben-buehne.jpg|The control desk next to the stage: this is where the live edit happens.}}
""",
}

PAGES["/projekte/videodreh-klinik-op/"] = {
    "kicker": "Medicine & interview", "h1": "Video shoot in a hospital: interviews and operating-theatre footage during normal operations",
    "title": "Video Shoot in Hospital & Operating Theatre | Mayorov Media",
    "desc": "Interviews with doctors, footage in the operating theatre with robotics: how we film in sensitive hospital areas – calm, clean, well lit.",
    "faq": [],
    "html": r"""<p class="intro">Different rules apply in an operating theatre than at any other location: gown, cap, overshoes, fixed zones. Even so, the film needs images that show what is special here.</p>
<p class="glance"><strong>At a glance:</strong> interviews in two sets · footage in the operating theatre with robotics · full protective clothing</p>
<dl class="facts"><dt>Location</dt><dd>University hospital</dd><dt>Brief</dt><dd>Interviews and footage for a specialist film</dd><dt>Special feature</dt><dd>Filming while the operating theatre was in use</dd></dl>
{{FIG:klinik-interview-set-flur.jpg|Interview set in the corridor: soft light, depth in the background.}}
<h2>The brief</h2>
<p>For a film about a clinical department we were asked to interview doctors and show everyday work: the operating theatre with robot-assisted technology, the monitors, the teamwork.</p>
<h2>The challenge</h2>
<p><strong>Hygiene and procedures come first.</strong> The crew must not be in the way or touch sterile surfaces. A large lighting set-up is out of the question in the operating theatre.</p>
<p><strong>Difficult light:</strong> Blue room light, very bright monitors and focused surgical lamps all mix in the operating theatre. For skin tones this is the hardest combination imaginable.</p>
<p><strong>Little time:</strong> Doctors have hardly any spare time in their daily routine.</p>
<div class="figs">{{FIG:klinik-op-robotik.jpg|Robot-assisted operation: the blue room light is used deliberately as a stylistic element.}}{{FIG:klinik-interview-behandlungsraum.jpg|Second interview in the treatment room, with medical equipment in the background.}}</div>
<h2>Our solution</h2>
<p>We set up the interviews <strong>outside the operating theatre</strong>: in a treatment room with medical equipment in the background and in a bright corridor with plenty of depth. The lighting was ready before the interviewees arrived. Our standard set-up is shown in the sketch in our <a href="{{P:/ratgeber/interview-video-unternehmen/}}">guide “Corporate interview video”</a>.</p>
<p>In the operating theatre itself we worked with light equipment and used the existing light. Instead of fighting the blue room light, we made it a stylistic element: it emphasises the monitors and the robotics and makes it immediately clear where we are.</p>
<p>Our crew wore full protective clothing.</p>
<h2>The result</h2>
<p>Calm, well-lit interviews and images from the operating theatre that show the technical standard of the department – without disturbing hospital operations.</p>
<h2>Tip for hospitals and associations</h2>
<p>Clarify early on who grants the filming permit (hospital management, press office, hygiene). Patients may only be recognisable with written consent – if in doubt we show hands, monitors and equipment instead of faces. And plan interviews as fixed appointments with a buffer, not “in between”.</p>
{{FIG:klinik-kamerateam-schutzkleidung.jpg|Full protective clothing is required in the operating area, for the camera crew too.}}
""",
}

PAGES["/projekte/recruitingfilm-geiger/"] = {
    "kicker": "Recruiting & employer branding", "h1": "Recruiting video with real employees: warehouse, workshop and office in one shooting day",
    "title": "Recruiting Video with Your Own Employees | Mayorov Media",
    "desc": "Project report: recruiting video for Geiger with real employees – in the warehouse, the workshop and the office, landscape and vertical.",
    "faq": [],
    "html": r"""<p class="intro">A good corporate video does not show stock photos in company colours but the people who really work there. For that, the team has to feel comfortable in front of the camera – and the set still has to look professional.</p>
<p class="glance"><strong>At a glance:</strong> several locations within the company · real employees instead of actors · large lights and gimbal</p>
<dl class="facts"><dt>Client</dt><dd>Alois Geiger Söhne, Aschaffenburg<span class="facts-sub">Wholesaler of timber, wood flooring and floor coverings, for more than 165 years, six locations</span></dd><dt>Scope</dt><dd>Locations: office, warehouse, workshop, break room, vehicle fleet</dd><dt>Crew</dt><dd>Direction, camera, lighting, sound, gimbal, editing, colour grading</dd></dl>
{{FIG:imagefilm-dreh-buero.jpg|Scene in the office: large, soft light sources make the room bright and friendly.}}
<h3>The video from this project</h3>
<div class="vgrid">{{VID:954359975}}{{VID:954360110}}</div>
<h3>Another film for Geiger</h3>
<div class="vgrid">{{VID:1019813680}}</div>
<p>The landscape version and the vertical version for warehouse logistics come from the same project.</p>
<h2>The brief</h2>
<p>Alois Geiger Söhne GmbH &amp; Co. KG, headquartered in Aschaffenburg, is a wholesale partner for timber, wood flooring, textile and resilient floor coverings and accessories – for more than 165 years, with around 10,000 products and six locations. Geiger wanted a recruiting video that shows how the company works: from the warehouse and the workshop to the office and the break with colleagues. The goal: to attract applicants for apprenticeships, dual study programmes and warehouse logistics.</p>
<h2>The challenge</h2>
<p><strong>Non-professionals in front of the camera:</strong> Anyone standing in front of a camera with lights and a crew for the first time quickly stiffens up.</p>
<p><strong>Many locations:</strong> High-bay warehouse, workshop, office, break room, vehicle fleet. Each place has different light and processes that have to keep running.</p>
<p><strong>Large halls:</strong> With fluorescent light and high shelving, images quickly look flat and grey.</p>
<div class="figs">{{FIG:recruitingfilm-lager-regalgang.jpg|In the warehouse: the depth of the aisles gives the picture space.}}{{FIG:recruitingfilm-gimbal-fuhrpark.jpg|With the gimbal at the vehicle fleet: movement without shaking.}}</div>
<h2>Our solution</h2>
<p>We set up every scene <strong>together with the employees</strong>: briefly explain what will happen, walk through it once without the camera, then film. Small, real actions – a conversation at the table, a round of table football, a ride on the sweeper – look more natural than posed shots.</p>
<p>In the office we worked with large, soft light sources so that the room looks bright and friendly. A gimbal provided movement in the picture, and in the hall we used the depth of the aisles.</p>
<h2>The result</h2>
<p>A film with real faces and real places that shows the company the way applicants and customers would get to know it.</p>
<p>One shooting day produced a recruiting video in landscape format (54 seconds) for website and careers page and short vertical clips for individual jobs, e.g. warehouse logistics (35 seconds) – ready for Instagram, TikTok and job adverts.</p>
<h2>Tip for companies</h2>
<p>Ask your team beforehand who would like to take part – volunteers always come across better on camera than colleagues who were told to do it. And name one contact person per area who knows which machine is running when.</p>
{{FIG:recruitingfilm-handkamera-halle.jpg|Handheld camera with monitor in the production hall.}}
""",
}

PAGES["/projekte/interviewfilm-frankfurt-mainufer/"] = {
    "kicker": "Interview & portrait", "h1": "Interview film in Frankfurt: riverbank outside, historic room inside",
    "title": "Interview Film in Frankfurt: Project Report | Mayorov Media",
    "desc": "The Frankfurt part of a science film about Paul Ehrlich: conversation on the banks of the Main and a seated interview in a historic room.",
    "faq": [],
    "html": r"""<p class="intro">An interview film comes alive when it switches between two visual worlds: open and in motion outside, calm and focused inside. With the banks of the river Main, Frankfurt provides the right backdrop.</p>
<p class="glance"><strong>At a glance:</strong> two locations · outdoor shots by the Main · seated interview with side lighting · part of a 6-minute science film</p>
<dl class="facts"><dt>Location</dt><dd>Banks of the Main and interior, Frankfurt</dd><dt>Date</dt><dd>Film published on 14 December 2020</dd><dt>Brief</dt><dd>Frankfurt part of the science film “Magic Targets for Paul Ehrlich’s Magic Bullets” (fbb biomed)</dd><dt>Format</dt><dd>Outdoor scene plus seated interview, complete film 6:09 minutes</dd></dl>
{{FIG:interviewfilm-sitzinterview.jpg|Still from the finished film: the seated interview with side lighting.}}
<h3>The video from this project</h3>
<div class="vgrid">{{VID:490733983}}</div>
<p>Mayorov Media filmed the Frankfurt part of this science film.</p>
<h2>The brief</h2>
<p>For a science film about Paul Ehrlich and his idea of “magic bullets” (drugs that act on a specific target) we were asked to film the Frankfurt part: a conversation between two people on the banks of the Main and a classic interview in a room with a historical connection. Paul Ehrlich did research in Frankfurt for many years – so the location is part of the story.</p>
<h2>The challenge</h2>
<p><strong>Sound outdoors:</strong> Wind, traffic and water make outdoor sound difficult.</p>
<p><strong>Changing light:</strong> Outside, sun and clouds change quickly, yet the scene still has to match in the edit.</p>
<h2>Our solution</h2>
<p>On the riverbank we filmed the two speakers at the railing looking out over the river, from several angles so that there are options in the edit. For outdoor sound, wireless microphones with wind protection are standard.</p>
<p>We deliberately made the seated interview indoors darker and calmer: one light from the side, plenty of space in the background, the portrait on the wall as a link to the subject.</p>
<h2>The result</h2>
<p>Two visual worlds in one film. It is exactly this change that keeps viewers watching a six-minute science film. The still above shows the finished interview.</p>
{{FIG:interviewfilm-mainufer-frankfurt.jpg|Filming on the banks of the Main: two speakers at the railing, the camera at eye level.}}
""",
}

PAGES["/projekte/ausstellungseroeffnung-museum-frankfurt/"] = {
    "kicker": "Culture & exhibition opening", "h1": "Filming an exhibition opening in a museum: foyer, speeches and exhibits without extra lighting",
    "title": "Filming an Exhibition Opening: Project Report | Mayorov Media",
    "desc": "Full foyer, dark exhibition rooms: how we filmed the opening of “STREIT. Eine Annäherung” at the Museum für Kommunikation Frankfurt.",
    "faq": [],
    "html": r"""<p class="intro">At an exhibition opening everything happens at once: speeches in the foyer, guests in the rooms, exhibits that need explaining. The film should show both – the occasion and the content.</p>
<p class="glance"><strong>At a glance:</strong> exhibition filmed in advance · opening covered without extra lighting</p>
<dl class="facts"><dt>Location</dt><dd>Museum für Kommunikation Frankfurt</dd><dt>Exhibition</dt><dd>“STREIT. Eine Annäherung”</dd><dt>Delivery</dt><dd>Exhibition teaser (1:33)</dd></dl>
{{FIG:ausstellungseroeffnung-foyer.jpg|Full foyer at the opening: filming speeches without extra lighting.}}
<h3>The video from this project</h3>
<div class="vgrid">{{VID:777942527}}</div>
<h3>Another film for the museum</h3>
<div class="vgrid">{{VID:480902768}}</div>
<h2>The challenge</h2>
<p>A full foyer, plus exhibition rooms with spotlights on the exhibits. Large lights would destroy the mood and disturb the guests.</p>
<p>The exhibition lives from texts and objects. In the film they have to be readable and understandable without it turning into a guided tour.</p>
<h2>Our solution</h2>
<p>We filmed the exhibition rooms <strong>in peace and quiet</strong>: camera on a tripod, slow movements, details of the objects and wall texts. At the opening we then covered the occasion itself: speeches, faces, conversations.</p>
<p>We filmed without extra lighting so that the atmosphere was preserved.</p>
<div class="figs">{{FIG:ausstellung-titel-im-raum.jpg|The title of the exhibition in the room.}}{{FIG:ausstellung-exponate-spotlicht.jpg|Exhibits under spotlights: slow movements from the tripod.}}</div>
<h2>The result</h2>
<p>Images that make people want to see the exhibition and at the same time capture the opening night.</p>
""",
}

PAGES["/einblicke/eventtag-hinter-den-kulissen/"] = {
    "kicker": "Behind the scenes", "h1": "What an event day looks like for us: from the equipment trolley to editing on site",
    "title": "Event Video: How a Shooting Day Works | Mayorov Media",
    "desc": "Packing, set-up, filming, editing while the event is still running: an honest look behind the scenes of an event day with Mayorov Media.",
    "faq": [],
    "html": r"""<p class="intro">An event day does not begin with the first talk but the evening before, with a fully loaded equipment trolley. A look at what clients do not normally see.</p>
<p class="glance"><strong>At a glance:</strong> four steps · editing desk right at the venue on request · first video cut within 48 hours</p>
<dl class="facts"><dt>For whom</dt><dd>Organisers who want to know what happens on the event day</dd><dt>Delivery time</dt><dd>First video cut within 48 hours after the event, booked photos the day after the event at the latest</dd><dt>Revisions</dt><dd>none, 2 or 3 rounds depending on the package</dd></dl>
{{FIG:eventtag-transportwagen-equipment.jpg|The evening before: everything goes onto one trolley.}}
<h3>Our team at work</h3>
<div class="vgrid">{{VID:562393646}}{{VID:783682791}}{{VID:846428069}}</div>
<p>The making-of of the Ceratizit show and “How a show is made” show our team during a show production; the third clip shows us photographing an event.</p>
<h2>The evening before: packing</h2>
<p>Cameras, lenses, sound, lights, tripods, batteries and memory cards go onto one trolley so that we get from the car to the hall in a single trip. Anything whose failure would cost us the day is packed twice.</p>
<h2>On the event day: filming</h2>
<p>We arrive before the guests, collect our accreditation, talk to the venue technicians and set up the fixed cameras. During the programme we work on the move: in the hall, on the floor, at interviews outside the building.</p>
<div class="figs">{{FIG:eventtag-interview-im-freien.jpg|Interview outdoors – sound and camera are set up properly here too.}}{{FIG:eventtag-schnittplatz-location.jpg|Editing desk right at the venue for quick clips.}}</div>
<h2>While the event is still running: editing</h2>
<p>If the client needs material very quickly, for example for social media the same evening, we set up an editing desk right at the venue on request. The first clips are created while the event is still going on.</p>
<p>One example is the <a href="{{P:/projekte/eventfilm-same-day-edit-frankfurt/}}">case study “Same-day event video”</a>: at the Investment Management Exhibition 2023 the film was finished on the same day.</p>
{{FIG:ablauf-erstgespraech-bis-lieferung.png|Our process from the first call to delivery (labels in German).}}
<h2>Afterwards: delivery</h2>
<p>The edited photos – if booked – arrive the day after the event at the latest, the first video cut within 48 hours after the event. How many revision rounds are included depends on the package: none with the 2-hour package, two with the half day, three with the full day.</p>
""",
}

PAGES["/projekte/eventfilm-same-day-edit-frankfurt/"] = {
    "kicker": "Same-day edit", "h1": "Same-day event video: Investment Management Exhibition 2023",
    "title": "Same-Day Edit: Event Video Edited on the Event Day | Mayorov Media",
    "desc": "Project report: event video for the Investment Management Exhibition 2023 in Frankfurt – filmed, edited and delivered on the same day.",
    "faq": [],
    "html": r"""<p class="intro">An event video has the greatest impact while the event is still running: it can be shared in the evening and shown the next morning. For that, the edit has to be finished the same day.</p>
<p class="glance"><strong>At a glance:</strong> trade exhibition of the investment industry · film 2:35 minutes · filming and editing on the same day · we have covered the IME since 2022</p>
<dl class="facts"><dt>Event</dt><dd>Investment Management Exhibition (IME) 2023, motto “#buildingbridges”</dd><dt>Date and place</dt><dd>14–15 September 2023, Frankfurt am Main</dd><dt>Service</dt><dd>Event video with editing and delivery on the same day · client since 2022</dd><dt>Result</dt><dd>Event video, 2:35 minutes</dd></dl>
<h3>The video from this project</h3>
<div class="vgrid">{{VID:866799621}}</div>
<h3>Our film of IME 2022</h3>
<div class="vgrid">{{VID:751280973}}</div>
<p>We have covered the Investment Management Exhibition since 2022 – the same client booked us again in 2023.</p>
<h2>The brief</h2>
<p>The Investment Management Exhibition is a trade exhibition of the investment industry in Frankfurt. The client wanted a film that could be used while the event was still running.</p>
<h2>The challenge</h2>
<p><strong>Time:</strong> Only a few hours lie between the last shot and delivery. Every minute of editing that can be planned in advance is planned in advance.</p>
<p><strong>Approval:</strong> A same-day film needs a contact person who also approves it on the same day.</p>
<h2>Our solution</h2>
<p>The framework is fixed in advance: logo, titles, music and the programme items that definitely belong in the film. On the event day we film and review the footage in parallel; the edit starts as soon as the most important moments are in the can – on request at an editing desk right at the venue (see the <a href="{{P:/einblicke/eventtag-hinter-den-kulissen/}}">case study “What an event day looks like”</a>).</p>
<h2>The result</h2>
<p>An event video of 2:35 minutes, delivered on the same day. The organiser had already booked us in 2022 and came back in 2023 – for us the best kind of feedback.</p>
<h2>Tip for organisers</h2>
<p>An edit on the same day is possible on request; we state the effort and price in the quote beforehand. If you need the video on the same day, mention it in your request – not on the event day. Decide who approves it and send logo, colours and programme in advance. Then a finished film in the evening is realistic.</p>
""",
}

PAGES["/ratgeber/interview-video-unternehmen/"] = {
    "kicker": "Interview & preparation", "h1": "Corporate interview video: how the shoot works and how to prepare your people",
    "title": "Corporate Interview Video: How It Works | Mayorov Media",
    "desc": "How an interview shoot works, how long it takes and how interviewees prepare – with a sketch of our interview set-up.",
    "faq": [["Do the interviewees get the questions in advance?", "Yes, as bullet points. Answers prepared word for word almost always sound read out on camera."],
            ["Can we see the interview before it is published?", "Yes. You receive a first cut and can ask for changes. How many revision rounds are included is stated in your quote."]],
    "html": r"""<p class="intro">Interviews are the heart of almost every corporate film: management, experts and employees tell the story in their own words. For this to work on camera, two things are needed: a calm, professional set-up and interviewees who know what to expect.</p>
<h2>How an interview shoot works</h2>
<ul><li><strong>Briefing call (15–30 minutes, by phone):</strong> We clarify the goal of the film, the interviewees and the topics. We send the questions in advance as bullet points, not as a finished text.</li><li><strong>Set-up:</strong> We set up camera, lights and sound before the interviewees arrive.</li><li><strong>Interview (15–30 minutes per person):</strong> A relaxed conversation, not an interrogation. Slips of the tongue are no problem, we cut them out.</li><li><strong>Cutaway shots (30–60 minutes):</strong> The person at work, at their desk, talking to colleagues – so that the film does not consist only of “talking heads”.</li></ul>
<h2>Our set-up: two cameras, three lights, clip-on microphone</h2>
<p><strong>The person</strong> sits two to three metres away from the background so that the background becomes soft. <strong>The A camera</strong> is placed frontally at eye level, <strong>the B camera</strong> about 45 degrees to the side with a tighter frame – this makes cuts invisible in the edit. <strong>The light</strong> comes soft and at an angle from the front, plus a weak fill light and a rim light from behind. <strong>The sound</strong> runs via a clip-on microphone and in parallel via a second recorder.</p>
{{FIG:interview-aufbau-draufsicht.png|Our standard set-up for interviews (top view, labels in German).}}
<h2>How to prepare your interviewees</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Topic</strong></th><th><strong>Our recommendation</strong></th></tr></thead><tbody><tr><th scope="row">Clothing</th><td>Plain colours, no fine stripes or small checks (they flicker on screen), nothing completely white or black</td></tr><tr><th scope="row">Preparation</th><td>Read the bullet points, do not learn them by heart. Speaking freely is more convincing</td></tr><tr><th scope="row">Eye line</th><td>Look at the interviewer, not into the camera</td></tr><tr><th scope="row">Answers</th><td>Answer in full sentences and pick up the question (“In our warehouse …”), because the question is not heard in the film</td></tr><tr><th scope="row">Location</th><td>A quiet room with some depth; windows to the side rather than behind the person</td></tr></tbody></table></div>
<h2>Examples from our work</h2>
<p>Interviews with employees: recruiting video for nursing staff at Rheumazentrum RLP (3:22, <a href="https://vimeo.com/1064687077" target="_blank" rel="noopener">film on Vimeo</a>). Interviews with experts at two locations: the science film about Paul Ehrlich (<a href="{{P:/projekte/interviewfilm-frankfurt-mainufer/}}">case study “Interview film in Frankfurt”</a>, <a href="https://vimeo.com/490733983" target="_blank" rel="noopener">film on Vimeo</a>).</p>
<h2>Frequently asked questions</h2>
<h3>Do the interviewees get the questions in advance?</h3>
<p>Yes, as bullet points. Answers prepared word for word almost always sound read out on camera.</p>
<h3>Can we see the interview before it is published?</h3>
<p>Yes. You receive a first cut and can ask for changes. How many revision rounds are included is stated in your quote.</p>
""",
}

PAGES["/ratgeber/konferenz-filmen-checkliste/"] = {
    "kicker": "Conference & checklist", "h1": "Filming a conference: the checklist for organisers",
    "title": "Filming a Conference: Checklist | Mayorov Media",
    "desc": "What organisers should clarify before the shoot: programme, camera positions, slides, sound, consent, delivery formats – with timeline and cost.",
    "faq": [["Do we need several cameras for a conference?", "One camera is often enough for a highlight video. If complete talks are to be published, two to three cameras and slides directly in the picture are much better."],
            ["What if a speaker does not want to be filmed?", "Then we stop recording for that item or show only the slides. This should be noted in the programme beforehand."]],
    "html": r"""<p class="intro">Most problems with conference videos do not arise on the event day but because a question was not asked beforehand. We go through this checklist with every client in the briefing call – you can also use it if you work with another team.</p>
<h2>The timeline</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>When</strong></th><th><strong>What</strong></th></tr></thead><tbody><tr><th scope="row">6 weeks before</th><td>Define the goal (highlight video, complete talks, livestream, social media), request a team, clarify the budget</td></tr><tr><th scope="row">4 weeks before</th><td>Add a notice about photo and video recordings to the registration</td></tr><tr><th scope="row">2 weeks before</th><td>Send the programme with times and speaker names to the team; put the team in touch with the venue technicians</td></tr><tr><th scope="row">1 week before</th><td>Agree camera positions, slide output and audio signal with the venue technicians; decide on interview partners</td></tr><tr><th scope="row">Day before / morning</th><td>Set-up, test picture, sound check; short alignment with the host</td></tr><tr><th scope="row">Afterwards</th><td>Approval of the first cut, distribution of the formats to press, sponsors, social media</td></tr></tbody></table></div>
<h2>The checklist</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Topic</strong></th><th><strong>What to clarify</strong></th></tr></thead><tbody><tr><th scope="row">Goal</th><td>What will the material be used for? Who will watch it?</td></tr><tr><th scope="row">Programme</th><td>Schedule with times, names of the speakers, who is particularly important (keynote, sponsor, board)?</td></tr><tr><th scope="row">Camera positions</th><td>Fixed place for the camera that shows the whole room, with a clear view and power nearby</td></tr><tr><th scope="row">Slides</th><td>Is there an HDMI or SDI output at the venue’s control desk?</td></tr><tr><th scope="row">Sound</th><td>Do we get a signal from the venue desk? Are there handheld microphones for audience questions?</td></tr><tr><th scope="row">Light</th><td>Is the stage lit? Are LED walls very bright?</td></tr><tr><th scope="row">Interviews</th><td>With whom, when, where? A quiet room for 30 minutes is enough.</td></tr><tr><th scope="row">Delivery</th><td>Which formats (16:9, 9:16, subtitles), by when, to whom?</td></tr></tbody></table></div>
<p>What a set-up with three cameras and a control desk looks like in practice is shown in the sketch in the <a href="{{P:/projekte/konferenz-aufzeichnung-medizin-gipfel/}}">case study “Medical summit with three cameras”</a>.</p>
<h2>Consent and data protection</h2>
<p>At events in Germany, photo and video recordings are governed by the German Art Copyright Act (Kunsturhebergesetz) and the GDPR. What works well: a clear notice at registration and at the entrance, a camera-free area and a way for guests to mark themselves if they do not want to be in the picture. Organisers should clarify the exact wording with their legal advisers – we help with notice texts.</p>
<h2>How much does it cost to record a conference?</h2>
<p>For a highlight video of your conference, use our event packages: 2, 4 or 8 hours of filming from {{PRICE:2h}} plus VAT; for a full conference day, for example, the full-day package for {{PRICE:8h}}. Complete recordings of all talks, individual talks, several cameras with live vision mixing, parallel stages or livestream are quoted individually. All details and sample calculations are in our <a href="{{P:/ratgeber/eventfilm-kosten/}}">guide “How much does an event video cost?”</a>.</p>
<h2>Frequently asked questions</h2>
<h3>Do we need several cameras for a conference?</h3>
<p>One camera is often enough for a highlight video. If complete talks are to be published, two to three cameras and slides directly in the picture are much better.</p>
<h3>What if a speaker does not want to be filmed?</h3>
<p>Then we stop recording for that item or show only the slides. This should be noted in the programme beforehand.</p>
""",
}

PAGES["/ratgeber/eventvideo-verwendungen/"] = {
    "kicker": "Event footage & reuse", "h1": "What do you get from one shooting day? Six uses for your event footage",
    "title": "Event Video: 6 Uses for One Shooting Day | Mayorov Media",
    "desc": "Highlight video, speaker clips, press photos, sponsor report, teaser, documentation: how organisers get months of material from one shooting day.",
    "faq": [["Do we also get vertical format?", "Vertical format is available on request if we know beforehand – whether it is included in the package or charged as an extra is stated in your quote. We then make sure during filming that the important things fit into the centre of the frame."]],
    "html": r"""<p class="intro">Many organisers book an event video and end up using exactly one film. Yet one shooting day holds material for months – if you think about it beforehand.</p>
{{FIG:drehtag-sechs-verwendungen.png|One shooting day, six uses (labels in German).}}
<h2>1. Highlight video</h2>
<p>Usually one to three minutes, depending on the event – for website, newsletter and next year’s invitation. It shows atmosphere, people and the most important moments. Example: Gauditours summer party (2:08, <a href="https://vimeo.com/1053796329" target="_blank" rel="noopener">film on Vimeo</a>).</p>
<h2>2. Speaker clips</h2>
<p>30 to 60 seconds per speaker with the strongest sentence of the talk. Ideal for LinkedIn – and speakers like to share their own clip, which multiplies the reach of the event. How short interviews with speakers are built into an event video is shown in “Eigenkapitalforum with interviews” (<a href="https://vimeo.com/1163336941" target="_blank" rel="noopener">film on Vimeo</a>).</p>
<h2>3. Photos for press and website</h2>
<p>Stage, audience, networking, details such as name badges or catering. Sorted by programme item so that press and social media find the right picture straight away.</p>
<h2>4. Sponsor report</h2>
<p>Pictures in which the sponsors’ logos and stands are visible. This documents the agreed presence – and makes renewal next year easier. Passing material on to sponsors as third parties is agreed in the quote.</p>
<h2>5. Teaser for the next event</h2>
<p>This year’s material promotes next year’s event. A 15-second vertical teaser is suitable for stories; vertical format and use in paid ads are agreed in the quote.</p>
<h2>6. Internal documentation</h2>
<p>Often the most important purpose for closed events: talks for employees who could not attend, or as evidence for funding bodies.</p>
<h2>What this means for planning</h2>
<p>For this to work, we agree in advance which uses are planned. A speaker clip for LinkedIn, for example, needs a vertical format and a short, clear sentence – we then pay attention to that during filming.</p>
<h2>Frequently asked questions</h2>
<h3>Do we also get vertical format?</h3>
<p>Vertical format is available on request if we know beforehand – whether it is included in the package or charged as an extra is stated in your quote. We then make sure during filming that the important things fit into the centre of the frame.</p>
""",
}

PAGES["/ratgeber/eventfilm-kosten/"] = {
    "kicker": "Costs & packages", "h1": "How much does an event video cost? Packages, prices and what affects the price",
    "title": "How Much Does an Event Video Cost? | Mayorov Media",
    "desc": "Event video from {{PRICE:2h}} plus VAT: what our packages include, which factors determine the price and how to find the right package for your event.",
    "faq": [["Are there hidden costs?", "No. What the package includes is in the table above. Anything beyond that – for example additional filming hours, a second camera or travel costs – is stated in the quote beforehand. You only pay what has been agreed."],
            ["Can we book several days?", "Yes. For conferences lasting several days we prepare an individual quote."]],
    "html": r"""<p class="intro">“What does it cost?” is the first question from almost every organiser – and the answer “it depends” helps no one. That is why we work with fixed packages and say openly what is in them.</p>
<h2>Our three packages</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th></th><th><strong>Compact</strong></th><th><strong>Half-day coverage</strong></th><th><strong>Full-day event coverage</strong></th></tr></thead><tbody><tr><th scope="row">Price</th><td>{{PRICE:2h}}</td><td>{{PRICE:4h}}</td><td>{{PRICE:8h}}</td></tr><tr><th scope="row">Filming time</th><td>2 hours</td><td>4 hours</td><td>8 hours</td></tr><tr><th scope="row">Quality</th><td>Full HD</td><td>4K</td><td>4K</td></tr><tr><th scope="row">Post-production</th><td>included</td><td>included</td><td>included</td></tr><tr><th scope="row">Revision rounds</th><td>none</td><td>2</td><td>3</td></tr><tr><th scope="row">Music</th><td>licensed</td><td>licensed</td><td>licensed</td></tr><tr><th scope="row">Typical use</th><td>Short clip, a few impressions</td><td>Evening event with speeches and networking</td><td>Conference, town hall, team event</td></tr></tbody></table></div>
<p>All prices plus VAT. You can add 40 edited photos to any package for {{PRICE:photos}}; they arrive the day after the event at the latest. The first video cut arrives within 48 hours after the event. If your event runs longer than the booked filming time, additional hours are available on request.</p>
<h2>What determines the price of an event video</h2>
<ul><li><strong>Filming time:</strong> The biggest factor. An evening reception needs less time than a full-day conference.</li><li><strong>Number of cameras:</strong> Complete recordings of talks or livestreams need more equipment and staff than a highlight video.</li><li><strong>Amount of post-production:</strong> A highlight video is edited faster than twelve individual talks with slides and name captions.</li><li><strong>Extras on request:</strong> for example additional filming hours, a second camera, interviews, subtitles or vertical versions for social media.</li></ul>
<h2>Three sample calculations</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Event</strong></th><th><strong>Package</strong></th><th><strong>Price plus VAT</strong></th></tr></thead><tbody><tr><th scope="row">Full-day conference with photos</th><td>Full-day event coverage + 40 photos</td><td>{{PRICE:8h}} + {{PRICE:photos}} = {{PRICE:8h+p}}</td></tr><tr><th scope="row">Evening reception with speeches and networking</th><td>Half-day coverage</td><td>{{PRICE:4h}}</td></tr><tr><th scope="row">Short social media clip of a corporate event</th><td>Compact</td><td>{{PRICE:2h}}</td></tr></tbody></table></div>
<h2>Which package suits your event?</h2>
<ul><li><strong>You only need a few impressions for social media?</strong> Compact.</li><li><strong>Evening event with speeches, buffet and networking?</strong> Half-day coverage.</li><li><strong>Conference or all-day event with a programme?</strong> Full-day event coverage – with photos if needed.</li></ul>
<h2>Examples from our work</h2>
<p>This is what the results look like: a company summer party (<a href="https://vimeo.com/1053796329" target="_blank" rel="noopener">film on Vimeo</a>), a trade exhibition with a same-day edit (<a href="https://vimeo.com/866799621" target="_blank" rel="noopener">film on Vimeo</a>) and a hotel opening (<a href="https://vimeo.com/1010291924" target="_blank" rel="noopener">film on Vimeo</a>).</p>
<h2>Frequently asked questions</h2>
<h3>Are there hidden costs?</h3>
<p>No. What the package includes is in the table above. Anything beyond that – for example additional filming hours, a second camera or travel costs – is stated in the quote beforehand. You only pay what has been agreed.</p>
<h3>Can we book several days?</h3>
<p>Yes. For conferences lasting several days we prepare an individual quote.</p>
""",
}

FILMS.update({'793651980': 'How we work: Light ’em up! – adding light accents', '793651930': 'How we work: Focus Fix – correcting focus', '793652229': 'How we work: Transitions – transitions in the edit', '793652156': 'How we work: Logo clean up – cleaning up logos'})

FILMS["562393646"] = "Industrial film: Ceratizit – making-of of the show"

"""Zusatzabschnitte der vier Leistungsseiten auf Englisch und Spanisch (18.12.2026).

Die deutschen Leistungsseiten wurden am 08.–10.12.2026 deutlich erweitert (pages.py: zusätzliche Abschnitte, REGELN, REGION,
KUNDEN, weitere Fragen). Diese Datei bringt Englisch und Spanisch auf denselben Stand. build.py fügt sie ein (apply_extra_loc).

Regel: Wer einen dieser Abschnitte auf Deutsch ändert, ändert ihn hier in beiden Sprachen mit.
{{P:/pfad/}} = Verweis auf die Seite in der jeweiligen Sprache.
"""

RULES = {
    "en": ('<h2>What applies to every package</h2>\n<ul><li><strong>Your approval:</strong> You see the first video cut before it is finalised. In every package we remove people who do not want to be shown; further changes are covered by two or three revision rounds in the half-day and full-day packages, not in the compact package.</li>'
           '<li><strong>Post-production included:</strong> Editing, colour, sound and licensed music are part of the fixed price.</li>'
           '<li><strong>Clear process:</strong> Your request is non-binding. We check availability and send you a quote; the order is only placed once you confirm it.</li>'
           '<li><strong>Usage rights included:</strong> for social media, your website, internal communication and promoting your next event; paid media, TV/cinema or passing material on to third parties are clarified in the quote.</li>'
           '<li><strong>Two languages:</strong> Interviews and coordination in German or English.</li></ul>\n'),
    "es": ('<h2>Lo que se aplica a todos los paquetes</h2>\n<ul><li><strong>Su aprobación:</strong> Usted ve el primer montaje del vídeo antes de la versión final. En todos los paquetes eliminamos a las personas que no quieran aparecer; los demás cambios están incluidos en dos o tres rondas de correcciones en los paquetes de medio día y día completo, no en el compacto.</li>'
           '<li><strong>Posproducción incluida:</strong> Montaje, color, sonido y música con licencia están incluidos en el precio fijo.</li>'
           '<li><strong>Proceso claro:</strong> Su solicitud no es vinculante. Comprobamos la disponibilidad y le enviamos un presupuesto; el encargo solo se formaliza cuando usted lo confirma.</li>'
           '<li><strong>Derechos de uso incluidos:</strong> para redes sociales, web, comunicación interna y la promoción de su próximo evento; los anuncios de pago (paid media), la televisión o el cine y la cesión a terceros los aclaramos en el presupuesto.</li>'
           '<li><strong>Dos idiomas:</strong> Entrevistas y coordinación en alemán o inglés.</li></ul>\n'),
}
REGION = {
    "en": ('<h2>Where we work: Frankfurt and Rhine-Main</h2>\n<p>We are based in Frankfurt and film all over the city – in the congress hall, at company headquarters, '
           'in event venues such as Spark or the Gaia Lounge and at the Museum für Kommunikation on the Museumsufer. We also come to you in Offenbach, Wiesbaden, Mainz, Darmstadt, '
           'Hanau, Bad Homburg and the Taunus.</p>\n'),
    "es": ('<h2>Dónde trabajamos: Fráncfort y la región Rin-Meno</h2>\n<p>Tenemos nuestra base en Fráncfort y rodamos en toda la ciudad: en la sala de congresos, en la sede de la empresa, '
           'en espacios para eventos como Spark o Gaia Lounge y en el Museum für Kommunikation, en el Museumsufer. También vamos a Offenbach, Wiesbaden, Maguncia, Darmstadt, '
           'Hanau, Bad Homburg y la zona del Taunus.</p>\n'),
}
CLIENTS = {
    "en": ('<h2>Who we have worked for</h2>\n<p>A selection from our reference videos: Commerzbank, CommerzReal, Cvent, Brand USA, ESCRS Congress, SER Summit, GITC, Eigenkapitalforum, '
           'Investment Management Exhibition, Museum für Kommunikation Frankfurt, Capcora, GEW, Thinkport, Geiger and Hessischer Rundfunk (documentary series “Mittendrin – Flughafen Frankfurt”).</p>\n'),
    "es": ('<h2>Para quién hemos trabajado</h2>\n<p>Una selección de nuestros vídeos de referencia: Commerzbank, CommerzReal, Cvent, Brand USA, ESCRS Congress, SER Summit, GITC, Eigenkapitalforum, '
           'Investment Management Exhibition, Museum für Kommunikation Frankfurt, Capcora, GEW, Thinkport, Geiger y Hessischer Rundfunk (serie documental «Mittendrin – Flughafen Frankfurt»).</p>\n'),
}
FAQ_H = {"en": "Frequently asked questions", "es": "Preguntas frecuentes"}

F = {
    "en": {
        "preis": ["How much does an event video cost?", "There are three fixed packages based on filming time on site: 2 hours {{PRICE:2h}}, 4 hours {{PRICE:4h}} and 8 hours {{PRICE:8h}}, each plus VAT. Post-production and licensed music are included. If your event runs longer, additional hours are available on request."],
        "preis_konf": ["How much does it cost to record our conference?", "For a highlight video you use our event video packages: 2 hours {{PRICE:2h}}, 4 hours {{PRICE:4h}} or 8 hours {{PRICE:8h}} of filming time, each plus VAT. A full recording of all talks, single talks, several cameras with live vision mixing, parallel stages and livestreams are quoted individually."],
        "schnell_konf": ["How quickly do we get the footage?", "We deliver the first video cut of the highlight video within 48 hours of the event. For full talk recordings, we set the delivery time in the quote."],
        "schnell": ["How quickly do we get the video?", "We deliver the first video cut within 48 hours of the event. A same-day edit is possible on request – please let us know early."],
        "entfernen": ["Can we have people or shots removed?", "In every package we remove people who do not want to be shown. Further changes are covered by two or three revision rounds in the half-day and full-day packages, not in the compact package."],
        "entfernen_foto": ["Can we have individual photos removed?", "Yes. We take out pictures of people who do not want to be shown. Which photos you then publish is up to you."],
        "sprache": ["Which languages do you work in?", "In German and English – for coordination and, on request, for interviews with international guests and speakers."],
        "zahlung": ["How does the request work?", "Your request is non-binding. We check availability and send you a quote with all terms. The order is only placed once you confirm the quote."],
        "fotos": ["Can we add photos?", "Yes. With every video package you can add 40 edited photos for {{PRICE:photos}} plus VAT. Delivery by the day after the event at the latest. If you need more photos or photos only, without video, we make you an individual quote."],
        "region": ["Do you also work outside Frankfurt?", "Yes, throughout the Rhine-Main region, for example in Offenbach, Wiesbaden, Mainz, Darmstadt, Hanau or Bad Homburg. Whether travel costs apply for your venue is stated in your quote in advance."],
        "blitz": ["Do you use flash?", "Only in an emergency in very dark rooms – if it disturbs anyone, we switch it off immediately."],
        "menge": ["How many photos do we get?", "As an add-on to a video package you receive 40 edited photos. If you need more photos or photos only, without video, we make you an individual quote."],
        "liefer_foto": ["When do we get the photos?", "By the day after the event at the latest."],
        "abnahme": ["Who sees the video before it is published?", "You do. You receive a first cut and can request changes; the number of revision rounds included is stated in your quote. We remove people who do not want to be shown."],
    },
    "es": {
        "preis": ["¿Cuánto cuesta un vídeo de evento?", "Hay tres paquetes fijos según el tiempo de rodaje en el lugar: 2 horas {{PRICE:2h}}, 4 horas {{PRICE:4h}} y 8 horas {{PRICE:8h}}, más IVA. La posproducción y la música con licencia están incluidas. Si su evento dura más, puede solicitar horas adicionales."],
        "preis_konf": ["¿Cuánto cuesta grabar nuestro congreso?", "Para un vídeo resumen utiliza nuestros paquetes de vídeo para eventos: 2 horas {{PRICE:2h}}, 4 horas {{PRICE:4h}} u 8 horas {{PRICE:8h}} de rodaje, más IVA. La grabación completa de todas las ponencias, ponencias sueltas, varias cámaras con realización en directo, escenarios paralelos y retransmisiones en directo se presupuestan de forma individual."],
        "schnell_konf": ["¿Cuándo recibimos las grabaciones?", "El primer montaje del vídeo resumen lo entregamos en un máximo de 48 horas después del evento. El plazo de entrega de las grabaciones completas de las ponencias lo fijamos en el presupuesto."],
        "schnell": ["¿Cuándo recibimos el vídeo?", "Entregamos el primer montaje del vídeo en un máximo de 48 horas después del evento. Un montaje el mismo día es posible bajo petición: indíquelo con tiempo."],
        "entfernen": ["¿Podemos pedir que se eliminen personas o tomas?", "En todos los paquetes eliminamos a las personas que no quieran aparecer. Los demás cambios están incluidos en dos o tres rondas de correcciones en los paquetes de medio día y día completo, no en el compacto."],
        "entfernen_foto": ["¿Podemos pedir que se retiren fotos concretas?", "Sí. Retiramos las imágenes de personas que no quieran aparecer. Qué fotos publica después lo decide usted."],
        "sprache": ["¿En qué idiomas trabajan?", "En alemán e inglés: para la coordinación y, bajo petición, para entrevistas con invitados y ponentes internacionales. Esta web está disponible en español para su comodidad."],
        "zahlung": ["¿Cómo funciona la solicitud?", "Su solicitud no es vinculante. Comprobamos la disponibilidad y le enviamos un presupuesto con todas las condiciones. El encargo solo se formaliza cuando usted confirma el presupuesto."],
        "fotos": ["¿Podemos añadir fotos?", "Sí. Con cada paquete de vídeo puede añadir 40 fotos editadas por {{PRICE:photos}} más IVA. Entrega como muy tarde al día siguiente del evento. Si necesita más fotos o solo fotos, sin vídeo, le hacemos un presupuesto individual."],
        "region": ["¿Trabajan también fuera de Fráncfort?", "Sí, en toda la región Rin-Meno, por ejemplo en Offenbach, Wiesbaden, Maguncia, Darmstadt, Hanau o Bad Homburg. Si para su lugar de celebración hay gastos de desplazamiento, se lo indicamos antes en el presupuesto."],
        "blitz": ["¿Fotografían con flash?", "Solo en caso de necesidad en salas muy oscuras; si molesta, lo apagamos de inmediato."],
        "menge": ["¿Cuántas fotos recibimos?", "Como complemento de un paquete de vídeo recibe 40 fotos editadas. Si necesita más fotos o solo fotos, sin vídeo, le hacemos un presupuesto individual."],
        "liefer_foto": ["¿Cuándo recibimos las fotos?", "Como muy tarde, al día siguiente del evento."],
        "abnahme": ["¿Quién ve el vídeo antes de publicarlo?", "Usted. Recibe un primer montaje y puede pedir cambios; el número de rondas de correcciones incluidas figura en su presupuesto. Eliminamos a las personas que no quieran aparecer."],
    },
}

# je Seite: Überschrift, vor der eingefügt wird (before), Zusatzabschnitte (mid), Regeln ja/nein, Fragen
PAGES = {
    "/eventfilm-frankfurt/": {
        "before": {"en": "<h2>Packages</h2>", "es": "<h2>Paquetes</h2>"}, "rules": True,
        "faq": ["preis", "schnell", "entfernen", "fotos", "sprache", "region", "zahlung"],
        "mid": {
            "en": """<h2>Typical occasions</h2>
<ul><li><strong>Conferences and congresses:</strong> a highlight video with speakers, audience and atmosphere</li><li><strong>Company anniversaries:</strong> speeches, guests and moments you will want to show again later</li><li><strong>Summer and Christmas parties:</strong> atmosphere for the intranet, careers page and social media</li><li><strong>Openings and product launches:</strong> the moment of the reveal and the first reactions</li><li><strong>Town hall meetings and team events:</strong> messages from the management for everyone who was not there</li><li><strong>Receptions and evening events:</strong> venue, guests, networking</li></ul>
<h2>Which package suits your event?</h2>
<p>The package price depends on the filming time on site; if your event runs longer, additional hours are available on request. As a rule of thumb:</p>
<ul><li><strong>2 hours ({{PRICE:2h}}):</strong> if you need general impressions and the programme repeats – at a stand or an exhibition, for example. The result is a short clip in Full HD.</li><li><strong>4 hours ({{PRICE:4h}}):</strong> the typical evening event with a welcome, speeches, buffet and networking. In 4K, with two revision rounds.</li><li><strong>8 hours ({{PRICE:8h}}):</strong> a conference, town hall or a whole event day with a changing programme. In 4K, with three revision rounds.</li></ul>
<p>Not sure? Send us the date and the schedule – we will tell you which package is enough.</p>
<h2>Tips for a good event video</h2>
<ul><li><strong>Name the important people in advance:</strong> Who absolutely has to appear in the video – management, guests of honour, sponsors?</li><li><strong>Ask for short interviews:</strong> If you would like guests’ voices in the video, tell us in advance – ten quiet minutes with two or three guests make the video more personal.</li><li><strong>Inform your guests:</strong> A note in the invitation or at the entrance that filming is taking place saves discussions.</li><li><strong>Decide on formats early:</strong> Do you also need vertical video for Instagram or LinkedIn (on request)? Then we plan for it during the shoot.</li><li><strong>Send the programme:</strong> With the schedule we know when we need to be where.</li></ul>
<p>What else you can make from one shooting day is explained in the <a href="{{P:/ratgeber/eventvideo-verwendungen/}}">guide “Six uses for your event footage”</a>.</p>
""",
            "es": """<h2>Ocasiones habituales</h2>
<ul><li><strong>Conferencias y congresos:</strong> vídeo resumen con ponentes, público y ambiente</li><li><strong>Aniversarios de empresa:</strong> discursos, invitados y momentos que querrá volver a mostrar</li><li><strong>Fiestas de verano y de Navidad:</strong> ambiente para la intranet, la página de empleo y las redes sociales</li><li><strong>Inauguraciones y lanzamientos de producto:</strong> el momento de la presentación y las primeras reacciones</li><li><strong>Reuniones generales y eventos de equipo:</strong> mensajes de la dirección para quienes no pudieron asistir</li><li><strong>Recepciones y eventos de tarde-noche:</strong> espacio, invitados, networking</li></ul>
<h2>¿Qué paquete encaja con su evento?</h2>
<p>El precio del paquete depende del tiempo de rodaje en el lugar; si su evento dura más, puede solicitar horas adicionales. Como regla general:</p>
<ul><li><strong>2 horas ({{PRICE:2h}}):</strong> si necesita impresiones generales y el programa se repite, por ejemplo en un stand o una exposición. El resultado es un clip breve en Full HD.</li><li><strong>4 horas ({{PRICE:4h}}):</strong> el típico evento de tarde-noche con bienvenida, discursos, bufé y networking. En 4K, con dos rondas de correcciones.</li><li><strong>8 horas ({{PRICE:8h}}):</strong> conferencia, reunión general o un día completo de evento con programa variado. En 4K, con tres rondas de correcciones.</li></ul>
<p>¿No lo tiene claro? Envíenos la fecha y el programa y le decimos qué paquete es suficiente.</p>
<h2>Consejos para un buen vídeo de evento</h2>
<ul><li><strong>Indique antes a las personas importantes:</strong> ¿Quién tiene que aparecer sí o sí en el vídeo: dirección, invitados de honor, patrocinadores?</li><li><strong>Solicite entrevistas breves:</strong> Si quiere que en el vídeo se oiga a los invitados, díganoslo antes: diez minutos tranquilos con dos o tres invitados hacen el vídeo más personal.</li><li><strong>Informe a los invitados:</strong> Un aviso en la invitación o en la entrada de que se va a grabar evita discusiones.</li><li><strong>Defina pronto los formatos:</strong> ¿Necesita además formato vertical para Instagram o LinkedIn (bajo petición)? Entonces lo tenemos en cuenta en el rodaje.</li><li><strong>Envíe el programa:</strong> Con el horario sabemos cuándo tenemos que estar en cada lugar.</li></ul>
<p>Todo lo que puede sacar de un día de rodaje lo explica la <a href="{{P:/ratgeber/eventvideo-verwendungen/}}">guía «Seis usos para el material de su evento»</a>.</p>
""",
        },
    },
    "/konferenz-video-frankfurt/": {
        "before": {"en": "<h2>Packages</h2>", "es": "<h2>Paquetes</h2>"}, "rules": True,
        "faq": ["preis_konf", "schnell_konf", "sprache", "entfernen", "region"],
        "mid": {
            "en": """<h2>What a conference recording is good for</h2>
<ul><li><strong>Media library:</strong> talks for participants to watch again and for everyone who did not have a ticket</li><li><strong>Sponsors and partners:</strong> proof of how present their brand was on stage</li><li><strong>Speaker clips:</strong> short excerpts that speakers share on LinkedIn themselves – extra reach for your conference</li><li><strong>Promotion for next year:</strong> a highlight video that shows why people should be there</li><li><strong>Internal training:</strong> specialist talks for colleagues who could not travel</li></ul>
<h2>Highlight video or complete recording?</h2>
<p>A <strong>highlight video</strong> usually sums up the conference in one to three minutes: atmosphere, key messages, guests. One camera is often enough for that. A <strong>complete recording</strong> shows every talk in full – then two to three cameras, live vision mixing and the slides taken directly from the presentation computer are worth it. Many organisers combine both: one shooting day can produce the highlight video, the talk videos and short clips – what you need is defined in the quote.</p>
<h2>Livestream on request</h2>
<p>Would you also like to broadcast the conference live – for participants working from home or at other sites? That is possible on request. Because the technology and effort depend heavily on the hall and the programme, there is no fixed price for it: you receive an individual offer.</p>
<h2>International conferences</h2>
<p>Frankfurt is an international conference city – many programmes run in English. We work in German and English and interview speakers in German or English. Examples are the ESCRS Congress, GITC and the Investment Management Exhibition.</p>
""",
            "es": """<h2>Para qué sirve grabar una conferencia</h2>
<ul><li><strong>Mediateca:</strong> ponencias para que los participantes las vuelvan a ver y para quienes no tenían entrada</li><li><strong>Patrocinadores y socios:</strong> prueba de la presencia de su marca en el escenario</li><li><strong>Clips de ponentes:</strong> fragmentos breves que los propios ponentes comparten en LinkedIn: alcance adicional para su conferencia</li><li><strong>Promoción para el año siguiente:</strong> un vídeo resumen que muestra por qué hay que estar</li><li><strong>Formación interna:</strong> ponencias especializadas para compañeros que no pudieron viajar</li></ul>
<h2>¿Vídeo resumen o grabación completa?</h2>
<p>Un <strong>vídeo resumen</strong> condensa la conferencia normalmente en uno a tres minutos: ambiente, mensajes clave, invitados. Para eso suele bastar una cámara. Una <strong>grabación completa</strong> muestra cada ponencia íntegra; entonces merecen la pena dos o tres cámaras, realización en directo y las diapositivas tomadas directamente del ordenador de presentación. Muchos organizadores combinan ambas cosas: de un mismo día de rodaje pueden salir el vídeo resumen, los vídeos de las ponencias y clips breves; lo que necesite lo fijamos en el presupuesto.</p>
<h2>Retransmisión en directo bajo petición</h2>
<p>¿Quiere además retransmitir la conferencia en directo, para participantes en teletrabajo o en otras sedes? Es posible bajo petición. Como la técnica y el esfuerzo dependen mucho de la sala y del programa, no hay precio fijo: recibe una oferta individual.</p>
<h2>Conferencias internacionales</h2>
<p>Fráncfort es una ciudad internacional de congresos y muchos programas se celebran en inglés. Trabajamos en alemán e inglés y entrevistamos a los ponentes en alemán o inglés. Algunos ejemplos son el ESCRS Congress, GITC y la Investment Management Exhibition.</p>
""",
        },
    },
    "/eventfotograf-frankfurt/": {
        "before": {"en": "<h2>Prices</h2>", "es": "<h2>Precios</h2>"}, "rules": False,
        "faq": ["menge", "liefer_foto", "blitz", "entfernen_foto", "region"],
        "mid": {
            "en": """<h2>Typical assignments</h2>
<ul><li><strong>Conferences and congresses:</strong> speakers, panels, audience, sponsor areas</li><li><strong>Award ceremonies and galas:</strong> stage, presentations, group pictures</li><li><strong>Company events:</strong> anniversaries, summer parties, Christmas parties</li><li><strong>Openings and receptions:</strong> guests, venue, details</li><li><strong>Exhibitions:</strong> exhibits, visitors, opening speech</li></ul>
<h2>Photo and video from one team</h2>
<p>If you are planning an event video anyway, it is worth adding the photos at the same time: you have one contact person and a consistent visual style. You receive the photos by the day after the event at the latest and the first video cut within 48 hours of the event – so you have everything for the press release, LinkedIn post and newsletter while the event is still a topic.</p>
<h2>Tips for your event photos</h2>
<ul><li><strong>Send a list of must-have pictures:</strong> Who absolutely has to be in the picture – board, sponsors, guests of honour?</li><li><strong>Plan a group photo:</strong> Five minutes in the programme are enough if everyone knows when and where.</li><li><strong>Think about light:</strong> We photograph with the available light and use flash only in an emergency in very dark rooms – if it disturbs anyone, we switch it off immediately. Well-lit stages and rooms give the best pictures.</li><li><strong>Offer a marker:</strong> A notice or a sticker for guests who do not want to be photographed makes it easier for everyone.</li><li><strong>Clarify the use:</strong> press, website, social media, sponsors – then we choose the right subjects and formats.</li></ul>
<h2>What you use the photos for</h2>
<ul><li>Press release and follow-up report the day after the event</li><li>LinkedIn and Instagram posts, also as a picture series</li><li>Website, newsletter and annual report</li><li>Proof pictures for sponsors and partners (passing them on to third parties is clarified in the quote)</li><li>Pictures for the invitation to the next edition</li></ul>
""",
            "es": """<h2>Encargos habituales</h2>
<ul><li><strong>Conferencias y congresos:</strong> ponentes, mesas redondas, público, zonas de patrocinadores</li><li><strong>Entregas de premios y galas:</strong> escenario, entregas, fotos de grupo</li><li><strong>Eventos de empresa:</strong> aniversarios, fiestas de verano, fiestas de Navidad</li><li><strong>Inauguraciones y recepciones:</strong> invitados, espacio, detalles</li><li><strong>Exposiciones:</strong> piezas, visitantes, discurso inaugural</li></ul>
<h2>Foto y vídeo de un mismo equipo</h2>
<p>Si de todos modos planea un vídeo del evento, merece la pena añadir las fotos a la vez: tiene una sola persona de contacto y un estilo visual coherente. Recibe las fotos, como muy tarde, al día siguiente del evento y el primer montaje del vídeo en un máximo de 48 horas después del evento; así tiene todo para la nota de prensa, la publicación en LinkedIn y el boletín mientras el evento sigue siendo actualidad.</p>
<h2>Consejos para las fotos de su evento</h2>
<ul><li><strong>Envíe una lista de fotos imprescindibles:</strong> ¿Quién tiene que salir sí o sí: junta directiva, patrocinadores, invitados de honor?</li><li><strong>Prevea una foto de grupo:</strong> Cinco minutos en el programa bastan si todos saben cuándo y dónde.</li><li><strong>Piense en la luz:</strong> Fotografiamos con la luz disponible y usamos flash solo en caso de necesidad en salas muy oscuras; si molesta, lo apagamos de inmediato. Los escenarios y salas bien iluminados dan las mejores imágenes.</li><li><strong>Ofrezca un distintivo:</strong> Un aviso o una pegatina para quienes no quieran ser fotografiados lo hace más fácil para todos.</li><li><strong>Aclare el uso:</strong> prensa, web, redes sociales, patrocinadores; así elegimos los motivos y formatos adecuados.</li></ul>
<h2>Para qué usa las fotos</h2>
<ul><li>Nota de prensa y crónica al día siguiente del evento</li><li>Publicaciones en LinkedIn e Instagram, también como serie de imágenes</li><li>Web, boletín e informe anual</li><li>Imágenes justificativas para patrocinadores y socios (la cesión a terceros la aclaramos en el presupuesto)</li><li>Material para la invitación a la siguiente edición</li></ul>
""",
        },
    },
    "/imagefilm-frankfurt/": {
        "before": {"en": "<h2>Prices</h2>", "es": "<h2>Precios</h2>"}, "rules": False,
        "faq": ["abnahme", "sprache", "region"],
        "mid": {
            "en": """<h2>Corporate video, recruiting video or interview – which fits?</h2>
<ul><li><strong>Corporate video:</strong> shows who you are and what sets you apart – for website, trade fair and sales.</li><li><strong>Recruiting video:</strong> shows everyday work from the employees' point of view – for job ads, careers page and social media, vertical format on request.</li><li><strong>Interview video:</strong> lets management, experts or customers speak – credible and efficient to produce.</li><li><strong>Anniversary video:</strong> tells the company's history with the people of today.</li></ul>
<h2>How to prepare the shooting day</h2>
<ul><li><strong>Name one contact person</strong> who opens doors and answers questions on the shooting day.</li><li><strong>Ask for volunteers:</strong> People who like being in front of the camera come across most naturally.</li><li><strong>Obtain consent</strong> from everyone who is recognisable in the film.</li><li><strong>Tidy up the locations:</strong> workplaces, halls, meeting rooms – order shows immediately in the picture.</li><li><strong>Block time slots</strong> so that work continues in the other areas.</li></ul>
<h2>Where the video is used</h2>
<p>A good corporate video works for you for a long time: on the home page and the careers page, at trade fairs, in presentations, in the onboarding of new employees and as short clips on LinkedIn and Instagram. That is why we plan from the start which formats you need – landscape for website and trade fair, vertical for social media, subtitles for videos without sound.</p>
<h2>Why real employees instead of actors?</h2>
<p>Applicants and customers quickly notice whether a film is staged. When your own people show what they do every day, the film becomes credible – and your team recognises itself. Nobody has to learn lines for it: we film real work processes and have conversations instead of scripted interviews. What that looks like in practice is shown in the <a href="{{P:/projekte/recruitingfilm-geiger/}}">case study: recruiting video with real employees</a>.</p>
""",
            "es": """<h2>Vídeo corporativo, de reclutamiento o entrevista: ¿cuál encaja?</h2>
<ul><li><strong>Vídeo corporativo:</strong> muestra quiénes son y qué les distingue, para la web, ferias y ventas.</li><li><strong>Vídeo de reclutamiento:</strong> muestra el día a día desde el punto de vista de los empleados, para ofertas de empleo, página de empleo y redes sociales; formato vertical bajo petición.</li><li><strong>Vídeo de entrevistas:</strong> da la palabra a la dirección, a especialistas o a clientes; creíble y con un esfuerzo de producción razonable.</li><li><strong>Vídeo de aniversario:</strong> cuenta la historia de la empresa con las personas de hoy.</li></ul>
<h2>Cómo preparar el día de rodaje</h2>
<ul><li><strong>Designe una persona de contacto</strong> que abra puertas y resuelva dudas el día del rodaje.</li><li><strong>Pregunte por voluntarios:</strong> Quien se siente cómodo ante la cámara resulta más natural.</li><li><strong>Obtenga los consentimientos</strong> de todas las personas reconocibles en el vídeo.</li><li><strong>Ordene los espacios:</strong> puestos de trabajo, naves, salas de reuniones; el orden se nota enseguida en la imagen.</li><li><strong>Reserve franjas horarias</strong> para que el resto de la actividad continúe.</li></ul>
<h2>Dónde se utiliza el vídeo</h2>
<p>Un buen vídeo de empresa trabaja para usted durante mucho tiempo: en la página de inicio y en la de empleo, en ferias, en presentaciones, en la incorporación de nuevos empleados y como clips breves en LinkedIn e Instagram. Por eso planificamos desde el principio qué formatos necesita: horizontal para web y ferias, vertical para redes sociales, subtítulos para vídeos sin sonido.</p>
<h2>¿Por qué empleados reales en lugar de actores?</h2>
<p>Candidatos y clientes notan enseguida si un vídeo está escenificado. Cuando su propia gente muestra lo que hace cada día, el vídeo resulta creíble y su equipo se reconoce en él. Nadie tiene que aprenderse textos: grabamos procesos de trabajo reales y mantenemos conversaciones en lugar de entrevistas leídas. Cómo es en la práctica lo muestra el <a href="{{P:/projekte/recruitingfilm-geiger/}}">caso práctico: vídeo de reclutamiento con empleados reales</a>.</p>
""",
        },
    },
}

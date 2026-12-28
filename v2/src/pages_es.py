# -*- coding: utf-8 -*-
"""Spanische Fassung der Leistungsseiten, Fallbeispiele und Ratgeber.

Aufbau und Kurzformen wie in pages_en.py. Übersetzung von Claude, noch nicht von einer
Muttersprachlerin gegengelesen (siehe OFFENE_PRUEFSTELLEN.md).
"""

SLUGS = {
    "/eventfilm-frankfurt/": "/es/video-de-eventos-frankfurt/",
    "/konferenz-video-frankfurt/": "/es/video-de-conferencias-frankfurt/",
    "/eventfotograf-frankfurt/": "/es/fotografo-de-eventos-frankfurt/",
    "/imagefilm-frankfurt/": "/es/video-corporativo-frankfurt/",
    "/projekte/konferenz-aufzeichnung-medizin-gipfel/": "/es/proyectos/grabacion-conferencia-cumbre-medica/",
    "/projekte/videodreh-klinik-op/": "/es/proyectos/rodaje-hospital-quirofano/",
    "/projekte/recruitingfilm-geiger/": "/es/proyectos/video-reclutamiento-geiger/",
    "/projekte/interviewfilm-frankfurt-mainufer/": "/es/proyectos/video-entrevista-frankfurt/",
    "/projekte/ausstellungseroeffnung-museum-frankfurt/": "/es/proyectos/inauguracion-exposicion-museo-frankfurt/",
    "/einblicke/eventtag-hinter-den-kulissen/": "/es/entre-bastidores/dia-de-evento/",
    "/projekte/eventfilm-same-day-edit-frankfurt/": "/es/proyectos/video-de-evento-el-mismo-dia-frankfurt/",
    "/ratgeber/interview-video-unternehmen/": "/es/guias/video-entrevista-para-empresas/",
    "/ratgeber/konferenz-filmen-checkliste/": "/es/guias/grabar-una-conferencia-lista/",
    "/ratgeber/eventvideo-verwendungen/": "/es/guias/usos-del-video-de-evento/",
    "/ratgeber/eventfilm-kosten/": "/es/guias/cuanto-cuesta-un-video-de-evento/",
    "/projekte/": "/es/proyectos/",
    "/ratgeber/": "/es/guias/",
}

UI = {
    "home": "Inicio", "projects": "Proyectos", "guides": "Guías", "more": "Seguir leyendo", "faq": "Preguntas frecuentes",
    "vimeo_note": "Al hacer clic, el vídeo se carga desde Vimeo.", "play": "Reproducir vídeo", "book_btn": "Consultar disponibilidad",
    "rating": "<strong>Google: 5,0 de 5 estrellas en 15 reseñas</strong> (a 18.12.2026) · Facebook: 5,0 en 7 reseñas",
    "case": "Caso práctico", "guide": "Guía",
    "projects_title": "Proyectos de vídeo en Fráncfort | Mayorov Media",
    "projects_intro": "Casos prácticos de Fráncfort y Rin-Meno: grabación de conferencias, vídeo de reclutamiento, entrevistas y vídeo de evento el mismo día.",
    "guides_title": "Guías de vídeo de eventos: precios y proceso | Mayorov Media",
    "guides_intro": "Respuestas a las preguntas que organizadores y empresas se hacen antes de un rodaje: precios, proceso y listas de comprobación.",
    "author": ("<aside class=\"author\"><strong>Sobre el autor:</strong> Daniel Mayorov es el fundador de Mayorov Media en Fráncfort y graba "
               "conferencias, eventos de empresa, vídeos corporativos y reportajes de televisión, entre otros para la cadena pública alemana Hessischer Rundfunk "
               "(serie documental «Mittendrin – Flughafen Frankfurt»). Es docente de vídeo en la Deutsche Akademie für Change &amp; Kommunikation (DEACK) "
               "y trabaja en Fráncfort con socios como el fotógrafo de empresa Jens Braune.</aside>"),
    "cta": {
        "event": ("¿Está organizando una conferencia o un evento de empresa en Fráncfort o la región Rin-Meno?",
                  "Envíenos una solicitud sin compromiso con la fecha y el programa: comprobamos la disponibilidad y le enviamos un presupuesto. Paquetes desde {{PRICE:2h}} más IVA (2 horas de rodaje) · primer montaje de vídeo en un máximo de 48 horas después del evento · fotos si lo desea.",
                  "Consultar disponibilidad", "@book", "Pedir presupuesto"),
        "firma": ("¿Quiere mostrar su empresa con las personas que de verdad trabajan en ella?",
                  "Planificamos el día de rodaje con usted para que su actividad no se detenga. Escríbanos brevemente qué tiene en mente.",
                  "Cuéntenos su proyecto", "#kontakt", ""),
    },
}

QUOTES = {
    "vladimir": ("Según nuestra experiencia, Mayorov Media es muy profesional y ofrece una calidad excelente. Totalmente recomendable.", "Vladimir D., reseña de Google (traducida del alemán)"),
    "nikita": ("He trabajado varias veces con Mayorov Media y estoy muy satisfecho. Proyectos interesantes, realización creativa, comunicación fiable: ¡siempre un placer!", "Nikita V., reseña de Google (traducida del alemán)"),
    "yuliya": ("¡Muy profesionales y con resultados estupendos! Un enfoque individual y soluciones llenas de ideas.", "Yuliya M., reseña de Google (traducida del alemán)"),
    "karina": ("¡Fotografías realmente estupendas, entrega y comunicación rápidas!", "Karina S. (KI Park e.V.), reseña de Google (traducida del inglés)"),
    "niclas": ("La colaboración con Daniel Mayorov y su equipo fue excelente. He producido varias veces con Mayorov Media vídeos de reclutamiento para empresas de toda Alemania. Las producciones siempre estuvieron bien planificadas y se realizaron con profesionalidad.", "Niclas B., reseña de Google (traducida del alemán)"),
    "anja": ("Daniel Mayorov se ocupó de mis vídeos de principio a fin. Desde el rodaje hasta encargos más pequeños de montaje y sonido: ¡estupendo!", "Anja H., reseña de Google (traducida del alemán)"),
}

FILMS = {
    "885716472": "Vídeo de evento: CVENT en Spark, Fráncfort",
    "1053796329": "Evento de empresa: fiesta de verano de Gauditours, Fráncfort",
    "1010291924": "Vídeo de evento: inauguración de hotel CommerzReal",
    "987127540": "Vídeo de evento: Brand USA en Gaia Lounge, Fráncfort",
    "850891077": "Showreel de vídeos de eventos – Mayorov Media Fráncfort",
    "1095708301": "Vídeo de conferencia: SER Summit 2025, Fráncfort",
    "866799621": "Vídeo de evento el mismo día: Investment Management Exhibition 2023, Fráncfort",
    "915282007": "Vídeo de congreso: ESCRS Congress, Fráncfort",
    "893516099": "Vídeo de conferencia: GITC – Gulf Investment and Technology Conference 2023",
    "774902431": "Vídeo de conferencia: Commerzbank Innovation Summit",
    "1163336941": "Vídeo de conferencia con entrevistas: Eigenkapitalforum",
    "846428069": "Entre bastidores: fotografía de eventos",
    "954359975": "Vídeo de reclutamiento: Geiger – formación y carrera (16:9)",
    "1064687077": "Vídeo de reclutamiento: personal de enfermería – Rheumazentrum RLP",
    "937465825": "Vídeo corporativo: Capcora",
    "769673585": "Vídeo corporativo: GEW – sindicato alemán de educación",
    "769671330": "Vídeo de reclutamiento: Thinkport GmbH",
    "954360110": "Vídeo de reclutamiento vertical: Geiger – logística de almacén (9:16)",
    "1019813680": "Evento de empresa: Geiger Wiesn",
    "490733983": "Vídeo científico: Magic Targets for Paul Ehrlich’s Magic Bullets – fbb biomed (parte de Fráncfort)",
    "777942527": "Teaser de exposición: «STREIT» – Museum für Kommunikation Frankfurt",
    "480902768": "Tráiler de exposición: Museum für Kommunikation Frankfurt",
    "751280973": "Vídeo de evento: Investment Management Exhibition 2022, Fráncfort",
    "891442064": "Documental de TV: Mittendrin – aeropuerto de Fráncfort, pintores de aviones (Hessischer Rundfunk)",
    "790785844": "Entre bastidores: así se hace un show (versión corta)",
    "783682791": "Entre bastidores: así se hace un show",
    "718310627": "Vídeo de evento: final de copa en el Carl-Benz-Stadion, Mannheim",
}

PAGES = {}

PAGES["/eventfilm-frankfurt/"] = {
    "kicker": "Servicio", "h1": "Vídeo de eventos en Fráncfort",
    "title": "Vídeo de eventos en Fráncfort: primer montaje en 48 h | Mayorov Media",
    "desc": "Vídeos de conferencias, eventos de empresa y celebraciones en Fráncfort y Rin-Meno. Paquetes fijos desde {{PRICE:2h}} más IVA, primer montaje de vídeo en un máximo de 48 horas después del evento.",
    "faq": [],
    "html": r"""<p class="intro">¿Está organizando un evento en Fráncfort o en la región Rin-Meno y quiere después un vídeo que muestre cómo fue? Acompañamos con la cámara conferencias, fiestas de empresa, aniversarios y eventos de tarde-noche y entregamos el primer montaje de vídeo en un máximo de 48 horas después del evento, a precio fijo.</p>
<h2>Lo que usted gana</h2>
<ul><li><strong>Rápido:</strong> primer montaje de vídeo en un máximo de 48 horas después del evento, mientras todavía se habla de él. Un montaje el mismo día es posible bajo petición; consúltenos con antelación.</li><li><strong>Previsible:</strong> tres paquetes con precio fijo según el tiempo de rodaje en lugar de partes de horas.</li><li><strong>De Fráncfort:</strong> estamos cerca y conocemos muchos espacios para eventos de la región por producciones anteriores.</li></ul>
<h2>Qué grabamos</h2>
<ul><li>Discursos, ponencias principales y puntos del programa</li><li>Ambiente, invitados y networking</li><li>Entrevistas breves con invitados, ponentes o dirección (bajo petición)</li><li>Detalles: espacio, imagen de marca, catering, patrocinadores</li><li>Eventos deportivos, por ejemplo una final de copa en el estadio</li></ul>
<h2>Cómo funciona</h2>
<ul><li><strong>1. Solicitud sin compromiso:</strong> Su solicitud no es vinculante: comprobamos la disponibilidad y le enviamos un presupuesto; el encargo solo se formaliza cuando usted confirma el presupuesto.</li><li><strong>2. Breve conversación previa:</strong> objetivo, programa, personas importantes.</li><li><strong>3. Día del evento:</strong> llegamos antes que los invitados y grabamos con discreción.</li><li><strong>4. Primer montaje de vídeo en un máximo de 48 horas después del evento:</strong> como enlace para verlo.</li><li><strong>5. Ajustes finales:</strong> rondas de correcciones según el paquete y, después, los formatos acordados (vertical para redes sociales bajo petición).</li></ul>
<h2>Paquetes</h2>
<p>Paquetes desde {{PRICE:2h}} (2 horas de rodaje) hasta {{PRICE:8h}} (8 horas de rodaje), todos los precios más IVA. Si su evento dura más, puede solicitar horas adicionales. Todos los detalles y ejemplos de cálculo están en nuestra <a href="{{P:/ratgeber/eventfilm-kosten/}}">guía «¿Cuánto cuesta un vídeo de evento?»</a> y en nuestra <a href="{{ROOT}}es/precios/">página de precios</a>.</p>
<h3>Vídeos de referencia</h3>
<div class="vgrid">{{VID:885716472}}{{VID:1053796329}}{{VID:1010291924}}{{VID:987127540}}{{VID:718310627}}{{VID:850891077}}</div>
<p>Bajo petición, puede ser aún más rápido: en la Investment Management Exhibition 2023 de Fráncfort el vídeo estuvo listo el mismo día; véase el <a href="{{P:/projekte/eventfilm-same-day-edit-frankfurt/}}">caso práctico «Vídeo de evento el mismo día»</a>.</p>
<p>{{RATING}}</p>
{{Q:vladimir}}
{{Q:nikita}}
""",
}

PAGES["/konferenz-video-frankfurt/"] = {
    "kicker": "Servicio", "h1": "Grabación de conferencias",
    "title": "Grabación de conferencias en Fráncfort | Mayorov Media",
    "desc": "Grabación de conferencias en Fráncfort: vídeo resumen a precio de paquete; grabación completa de ponencias con varias cámaras, diapositivas en imagen y sonido de la mesa de sala con presupuesto individual.",
    "faq": [["¿Necesitamos varias cámaras?", "Para un vídeo resumen suele bastar una. Para ponencias completas es mucho mejor contar con dos o tres cámaras y las diapositivas directamente en la imagen."],
            ["¿Qué necesitan de los técnicos de la sala?", "Un lugar fijo para el plano general, una salida de diapositivas (HDMI o SDI) y una señal de audio de la mesa de sala."],
            ["¿Y si un ponente no quiere ser grabado?", "Entonces dejamos de grabar en ese punto del programa o mostramos solo las diapositivas."]],
    "html": r"""<p class="intro">Las ponencias, las mesas redondas y las keynotes son el capital de una conferencia, siempre que estén bien grabadas. Según el objetivo, trabajamos con una cámara para el vídeo resumen o con hasta tres cámaras, realización en directo y las diapositivas directamente desde el ordenador de la presentación para la grabación completa; el sonido lo tomamos de la mesa de sala. Así se obtienen vídeos de ponencias que puede publicar sin una larga posproducción.</p>
<h2>Lo que usted gana</h2>
<ul><li><strong>Diapositivas legibles:</strong> directamente del ordenador de la presentación, no filmadas de la pantalla.</li><li><strong>Sonido limpio:</strong> de la mesa de sala, no del ambiente.</li><li><strong>Varios usos:</strong> de un día de rodaje pueden salir ponencias completas, un vídeo resumen y clips de ponentes; lo que necesita lo fijamos en el presupuesto.</li></ul>
<h2>Qué grabamos</h2>
<ul><li>Keynotes y ponencias con diapositivas</li><li>Mesas redondas y debates con varias personas</li><li>Preguntas del público</li><li>Entrevistas breves con ponentes al margen de la conferencia (bajo petición)</li><li>Vídeo resumen y clips de ponentes para LinkedIn</li></ul>
<h2>Cómo funciona</h2>
<ul><li><strong>1. Conversación previa:</strong> programa, objetivo, técnica de sala (lista en nuestra <a href="{{P:/ratgeber/konferenz-filmen-checkliste/}}">guía «Grabar una conferencia: lista de comprobación»</a>).</li><li><strong>2. Coordinación con los técnicos de la sala:</strong> posiciones de cámara, salida de diapositivas, señal de audio.</li><li><strong>3. Día de la conferencia:</strong> montaje antes del inicio del programa y rodaje; en grabaciones completas, con realización en directo.</li><li><strong>4. Entrega:</strong> primer montaje del vídeo resumen en un máximo de 48 horas después del evento; el plazo de entrega de las grabaciones completas de ponencias lo fijamos en el presupuesto.</li></ul>
<h2>Paquetes</h2>
<p><strong>Vídeo resumen de su conferencia:</strong> con nuestros paquetes de evento, 2, 4 u 8 horas de rodaje desde {{PRICE:2h}} más IVA; para un día entero de conferencia, por ejemplo, el paquete de día completo por {{PRICE:8h}}. <strong>Grabación completa de todas las ponencias, ponencias sueltas, varias cámaras con realización en directo, escenarios paralelos o retransmisión en directo:</strong> presupuesto individual. Detalles en nuestra <a href="{{P:/ratgeber/eventfilm-kosten/}}">guía «¿Cuánto cuesta un vídeo de evento?»</a>.</p>
<h3>Vídeos de referencia</h3>
<div class="vgrid">{{VID:1095708301}}{{VID:866799621}}{{VID:915282007}}{{VID:893516099}}{{VID:774902431}}{{VID:1163336941}}</div>
<p>Para congresos especializados con entrevistas breves: «Eigenkapitalforum con entrevistas» muestra cómo se combinan ponencias y entrevistas breves en un solo vídeo.</p>
<p>{{RATING}}</p>
{{Q:yuliya}}
{{Q:vladimir}}
<h2>Preguntas frecuentes</h2>
<h3>¿Necesitamos varias cámaras?</h3>
<p>Para un vídeo resumen suele bastar una. Para ponencias completas es mucho mejor contar con dos o tres cámaras y las diapositivas directamente en la imagen.</p>
<h3>¿Qué necesitan de los técnicos de la sala?</h3>
<p>Un lugar fijo para el plano general, una salida de diapositivas (HDMI o SDI) y una señal de audio de la mesa de sala.</p>
<h3>¿Y si un ponente no quiere ser grabado?</h3>
<p>Entonces dejamos de grabar en ese punto del programa o mostramos solo las diapositivas.</p>
""",
}

PAGES["/eventfotograf-frankfurt/"] = {
    "kicker": "Servicio", "h1": "Fotógrafo de eventos en Fráncfort",
    "title": "Fotógrafo de eventos en Fráncfort | Mayorov Media",
    "desc": "Fotografía de conferencias y eventos de empresa en Fráncfort: escenario, público, networking y detalles, con entrega ordenada y editada.",
    "faq": [["¿Cómo podemos usar las fotos?", "Los derechos de uso están incluidos para redes sociales, su web, la comunicación interna y la promoción de su próximo evento. Los medios de pago (paid media), TV/cine o la cesión a terceros los aclaramos en el presupuesto."],
            ["¿Qué pasa con los invitados que no quieren ser fotografiados?", "Nos fijamos en los distintivos y dejamos fuera a esas personas."]],
    "html": r"""<p class="intro">Las buenas fotos de un evento no solo muestran quién estuvo en el escenario, sino también cómo reaccionó el público. Fotografiamos el escenario, a los invitados, el networking y los detalles y entregamos las imágenes editadas en una galería de descarga, listas para prensa, web y patrocinadores.</p>
<h2>Lo que usted gana</h2>
<ul><li><strong>Ordenadas:</strong> imágenes por puntos del programa, para que prensa y redes sociales encuentren enseguida la adecuada.</li><li><strong>Discreción:</strong> fotografiamos desde las filas, sin molestar a ponentes ni invitados.</li><li><strong>Combinables:</strong> foto y vídeo de un mismo equipo, una sola persona de contacto.</li></ul>
<h2>Qué fotografiamos</h2>
<ul><li>Ponentes, mesas redondas y entregas de premios</li><li>Público y reacciones</li><li>Networking y pausas</li><li>Patrocinadores, stands e imagen de marca</li><li>Espacio y detalles</li></ul>
<h2>Cómo funciona</h2>
<ul><li><strong>1. Conversación previa:</strong> programa y lista de tomas (¿quién tiene que salir sí o sí?).</li><li><strong>2. Día del evento:</strong> fotos durante el tiempo contratado.</li><li><strong>3. Edición:</strong> selección, color, encuadre.</li><li><strong>4. Entrega:</strong> las fotos editadas en calidad web y de impresión en una galería de descarga, como muy tarde al día siguiente del evento.</li></ul>
<h2>Precios</h2>
<p>Ofrecemos las fotos de eventos como complemento a nuestros paquetes de vídeo: 40 fotos editadas por {{PRICE:photos}} más IVA, entregadas como muy tarde al día siguiente del evento. ¿Solo necesita fotos sin vídeo o más de 40 imágenes? Le preparamos un presupuesto individual.</p>
<h3>Entre bastidores</h3>
<div class="vgrid">{{VID:846428069}}</div>
<p>{{RATING}}</p>
{{Q:karina}}
{{Q:yuliya}}
<h2>Preguntas frecuentes</h2>
<h3>¿Cómo podemos usar las fotos?</h3>
<p>Los derechos de uso están incluidos para redes sociales, su web, la comunicación interna y la promoción de su próximo evento. Los medios de pago (paid media), TV/cine o la cesión a terceros los aclaramos en el presupuesto.</p>
<h3>¿Qué pasa con los invitados que no quieren ser fotografiados?</h3>
<p>Nos fijamos en los distintivos y dejamos fuera a esas personas.</p>
""",
}

PAGES["/imagefilm-frankfurt/"] = {
    "kicker": "Servicio", "h1": "Vídeo corporativo y de reclutamiento",
    "title": "Vídeo corporativo en Fráncfort | Mayorov Media",
    "desc": "Vídeos corporativos con sus empleados reales: en la oficina, en la nave, en la empresa. Planificamos el rodaje para que su actividad no se detenga.",
    "faq": [["¿Tienen que actuar nuestros empleados?", "No. Mostramos acciones reales y mantenemos conversaciones, en lugar de hacer que se aprendan textos de memoria."]],
    "html": r"""<p class="intro">Un vídeo corporativo funciona cuando muestra a las personas que de verdad trabajan en su empresa. Planificamos el día de rodaje junto con usted, acompañamos a su equipo ante la cámara y grabamos de forma que la actividad pueda continuar.</p>
<h2>Lo que usted gana</h2>
<ul><li><strong>Real en lugar de posado:</strong> sus empleados, sus espacios, sus procesos.</li><li><strong>Sin parones:</strong> plan de rodaje con franjas horarias fijas por área.</li><li><strong>Más que un vídeo:</strong> de un día de rodaje pueden salir, además del vídeo principal, clips cortos y fotos para redes sociales y ofertas de empleo; lo que necesita lo fijamos en el presupuesto.</li></ul>
<h2>Para qué nos contratan las empresas</h2>
<ul><li>Vídeo corporativo para web y ferias</li><li>Vídeo de reclutamiento para ofertas de empleo y página de empleo</li><li>Entrevistas con dirección y empleados</li><li>Vídeos de aniversario</li><li>Clips cortos para LinkedIn e Instagram</li></ul>
<h2>Cómo funciona</h2>
<ul><li><strong>1. Concepto:</strong> mensaje, público objetivo, localizaciones, personas.</li><li><strong>2. Plan de rodaje:</strong> franjas horarias por área, personas de contacto, voluntarios ante la cámara.</li><li><strong>3. Día de rodaje:</strong> entrevistas, escenas de trabajo, planos de recurso.</li><li><strong>4. Montaje y correcciones:</strong> primer montaje, revisión, formatos finales.</li></ul>
<h2>Precios</h2>
<p>Los vídeos corporativos y de reclutamiento los calculamos de forma individual. <a href="{{ROOT}}es/reservar/?leistung=imagefilm">Cuéntenos su proyecto</a> y recibirá un presupuesto individual con precio fijo y plazo de entrega.</p>
<h3>Vídeos de referencia</h3>
<div class="vgrid">{{VID:954359975}}{{VID:1064687077}}{{VID:937465825}}{{VID:769673585}}{{VID:769671330}}</div>
<p>Bajo petición, los vídeos de reclutamiento también existen en formato vertical para Instagram y TikTok, por ejemplo Geiger, logística de almacén (<a href="https://vimeo.com/954360110" target="_blank" rel="noopener">vídeo en Vimeo</a>).</p>
<p>{{RATING}}</p>
{{Q:niclas}}
{{Q:anja}}
<h2>Preguntas frecuentes</h2>
<h3>¿Tienen que actuar nuestros empleados?</h3>
<p>No. Mostramos acciones reales y mantenemos conversaciones, en lugar de hacer que se aprendan textos de memoria.</p>
""",
}

PAGES["/projekte/konferenz-aufzeichnung-medizin-gipfel/"] = {
    "kicker": "Conferencia y grabación", "h1": "Cumbre médica grabada con tres cámaras y realización en directo",
    "title": "Grabar una conferencia con 3 cámaras | Mayorov Media",
    "desc": "Informe de proyecto: cumbre médica de dos días con tres cámaras, mezclador de vídeo y diapositivas en imagen, con plano de cámaras y fotos del montaje.",
    "faq": [],
    "html": r"""<p class="intro">Una sala con lámparas de araña, dos pantallas LED, un atril, cuatro sillones para la mesa redonda y un programa muy ajustado: en un congreso especializado cada intervención tiene que quedar bien en imagen, porque las ponencias se van a seguir utilizando después.</p>
<p class="glance"><strong>De un vistazo:</strong> 2 días · 3 cámaras · realización en directo en la sala · diapositivas directamente del ordenador de la presentación</p>
<dl class="facts"><dt>Evento</dt><dd>Heart Failure and CKD Management Summit</dd><dt>Servicio</dt><dd>3 cámaras, mezclador de vídeo, grabación</dd><dt>Resultado</dt><dd>Grabaciones de las ponencias</dd></dl>
{{FIG:konferenz-buehne-led-waende.jpg|Antes de empezar el programa: imágenes de prueba en las dos pantallas LED, escenario con atril y sillones.}}
<h3>Vídeos de congresos de otros proyectos</h3>
<div class="vgrid">{{VID:915282007}}</div>
<p>De la cumbre no hay ninguna grabación publicada; este artículo es una mirada técnica al montaje multicámara.</p>
<h2>El encargo</h2>
<p>El organizador quería grabar las ponencias y mesas redondas del «Heart Failure and CKD Management Summit» de modo que después funcionaran como vídeos terminados sin gran esfuerzo: ponente en imagen, diapositivas legibles, sonido directo de la mesa de sala.</p>
<p>A diferencia de un vídeo corporativo, no hay segunda oportunidad. Una ponencia ocurre una sola vez: quien en ese momento tiene la imagen equivocada pierde el mensaje.</p>
<h2>El reto</h2>
<p><strong>Luz:</strong> las pantallas LED junto al escenario son mucho más luminosas que las caras de los ponentes. Si se expone para la pantalla, las personas desaparecen; si se expone para las personas, la pantalla queda blanca.</p>
<p><strong>Formatos cambiantes:</strong> ponencia individual en el atril, luego una mesa redonda con varias personas en sillones, luego preguntas del público. Cada formato necesita un encuadre distinto.</p>
<p><strong>Diapositivas:</strong> las presentaciones filmadas de la pantalla casi siempre salen borrosas y parpadean.</p>
<div class="figs">{{FIG:konferenz-hauptkamera-kontrollmonitor.jpg|Vista del escenario por encima de la cámara principal con monitor de control.}}{{FIG:konferenz-bildmischer-multiview.jpg|Multiview en el mezclador de vídeo: todas las cámaras de un vistazo.}}</div>
<h2>Nuestra solución</h2>
<p>Trabajamos con <strong>tres cámaras</strong>: un plano general desde atrás, una cámara con teleobjetivo sobre el atril y una tercera lateral para la mesa redonda y el público. Todas llegaban a un pequeño control de realización junto al escenario, donde un <strong>mezclador de vídeo</strong> corta en directo entre los planos. En el multiview el realizador ve todas las cámaras a la vez.</p>
<p>Las diapositivas no las filmamos de la pantalla, sino que las llevamos al mezclador como señal desde el ordenador de la presentación. Así, ponente y diapositiva aparecen uno junto a otro, o la imagen pasa por completo a la diapositiva cuando hay un gráfico. El sonido lo tomamos de la mesa de sala.</p>
<p>Antes de empezar el programa había imágenes de prueba en las dos pantallas LED: con ellas se ajustan el brillo y el color de las pantallas a las cámaras.</p>
{{FIG:kameraplan-konferenz-drei-kameras.png|Así estaban repartidas las cámaras y la realización en la sala (esquema, rótulos en alemán).}}
<h2>El resultado</h2>
<p>Como el montaje ya se hace en directo en el mezclador, las ponencias están disponibles como grabaciones terminadas poco después del evento. En la posproducción solo se añaden títulos, logotipos y la exportación.</p>
<h2>Consejo para organizadores</h2>
<p>Planifique la posición de las cámaras junto con los técnicos de la sala y no el mismo día del evento. El plano general necesita un lugar fijo con visión despejada. Y pregunte por una salida de diapositivas (HDMI o SDI) en la mesa de control: es la medida más barata para conseguir vídeos de ponencias mucho mejores.</p>
{{FIG:konferenz-regie-neben-buehne.jpg|La realización junto al escenario: aquí se monta en directo.}}
""",
}

PAGES["/projekte/videodreh-klinik-op/"] = {
    "kicker": "Medicina y entrevista", "h1": "Rodaje en un hospital: entrevistas e imágenes de quirófano en plena actividad",
    "title": "Rodaje en hospital y quirófano: caso práctico | Mayorov Media",
    "desc": "Entrevistas con médicas y médicos, imágenes en quirófano con robótica: así grabamos en áreas sensibles de un hospital, con calma, limpieza y buena luz.",
    "faq": [],
    "html": r"""<p class="intro">En un quirófano rigen normas distintas a las de cualquier otra localización: bata, gorro, calzas, zonas fijas. Aun así, el vídeo necesita imágenes que muestren lo especial que ocurre allí.</p>
<p class="glance"><strong>De un vistazo:</strong> entrevistas en dos sets · imágenes en quirófano con robótica · ropa de protección completa</p>
<dl class="facts"><dt>Lugar</dt><dd>Hospital universitario</dd><dt>Encargo</dt><dd>Entrevistas e imágenes para un vídeo especializado</dd><dt>Particularidad</dt><dd>Rodaje con el quirófano en funcionamiento</dd></dl>
{{FIG:klinik-interview-set-flur.jpg|Set de entrevista en el pasillo: luz suave, profundidad al fondo.}}
<h2>El encargo</h2>
<p>Para un vídeo sobre un área clínica teníamos que entrevistar a médicas y médicos y mostrar el día a día: el quirófano con tecnología asistida por robot, los monitores, el trabajo en equipo.</p>
<h2>El reto</h2>
<p><strong>La higiene y los procedimientos tienen prioridad.</strong> El equipo no puede estorbar ni tocar superficies estériles. En el quirófano no cabe un gran montaje de iluminación.</p>
<p><strong>Luz difícil:</strong> en el quirófano se mezclan la luz azul de la sala, monitores muy luminosos y lámparas quirúrgicas puntuales. Para los tonos de piel es la combinación más difícil imaginable.</p>
<p><strong>Poco tiempo:</strong> las médicas y los médicos apenas tienen tiempo en su jornada.</p>
<div class="figs">{{FIG:klinik-op-robotik.jpg|Operación asistida por robot: la luz azul de la sala se usa a propósito como recurso de estilo.}}{{FIG:klinik-interview-behandlungsraum.jpg|Segunda entrevista en la sala de tratamiento, con equipos médicos al fondo.}}</div>
<h2>Nuestra solución</h2>
<p>Montamos las entrevistas <strong>fuera del quirófano</strong>: en una sala de tratamiento con equipos médicos al fondo y en un pasillo luminoso con mucha profundidad. La luz estaba lista antes de que llegaran los entrevistados. Nuestro montaje habitual se ve en el esquema de la <a href="{{P:/ratgeber/interview-video-unternehmen/}}">guía «Vídeo de entrevistas para empresas»</a>.</p>
<p>En el propio quirófano trabajamos con equipo ligero y aprovechamos la luz existente. En lugar de combatir la luz azul de la sala, la convertimos en recurso de estilo: resalta los monitores y la robótica y deja claro de inmediato dónde estamos.</p>
<p>Nuestro equipo llevó la ropa de protección completa.</p>
<h2>El resultado</h2>
<p>Entrevistas tranquilas y bien iluminadas e imágenes del quirófano que muestran el nivel técnico del área, sin interrumpir la actividad del hospital.</p>
<h2>Consejo para hospitales y asociaciones</h2>
<p>Aclare pronto quién concede el permiso de rodaje (dirección del hospital, prensa, higiene). Los pacientes solo pueden ser reconocibles con consentimiento por escrito; en caso de duda mostramos manos, monitores y equipos en lugar de rostros. Y planifique las entrevistas como citas fijas con margen, no «entre una cosa y otra».</p>
{{FIG:klinik-kamerateam-schutzkleidung.jpg|En la zona de quirófano la ropa de protección completa es obligatoria, también para el equipo de cámara.}}
""",
}

PAGES["/projekte/recruitingfilm-geiger/"] = {
    "kicker": "Reclutamiento y marca empleadora", "h1": "Vídeo de reclutamiento con empleados reales: almacén, taller y oficina en un día de rodaje",
    "title": "Vídeo de reclutamiento con empleados | Mayorov Media",
    "desc": "Informe de proyecto: vídeo de reclutamiento para Geiger con empleados reales, en el almacén, el taller y la oficina, en horizontal y en vertical.",
    "faq": [],
    "html": r"""<p class="intro">Un buen vídeo corporativo no muestra fotos de archivo con los colores de la empresa, sino a las personas que de verdad trabajan allí. Para ello el equipo tiene que sentirse cómodo ante la cámara, y aun así el set debe tener un aspecto profesional.</p>
<p class="glance"><strong>De un vistazo:</strong> varias localizaciones dentro de la empresa · empleados reales en lugar de actores · iluminación grande y gimbal</p>
<dl class="facts"><dt>Cliente</dt><dd>Alois Geiger Söhne, Aschaffenburg<span class="facts-sub">Mayorista de madera, suelos de madera y revestimientos de suelo, desde hace más de 165 años, seis sedes</span></dd><dt>Alcance</dt><dd>Localizaciones: oficina, almacén, taller, sala de descanso, flota de vehículos</dd><dt>Equipo</dt><dd>Dirección, cámara, iluminación, sonido, gimbal, montaje, etalonaje</dd></dl>
{{FIG:imagefilm-dreh-buero.jpg|Escena en la oficina: fuentes de luz grandes y suaves hacen el espacio luminoso y agradable.}}
<h3>El vídeo del proyecto</h3>
<div class="vgrid">{{VID:954359975}}{{VID:954360110}}</div>
<h3>Otro vídeo para Geiger</h3>
<div class="vgrid">{{VID:1019813680}}</div>
<p>Del mismo proyecto proceden la versión horizontal y la versión vertical para logística de almacén.</p>
<h2>El encargo</h2>
<p>Alois Geiger Söhne GmbH &amp; Co. KG, con sede central en Aschaffenburg, es mayorista de madera, suelos de madera, revestimientos textiles y elásticos y sus accesorios desde hace más de 165 años, con unos 10.000 productos y seis sedes. Geiger quería un vídeo de reclutamiento que mostrara cómo trabaja la empresa: desde el almacén y el taller hasta la oficina y la pausa con los compañeros. El objetivo: atraer candidatas y candidatos para formación profesional, estudios duales y logística de almacén.</p>
<h2>El reto</h2>
<p><strong>Personas sin experiencia ante la cámara:</strong> quien se pone por primera vez delante de una cámara con luces y equipo se queda rígido enseguida.</p>
<p><strong>Muchos lugares:</strong> almacén de gran altura, taller, oficina, sala de descanso, flota de vehículos. Cada lugar tiene una luz distinta y procesos que deben seguir funcionando.</p>
<p><strong>Naves grandes:</strong> con luz fluorescente y estanterías altas, las imágenes quedan enseguida planas y grises.</p>
<div class="figs">{{FIG:recruitingfilm-lager-regalgang.jpg|En el almacén: la profundidad de los pasillos da espacio a la imagen.}}{{FIG:recruitingfilm-gimbal-fuhrpark.jpg|Con el gimbal en la flota de vehículos: movimiento sin temblores.}}</div>
<h2>Nuestra solución</h2>
<p>Preparamos cada escena <strong>junto con los empleados</strong>: explicar brevemente qué va a pasar, repasarlo una vez sin cámara y después grabar. Las acciones pequeñas y reales –una conversación en la mesa, una partida de futbolín, el recorrido con la barredora– resultan más naturales que las poses.</p>
<p>En la oficina trabajamos con fuentes de luz grandes y suaves para que el espacio se vea luminoso y agradable. Para dar movimiento a la imagen usamos un gimbal y en la nave aprovechamos la profundidad de los pasillos.</p>
<h2>El resultado</h2>
<p>Un vídeo con caras reales y lugares reales que muestra la empresa tal como la conocerían candidatos y clientes.</p>
<p>De un día de rodaje salieron un vídeo de reclutamiento en horizontal (54 segundos) para la web y la página de empleo y clips cortos en vertical para distintos puestos, por ejemplo logística de almacén (35 segundos), listos para Instagram, TikTok y ofertas de empleo.</p>
<h2>Consejo para empresas</h2>
<p>Pregunte antes en el equipo quién quiere participar: los voluntarios siempre quedan mejor ante la cámara que los compañeros a quienes se ha obligado. Y designe por cada área a una persona de contacto que sepa cuándo funciona cada máquina.</p>
{{FIG:recruitingfilm-handkamera-halle.jpg|Cámara en mano con monitor en la nave de producción.}}
""",
}

PAGES["/projekte/interviewfilm-frankfurt-mainufer/"] = {
    "kicker": "Entrevista y retrato", "h1": "Vídeo de entrevistas en Fráncfort: orilla del Meno en exteriores, sala histórica en interiores",
    "title": "Vídeo de entrevistas en Fráncfort | Mayorov Media",
    "desc": "La parte de Fráncfort de un vídeo científico sobre Paul Ehrlich: conversación a orillas del Meno y entrevista sentada en una sala histórica.",
    "faq": [],
    "html": r"""<p class="intro">Un vídeo de entrevistas cobra vida cuando alterna dos mundos visuales: fuera, abierto y en movimiento; dentro, tranquilo y concentrado. Fráncfort ofrece con la orilla del Meno el escenario adecuado.</p>
<p class="glance"><strong>De un vistazo:</strong> dos localizaciones · exteriores junto al Meno · entrevista sentada con luz lateral · parte de un vídeo científico de 6 minutos</p>
<dl class="facts"><dt>Lugar</dt><dd>Orilla del Meno e interior, Fráncfort</dd><dt>Fecha</dt><dd>Vídeo publicado el 14.12.2020</dd><dt>Encargo</dt><dd>Parte de Fráncfort del vídeo científico «Magic Targets for Paul Ehrlich’s Magic Bullets» (fbb biomed)</dd><dt>Formato</dt><dd>Escena exterior más entrevista sentada, vídeo completo de 6:09 minutos</dd></dl>
{{FIG:interviewfilm-sitzinterview.jpg|Fotograma del vídeo terminado: la entrevista sentada con luz lateral.}}
<h3>El vídeo del proyecto</h3>
<div class="vgrid">{{VID:490733983}}</div>
<p>Mayorov Media rodó la parte de Fráncfort de este vídeo científico.</p>
<h2>El encargo</h2>
<p>Para un vídeo científico sobre Paul Ehrlich y su idea de las «balas mágicas» (medicamentos de acción dirigida) teníamos que rodar la parte de Fráncfort: una conversación entre dos personas a orillas del Meno y una entrevista clásica en una sala con vínculo histórico. Paul Ehrlich investigó durante muchos años en Fráncfort; por eso la localización forma parte de la historia.</p>
<h2>El reto</h2>
<p><strong>Sonido en exteriores:</strong> el viento, el tráfico y el agua dificultan el sonido al aire libre.</p>
<p><strong>Luz cambiante:</strong> fuera, el sol y las nubes cambian rápido, y aun así la escena tiene que encajar en el montaje.</p>
<h2>Nuestra solución</h2>
<p>En la orilla del Meno grabamos a los dos interlocutores junto a la barandilla, mirando al río, desde varias perspectivas para disponer de variantes en el montaje. Para el sonido en exteriores, los micrófonos inalámbricos con protección contra el viento son lo habitual.</p>
<p>La entrevista sentada en interiores la planteamos a propósito más oscura y tranquila: una luz lateral, mucho espacio al fondo y el retrato en la pared como referencia al tema.</p>
<h2>El resultado</h2>
<p>Dos mundos visuales en un solo vídeo. Precisamente ese cambio mantiene la atención del espectador en un vídeo científico de seis minutos. El fotograma de arriba muestra la entrevista terminada.</p>
{{FIG:interviewfilm-mainufer-frankfurt.jpg|Rodaje a orillas del Meno: dos interlocutores junto a la barandilla, la cámara a la altura de los ojos.}}
""",
}

PAGES["/projekte/ausstellungseroeffnung-museum-frankfurt/"] = {
    "kicker": "Cultura e inauguración", "h1": "Grabar la inauguración de una exposición en un museo: vestíbulo, discursos y piezas sin luz adicional",
    "title": "Grabar la inauguración de una exposición | Mayorov Media",
    "desc": "Vestíbulo lleno, salas oscuras: cómo grabamos la inauguración de «STREIT. Eine Annäherung» en el Museum für Kommunikation de Fráncfort.",
    "faq": [],
    "html": r"""<p class="intro">En la inauguración de una exposición todo ocurre a la vez: discursos en el vestíbulo, invitados en las salas, piezas que piden una explicación. El vídeo debe mostrar ambas cosas: el acontecimiento y el contenido.</p>
<p class="glance"><strong>De un vistazo:</strong> exposición grabada con antelación · inauguración acompañada sin luz adicional</p>
<dl class="facts"><dt>Lugar</dt><dd>Museum für Kommunikation Frankfurt</dd><dt>Exposición</dt><dd>«STREIT. Eine Annäherung»</dd><dt>Entrega</dt><dd>Teaser de la exposición (1:33)</dd></dl>
{{FIG:ausstellungseroeffnung-foyer.jpg|Vestíbulo lleno en la inauguración: grabar discursos sin luz adicional.}}
<h3>El vídeo del proyecto</h3>
<div class="vgrid">{{VID:777942527}}</div>
<h3>Otro vídeo para el museo</h3>
<div class="vgrid">{{VID:480902768}}</div>
<h2>El reto</h2>
<p>Un vestíbulo lleno y, además, salas de exposición con focos sobre las piezas. Con una iluminación grande destruiríamos el ambiente y molestaríamos a los invitados.</p>
<p>La exposición vive de textos y objetos. En el vídeo tienen que ser legibles y comprensibles sin que se convierta en una visita guiada.</p>
<h2>Nuestra solución</h2>
<p>Las salas de la exposición las grabamos <strong>con calma</strong>: cámara sobre trípode, movimientos lentos, detalles de los objetos y de los textos de pared. En la inauguración acompañamos después el acontecimiento: discursos, rostros, conversaciones.</p>
<p>Se grabó sin luz adicional para conservar la atmósfera.</p>
<div class="figs">{{FIG:ausstellung-titel-im-raum.jpg|El título de la exposición en la sala.}}{{FIG:ausstellung-exponate-spotlicht.jpg|Piezas bajo los focos: movimientos lentos desde el trípode.}}</div>
<h2>El resultado</h2>
<p>Imágenes que dan ganas de visitar la exposición y que, al mismo tiempo, conservan la noche de la inauguración.</p>
""",
}

PAGES["/einblicke/eventtag-hinter-den-kulissen/"] = {
    "kicker": "Entre bastidores", "h1": "Así es un día de evento con nosotros: del carro de transporte al montaje en el lugar",
    "title": "Vídeo de evento: así es un día de rodaje | Mayorov Media",
    "desc": "Preparar el equipo, montar, grabar y editar durante el propio evento: una mirada sincera entre bastidores de un día de evento con Mayorov Media.",
    "faq": [],
    "html": r"""<p class="intro">Un día de evento no empieza con la primera ponencia, sino la tarde anterior, con un carro de transporte lleno. Una mirada a lo que los clientes normalmente no ven.</p>
<p class="glance"><strong>De un vistazo:</strong> proceso en cuatro pasos · puesto de montaje en el propio espacio bajo petición · primer montaje de vídeo en un máximo de 48 horas</p>
<dl class="facts"><dt>Para quién</dt><dd>Organizadores que quieren saber qué pasa el día del evento</dd><dt>Plazo de entrega</dt><dd>Primer montaje de vídeo en un máximo de 48 horas después del evento; fotos contratadas, como muy tarde al día siguiente del evento</dd><dt>Correcciones</dt><dd>según el paquete: ninguna, 2 o 3 rondas</dd></dl>
{{FIG:eventtag-transportwagen-equipment.jpg|La tarde anterior: todo va en un solo carro.}}
<h3>Nuestro equipo trabajando</h3>
<div class="vgrid">{{VID:562393646}}{{VID:783682791}}{{VID:846428069}}</div>
<p>El making-of del show de Ceratizit y «Así se hace un show» muestran a nuestro equipo durante la producción de un show; el tercer clip nos muestra fotografiando un evento.</p>
<h2>La tarde anterior: preparar el equipo</h2>
<p>Cámaras, objetivos, sonido, luces, trípodes, baterías y tarjetas de memoria van en un carro de transporte para llegar del coche a la sala en un solo viaje. Llevamos por duplicado todo aquello cuyo fallo nos costaría el día.</p>
<h2>El día del evento: grabar</h2>
<p>Llegamos antes que los invitados, recogemos la acreditación, hablamos con los técnicos de la sala y colocamos las cámaras fijas. Durante el programa trabajamos en movimiento: en la sala, en la zona de exposición, en entrevistas delante del edificio.</p>
<div class="figs">{{FIG:eventtag-interview-im-freien.jpg|Entrevista al aire libre: también aquí el sonido y la cámara se montan con cuidado.}}{{FIG:eventtag-schnittplatz-location.jpg|Puesto de montaje en el propio espacio para clips rápidos.}}</div>
<h2>Durante el evento: montar</h2>
<p>Si el cliente necesita el material muy rápido, por ejemplo para redes sociales esa misma noche, instalamos bajo petición un puesto de montaje en el propio espacio. Así salen los primeros clips mientras el evento sigue en marcha.</p>
<p>Un ejemplo es el <a href="{{P:/projekte/eventfilm-same-day-edit-frankfurt/}}">caso práctico «Vídeo de evento el mismo día»</a>: en la Investment Management Exhibition 2023 el vídeo estuvo listo el mismo día.</p>
{{FIG:ablauf-erstgespraech-bis-lieferung.png|Nuestro proceso desde la primera llamada hasta la entrega (rótulos en alemán).}}
<h2>Después: entregar</h2>
<p>Las fotos editadas –si se han contratado– llegan como muy tarde al día siguiente del evento; el primer montaje de vídeo, en un máximo de 48 horas después del evento. El número de rondas de correcciones depende del paquete: ninguna en el de 2 horas, dos en el de medio día y tres en el de día completo.</p>
""",
}

PAGES["/projekte/eventfilm-same-day-edit-frankfurt/"] = {
    "kicker": "Montaje el mismo día", "h1": "Vídeo de evento el mismo día: Investment Management Exhibition 2023",
    "title": "Montaje el mismo día: vídeo de evento listo esa jornada | Mayorov Media",
    "desc": "Informe de proyecto: vídeo de la Investment Management Exhibition 2023 en Fráncfort, grabado, montado y entregado el mismo día.",
    "faq": [],
    "html": r"""<p class="intro">Un vídeo de evento tiene más fuerza mientras el evento sigue en marcha: puede compartirse por la noche y proyectarse a la mañana siguiente. Para eso el montaje tiene que estar terminado el mismo día.</p>
<p class="glance"><strong>De un vistazo:</strong> feria profesional del sector de la inversión · vídeo de 2:35 minutos · rodaje y montaje el mismo día · acompañamos la IME desde 2022</p>
<dl class="facts"><dt>Evento</dt><dd>Investment Management Exhibition (IME) 2023, lema «#buildingbridges»</dd><dt>Fecha y lugar</dt><dd>14–15.09.2023, Fráncfort del Meno</dd><dt>Servicio</dt><dd>Vídeo de evento con montaje y entrega el mismo día · cliente desde 2022</dd><dt>Resultado</dt><dd>Vídeo de evento, 2:35 minutos</dd></dl>
<h3>El vídeo del proyecto</h3>
<div class="vgrid">{{VID:866799621}}</div>
<h3>Nuestro vídeo de la IME 2022</h3>
<div class="vgrid">{{VID:751280973}}</div>
<p>Acompañamos la Investment Management Exhibition desde 2022; el mismo cliente volvió a contratarnos en 2023.</p>
<h2>El encargo</h2>
<p>La Investment Management Exhibition es una feria profesional del sector de la inversión en Fráncfort. Se quería un vídeo que pudiera utilizarse todavía durante el evento.</p>
<h2>El reto</h2>
<p><strong>Tiempo:</strong> entre la última toma y la entrega solo hay unas pocas horas. Cada minuto de montaje que puede planificarse antes se planifica antes.</p>
<p><strong>Aprobación:</strong> un vídeo el mismo día necesita una persona de contacto que también lo apruebe el mismo día.</p>
<h2>Nuestra solución</h2>
<p>El marco queda fijado de antemano: logotipo, títulos, música y los puntos del programa que sí o sí deben aparecer. El día del evento se graba y se revisa el material en paralelo; el montaje empieza en cuanto están grabados los momentos más importantes, si se desea en un puesto de montaje en el propio espacio (véase el <a href="{{P:/einblicke/eventtag-hinter-den-kulissen/}}">caso práctico «Así es un día de evento»</a>).</p>
<h2>El resultado</h2>
<p>Un vídeo de evento de 2:35 minutos, entregado el mismo día. El organizador ya nos había contratado en 2022 y volvió en 2023: para nosotros, la mejor forma de valoración.</p>
<h2>Consejo para organizadores</h2>
<p>Un montaje el mismo día es posible bajo petición; el esfuerzo y el precio se los indicamos antes en el presupuesto. Si necesita el vídeo el mismo día, menciónelo ya en su solicitud, no el día del evento. Decida quién lo aprueba y envíe con antelación logotipo, colores y programa. Así es realista tener un vídeo terminado por la noche.</p>
""",
}

PAGES["/ratgeber/interview-video-unternehmen/"] = {
    "kicker": "Entrevista y preparación", "h1": "Vídeo de entrevistas para empresas: cómo es el rodaje y cómo preparar a su gente",
    "title": "Vídeo de entrevistas para empresas: proceso | Mayorov Media",
    "desc": "Cómo es un rodaje de entrevistas, cuánto dura y cómo se preparan los entrevistados, con un esquema de nuestro montaje de entrevista.",
    "faq": [["¿Reciben los entrevistados las preguntas con antelación?", "Sí, en forma de puntos clave. Las respuestas preparadas palabra por palabra casi siempre suenan leídas ante la cámara."],
            ["¿Podemos ver la entrevista antes de publicarla?", "Sí. Recibe un primer montaje y puede pedir cambios. Cuántas rondas de correcciones están incluidas figura en su presupuesto."]],
    "html": r"""<p class="intro">Las entrevistas son el corazón de casi todos los vídeos de empresa: dirección, especialistas y empleados cuentan con sus propias palabras. Para que funcione ante la cámara hacen falta dos cosas: un montaje tranquilo y profesional y entrevistados que sepan lo que les espera.</p>
<h2>Cómo es un rodaje de entrevistas</h2>
<ul><li><strong>Conversación previa (15–30 minutos, por teléfono):</strong> aclaramos el objetivo del vídeo, los entrevistados y los temas. Enviamos las preguntas con antelación como puntos clave, no como texto cerrado.</li><li><strong>Montaje:</strong> instalamos cámara, luz y sonido antes de que lleguen los entrevistados.</li><li><strong>Entrevista (15–30 minutos por persona):</strong> una conversación relajada, no un interrogatorio. Los errores al hablar no son un problema: los cortamos.</li><li><strong>Planos de recurso (30–60 minutos):</strong> la persona trabajando, en su puesto, hablando con compañeros, para que el vídeo no consista solo en «bustos parlantes».</li></ul>
<h2>Nuestro montaje: dos cámaras, tres luces, micrófono de solapa</h2>
<p><strong>La persona</strong> se sienta a dos o tres metros del fondo para que este quede suave. <strong>La cámara A</strong> está de frente a la altura de los ojos; <strong>la cámara B</strong>, unos 45 grados al lado con un encuadre más cerrado: así los cortes se vuelven invisibles en el montaje. <strong>La luz</strong> llega suave y en diagonal desde delante, con un relleno débil y una luz de contorno desde atrás. <strong>El sonido</strong> se graba con un micrófono de solapa y, en paralelo, con un segundo grabador.</p>
{{FIG:interview-aufbau-draufsicht.png|Nuestro montaje habitual para entrevistas (vista superior, rótulos en alemán).}}
<h2>Cómo preparar a sus entrevistados</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Tema</strong></th><th><strong>Nuestra recomendación</strong></th></tr></thead><tbody><tr><th scope="row">Ropa</th><td>Lisa, sin rayas finas ni cuadros pequeños (parpadean en imagen), nada completamente blanco o negro</td></tr><tr><th scope="row">Preparación</th><td>Leer los puntos clave, no aprenderlos de memoria. Hablar con naturalidad resulta más creíble</td></tr><tr><th scope="row">Mirada</th><td>Mirar al entrevistador, no a la cámara</td></tr><tr><th scope="row">Respuestas</th><td>Responder con frases completas y retomar la pregunta («En nuestro almacén…»), porque la pregunta no se oye en el vídeo</td></tr><tr><th scope="row">Lugar</th><td>Una sala tranquila con algo de profundidad; mejor ventanas a un lado que a la espalda</td></tr></tbody></table></div>
<h2>Ejemplos de nuestro trabajo</h2>
<p>Entrevistas con empleados: vídeo de reclutamiento de personal de enfermería para el Rheumazentrum RLP (3:22, <a href="https://vimeo.com/1064687077" target="_blank" rel="noopener">vídeo en Vimeo</a>). Entrevistas con especialistas en dos localizaciones: el vídeo científico sobre Paul Ehrlich (<a href="{{P:/projekte/interviewfilm-frankfurt-mainufer/}}">caso práctico «Vídeo de entrevistas en Fráncfort»</a>, <a href="https://vimeo.com/490733983" target="_blank" rel="noopener">vídeo en Vimeo</a>).</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Reciben los entrevistados las preguntas con antelación?</h3>
<p>Sí, en forma de puntos clave. Las respuestas preparadas palabra por palabra casi siempre suenan leídas ante la cámara.</p>
<h3>¿Podemos ver la entrevista antes de publicarla?</h3>
<p>Sí. Recibe un primer montaje y puede pedir cambios. Cuántas rondas de correcciones están incluidas figura en su presupuesto.</p>
""",
}

PAGES["/ratgeber/konferenz-filmen-checkliste/"] = {
    "kicker": "Conferencia y lista de comprobación", "h1": "Grabar una conferencia: la lista de comprobación para organizadores",
    "title": "Grabar una conferencia: lista de comprobación | Mayorov Media",
    "desc": "Lo que conviene aclarar antes del rodaje: programa, posiciones de cámara, diapositivas, sonido, consentimientos y formatos, con calendario y precios.",
    "faq": [["¿Necesitamos varias cámaras para una conferencia?", "Para un vídeo resumen suele bastar una cámara. Si se van a publicar ponencias completas, es mucho mejor contar con dos o tres cámaras y las diapositivas directamente en la imagen."],
            ["¿Qué pasa si un ponente no quiere ser grabado?", "Entonces dejamos de grabar en ese punto del programa o mostramos solo las diapositivas. Conviene anotarlo antes en el programa."]],
    "html": r"""<p class="intro">La mayoría de los problemas con los vídeos de conferencias no surgen el día del evento, sino porque antes no se hizo una pregunta. Repasamos esta lista con cada cliente en la conversación previa; también puede usarla si trabaja con otro equipo.</p>
<h2>El calendario</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Cuándo</strong></th><th><strong>Qué</strong></th></tr></thead><tbody><tr><th scope="row">6 semanas antes</th><td>Definir el objetivo (vídeo resumen, ponencias completas, retransmisión en directo, redes sociales), pedir equipo, aclarar el presupuesto</td></tr><tr><th scope="row">4 semanas antes</th><td>Incluir en la inscripción el aviso sobre la toma de fotos y vídeo</td></tr><tr><th scope="row">2 semanas antes</th><td>Enviar al equipo el programa con horarios y nombres de los ponentes; poner en contacto con los técnicos de la sala</td></tr><tr><th scope="row">1 semana antes</th><td>Acordar con los técnicos de la sala las posiciones de cámara, la salida de diapositivas y la señal de audio; decidir a quién se entrevista</td></tr><tr><th scope="row">La víspera / por la mañana</th><td>Montaje, imagen de prueba, prueba de sonido; breve repaso con quien modera</td></tr><tr><th scope="row">Después</th><td>Aprobación del primer montaje, reparto de los formatos a prensa, patrocinadores y redes sociales</td></tr></tbody></table></div>
<h2>La lista de comprobación</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Tema</strong></th><th><strong>Qué hay que aclarar</strong></th></tr></thead><tbody><tr><th scope="row">Objetivo</th><td>¿Para qué se va a usar el material? ¿Quién lo va a ver?</td></tr><tr><th scope="row">Programa</th><td>Horario, nombres de los ponentes, ¿quién es especialmente importante (keynote, patrocinador, dirección)?</td></tr><tr><th scope="row">Posiciones de cámara</th><td>Lugar fijo para la cámara que muestra toda la sala, con visión despejada y corriente cerca</td></tr><tr><th scope="row">Diapositivas</th><td>¿Hay una salida HDMI o SDI en la mesa de control de la sala?</td></tr><tr><th scope="row">Sonido</th><td>¿Recibimos una señal de la mesa de sala? ¿Hay micrófonos de mano para las preguntas del público?</td></tr><tr><th scope="row">Luz</th><td>¿Está iluminado el escenario? ¿Son muy luminosas las pantallas LED?</td></tr><tr><th scope="row">Entrevistas</th><td>¿Con quién, cuándo, dónde? Basta una sala tranquila durante 30 minutos.</td></tr><tr><th scope="row">Entrega</th><td>¿Qué formatos (16:9, 9:16, subtítulos), para cuándo, a quién?</td></tr></tbody></table></div>
<p>Cómo es en la práctica un montaje con tres cámaras y realización lo muestra el esquema del <a href="{{P:/projekte/konferenz-aufzeichnung-medizin-gipfel/}}">caso práctico «Cumbre médica con tres cámaras»</a>.</p>
<h2>Consentimientos y protección de datos</h2>
<p>En los eventos celebrados en Alemania, las tomas de foto y vídeo se rigen por la ley alemana de derechos de imagen (Kunsturhebergesetz) y por el RGPD. Funciona bien un aviso claro en la inscripción y en la entrada, una zona sin cámaras y una forma de que los invitados se identifiquen si no quieren salir en imagen. Lo mejor es que el organizador aclare los detalles con su asesoría jurídica; nosotros ayudamos con los textos de aviso.</p>
<h2>¿Cuánto cuesta grabar una conferencia?</h2>
<p>Para un vídeo resumen de su conferencia, utilice nuestros paquetes de evento: 2, 4 u 8 horas de rodaje desde {{PRICE:2h}} más IVA; para un día entero de conferencia, por ejemplo, el paquete de día completo por {{PRICE:8h}}. Las grabaciones completas de todas las ponencias, ponencias sueltas, varias cámaras con realización en directo, escenarios paralelos o retransmisión en directo se presupuestan de forma individual. Todos los detalles y ejemplos de cálculo están en la <a href="{{P:/ratgeber/eventfilm-kosten/}}">guía «¿Cuánto cuesta un vídeo de evento?»</a>.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Necesitamos varias cámaras para una conferencia?</h3>
<p>Para un vídeo resumen suele bastar una cámara. Si se van a publicar ponencias completas, es mucho mejor contar con dos o tres cámaras y las diapositivas directamente en la imagen.</p>
<h3>¿Qué pasa si un ponente no quiere ser grabado?</h3>
<p>Entonces dejamos de grabar en ese punto del programa o mostramos solo las diapositivas. Conviene anotarlo antes en el programa.</p>
""",
}

PAGES["/ratgeber/eventvideo-verwendungen/"] = {
    "kicker": "Material del evento y usos", "h1": "¿Qué obtiene de un día de rodaje? Seis usos para el material de su evento",
    "title": "Vídeo de evento: 6 usos de un día de rodaje | Mayorov Media",
    "desc": "Vídeo resumen, clips de ponentes, fotos de prensa, informe para patrocinadores, teaser y documentación: material para meses de un solo día de rodaje.",
    "faq": [["¿Recibimos también formato vertical?", "El formato vertical es posible bajo petición si lo sabemos de antemano; si está incluido en el paquete o se cobra como extra figura en su presupuesto. Entonces ya durante el rodaje cuidamos que lo importante quepa en el centro de la imagen."]],
    "html": r"""<p class="intro">Muchos organizadores contratan un vídeo de evento y al final utilizan exactamente un vídeo. Sin embargo, en un día de rodaje hay material para meses, si se piensa en ello antes.</p>
{{FIG:drehtag-sechs-verwendungen.png|Un día de rodaje, seis usos (rótulos en alemán).}}
<h2>1. Vídeo resumen</h2>
<p>Normalmente de uno a tres minutos, según el evento, para la web, el boletín y la invitación del año siguiente. Muestra el ambiente, a las personas y los momentos más importantes. Ejemplo: fiesta de verano de Gauditours (2:08, <a href="https://vimeo.com/1053796329" target="_blank" rel="noopener">vídeo en Vimeo</a>).</p>
<h2>2. Clips de ponentes</h2>
<p>De 30 a 60 segundos por ponente con la frase más potente de la ponencia. Ideal para LinkedIn; además, a los ponentes les gusta compartir su propio clip, lo que multiplica el alcance del evento. Cómo se integran las entrevistas breves con ponentes en un vídeo de evento lo muestra «Eigenkapitalforum con entrevistas» (<a href="https://vimeo.com/1163336941" target="_blank" rel="noopener">vídeo en Vimeo</a>).</p>
<h2>3. Fotos para prensa y web</h2>
<p>Escenario, público, networking, detalles como acreditaciones o catering. Ordenadas por puntos del programa para que prensa y redes sociales encuentren enseguida la adecuada.</p>
<h2>4. Informe para patrocinadores</h2>
<p>Imágenes en las que se ven los logotipos y stands de los patrocinadores. Con ellas acredita la presencia acordada y facilita la renovación al año siguiente. La cesión a patrocinadores como terceros la aclaramos en el presupuesto.</p>
<h2>5. Teaser para el próximo evento</h2>
<p>Con el material de este año se promociona el próximo evento. Un teaser vertical de 15 segundos sirve para historias; el formato vertical y el uso en anuncios de pago los aclaramos en el presupuesto.</p>
<h2>6. Documentación interna</h2>
<p>En eventos cerrados suele ser el fin más importante: ponencias para empleados que no pudieron asistir o como justificante ante entidades financiadoras.</p>
<h2>Qué significa esto para la planificación</h2>
<p>Para que funcione, acordamos antes qué usos están previstos. Un clip de ponente para LinkedIn, por ejemplo, necesita formato vertical y una frase corta y clara: eso ya lo cuidamos durante el rodaje.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Recibimos también formato vertical?</h3>
<p>El formato vertical es posible bajo petición si lo sabemos de antemano; si está incluido en el paquete o se cobra como extra figura en su presupuesto. Entonces ya durante el rodaje cuidamos que lo importante quepa en el centro de la imagen.</p>
""",
}

PAGES["/ratgeber/eventfilm-kosten/"] = {
    "kicker": "Costes y paquetes", "h1": "¿Cuánto cuesta un vídeo de evento? Paquetes, precios y qué influye en el precio",
    "title": "¿Cuánto cuesta un vídeo de evento? | Mayorov Media",
    "desc": "Vídeo de evento desde {{PRICE:2h}} más IVA: qué incluyen nuestros paquetes, qué factores determinan el precio y cómo encontrar el paquete adecuado para su evento.",
    "faq": [["¿Hay costes ocultos?", "No. Lo que incluye el paquete está en la tabla de arriba. Todo lo demás, por ejemplo horas de rodaje adicionales, una segunda cámara o gastos de desplazamiento, se lo indicamos antes en el presupuesto. Solo paga lo acordado."],
            ["¿Podemos reservar varios días?", "Sí. Para conferencias de varios días preparamos un presupuesto individual."]],
    "html": r"""<p class="intro">«¿Cuánto cuesta?» es la primera pregunta de casi todos los organizadores, y la respuesta «depende» no ayuda a nadie. Por eso trabajamos con paquetes fijos y decimos abiertamente qué incluyen.</p>
<h2>Nuestros tres paquetes</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th></th><th><strong>Compacto</strong></th><th><strong>Medio día</strong></th><th><strong>Día completo</strong></th></tr></thead><tbody><tr><th scope="row">Precio</th><td>{{PRICE:2h}}</td><td>{{PRICE:4h}}</td><td>{{PRICE:8h}}</td></tr><tr><th scope="row">Tiempo de rodaje</th><td>2 horas</td><td>4 horas</td><td>8 horas</td></tr><tr><th scope="row">Calidad</th><td>Full HD</td><td>4K</td><td>4K</td></tr><tr><th scope="row">Posproducción</th><td>incluida</td><td>incluida</td><td>incluida</td></tr><tr><th scope="row">Rondas de correcciones</th><td>ninguna</td><td>2</td><td>3</td></tr><tr><th scope="row">Música</th><td>con licencia</td><td>con licencia</td><td>con licencia</td></tr><tr><th scope="row">Uso típico</th><td>Clip corto, algunas impresiones</td><td>Evento de tarde-noche con discursos y networking</td><td>Conferencia, reunión general, evento de equipo</td></tr></tbody></table></div>
<p>Todos los precios más IVA. Puede añadir 40 fotos editadas a cualquier paquete por {{PRICE:photos}}; llegan como muy tarde al día siguiente del evento. El primer montaje de vídeo llega en un máximo de 48 horas después del evento. Si su evento dura más que el tiempo de rodaje contratado, puede solicitar horas adicionales.</p>
<h2>Qué determina el precio de un vídeo de evento</h2>
<ul><li><strong>Tiempo de rodaje:</strong> el factor más importante. Una recepción de tarde-noche necesita menos tiempo que una conferencia de un día entero.</li><li><strong>Número de cámaras:</strong> para grabaciones completas de ponencias o retransmisiones en directo hace falta más técnica y personal que para un vídeo resumen.</li><li><strong>Volumen de posproducción:</strong> un vídeo resumen se monta más rápido que doce ponencias sueltas con diapositivas y rótulos.</li><li><strong>Extras bajo petición:</strong> por ejemplo horas de rodaje adicionales, una segunda cámara, entrevistas, subtítulos o versiones verticales para redes sociales.</li></ul>
<h2>Tres ejemplos de cálculo</h2>
<div class="tblwrap"><table class="tbl"><thead><tr><th><strong>Evento</strong></th><th><strong>Paquete</strong></th><th><strong>Precio más IVA</strong></th></tr></thead><tbody><tr><th scope="row">Conferencia de un día entero con fotos</th><td>Día completo + 40 fotos</td><td>{{PRICE:8h}} + {{PRICE:photos}} = {{PRICE:8h+p}}</td></tr><tr><th scope="row">Recepción de tarde-noche con discursos y networking</th><td>Medio día</td><td>{{PRICE:4h}}</td></tr><tr><th scope="row">Clip corto para redes sociales de un evento de empresa</th><td>Compacto</td><td>{{PRICE:2h}}</td></tr></tbody></table></div>
<h2>¿Qué paquete encaja con su evento?</h2>
<ul><li><strong>¿Solo necesita unas cuantas impresiones para redes sociales?</strong> Compacto.</li><li><strong>¿Evento de tarde-noche con discursos, bufé y networking?</strong> Medio día.</li><li><strong>¿Conferencia o evento de un día con programa?</strong> Día completo, con fotos si hace falta.</li></ul>
<h2>Ejemplos de nuestro trabajo</h2>
<p>Así son los resultados: una fiesta de verano de empresa (<a href="https://vimeo.com/1053796329" target="_blank" rel="noopener">vídeo en Vimeo</a>), una feria profesional con montaje el mismo día (<a href="https://vimeo.com/866799621" target="_blank" rel="noopener">vídeo en Vimeo</a>) y la inauguración de un hotel (<a href="https://vimeo.com/1010291924" target="_blank" rel="noopener">vídeo en Vimeo</a>).</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Hay costes ocultos?</h3>
<p>No. Lo que incluye el paquete está en la tabla de arriba. Todo lo demás, por ejemplo horas de rodaje adicionales, una segunda cámara o gastos de desplazamiento, se lo indicamos antes en el presupuesto. Solo paga lo acordado.</p>
<h3>¿Podemos reservar varios días?</h3>
<p>Sí. Para conferencias de varios días preparamos un presupuesto individual.</p>
""",
}

FILMS.update({'793651980': 'How we work: Light ’em up! – acentos de luz', '793651930': 'How we work: Focus Fix – corregir el enfoque', '793652229': 'How we work: Transitions – transiciones en el montaje', '793652156': 'How we work: Logo clean up – limpiar logotipos'})

FILMS["562393646"] = "Vídeo industrial: Ceratizit – making-of del show"

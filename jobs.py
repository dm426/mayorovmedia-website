"""Freelancer-Pool (Daniel, 28.12.2026): Seite für freie Kameraleute, Fotografen und Cutter.

Feste Regeln:
- Ehrlich bleiben: Es ist ein Pool für projektweise Zusammenarbeit, KEINE feste Stelle. Das steht sichtbar auf der Seite.
- Keine JobPosting-Angaben (strukturierte Daten) für den allgemeinen Pool: Google erlaubt sie nur für konkrete offene Positionen.
  Gibt es einen konkreten Bedarf (Termin, Ort, Rolle), bekommt er einen eigenen Eintrag in ROLES mit Datum – erst dann JobPosting.
- Nur im Fußbereich verlinkt (Daniel: nicht auffällig), aber in der Sitemap und für Google freigegeben.
- Texte immer in allen drei Sprachen pflegen.
"""

PATHS = {"de": "freelancer-pool/", "en": "en/freelancers/", "es": "es/freelancers/"}
FOOT = {"de": "Für Freelancer", "en": "For freelancers", "es": "Para freelancers"}

TEXT = {
 "de": {
  "title": "Freelancer-Pool: Kamera, Foto, Schnitt in Frankfurt",
  "desc": "Freie Kameraleute, Eventfotografen und Cutter in Frankfurt und Rhein-Main gesucht: Aufnahme in unseren Freelancer-Pool, Zusammenarbeit projektweise.",
  "h1": "Freelancer-Pool: Kamera, Foto und Schnitt in Frankfurt",
  "intro": "Wir drehen und fotografieren Events, Konferenzen und Firmenfilme in Frankfurt und Rhein-Main. Je nach Projekt arbeiten wir mit freien Kolleginnen und Kollegen zusammen. Wenn du selbstständig bist und zu uns passt, nehmen wir dich gern in unseren Pool auf.",
  "note_h": "Wichtig vorab",
  "note": "Das ist keine feste Stelle und kein Minijob. Wir bauen einen Pool freier Kolleginnen und Kollegen auf und melden uns, wenn ein Projekt zu dir passt. Eine Zusage für eine bestimmte Zahl von Einsätzen können wir nicht geben.",
  "roles_h": "Wen wir für den Pool suchen",
  "roles": [
   ("Kamerafrau / Kameramann (Videograf) für Events", "Du filmst Veranstaltungen selbstständig, auch aus der Hand oder mit Gimbal, und nimmst kurze Interviews mit sauberem Ton auf. Eigene Ausrüstung ist von Vorteil."),
   ("Eventfotografin / Eventfotograf", "Du fotografierst Konferenzen, Firmenfeiern und Abendveranstaltungen unauffällig und sicher bei wenig Licht – möglichst ohne Blitz. Die Auswahl lieferst du am Folgetag."),
   ("Cutterin / Cutter (Video Editor)", "Du schneidest Eventfilme und Interviews in Adobe Premiere Pro, mit Gefühl für Musik und Tempo. Ein erster Schnitt nach 48 Stunden ist für dich machbar."),
   ("Kameraassistenz und zweite Kamera", "Du unterstützt bei größeren Drehs mit Licht, Ton oder einer zweiten Kamera. Auch für Einsteiger mit ersten eigenen Arbeiten."),
  ],
  "terms_h": "So arbeiten wir zusammen",
  "terms": [("Art", "Freie Mitarbeit auf Rechnung, projektweise"), ("Region", "Frankfurt am Main und Rhein-Main; Schnitt auch von überall"), ("Sprachen", "Deutsch oder Englisch am Set"), ("Honorar", "Tagessatz oder Projektpreis nach Absprache")],
  "apply_h": "So meldest du dich",
  "apply": "Schreib uns eine kurze Mail an {{MAIL}} mit:",
  "apply_list": ["Link zu Showreel, Portfolio oder zwei, drei Arbeitsproben", "deinem Schwerpunkt (Kamera, Foto, Schnitt, Assistenz) und deiner Ausrüstung", "Wohnort und Tagessatz"],
  "privacy": "Wir speichern deine Angaben nur für den Freelancer-Pool und geben sie nicht weiter. Du kannst sie jederzeit löschen lassen – eine kurze Mail genügt. Bitte schick keine Zeugnisse oder Ausweiskopien.",
  "stand": "Stand",
 },
 "en": {
  "title": "Freelancer Pool: Camera, Photo, Editing in Frankfurt",
  "desc": "Freelance camera operators, event photographers and video editors in Frankfurt wanted for our freelancer pool. Project-based work, no permanent position.",
  "h1": "Freelancer Pool: Camera, Photo and Editing in Frankfurt",
  "intro": "We film and photograph events, conferences and corporate videos in Frankfurt and the Rhine-Main area. Depending on the project, we work with freelance colleagues. If you are self-employed and a good fit, we are happy to add you to our pool.",
  "note_h": "Please note",
  "note": "This is not a permanent position or a part-time job. We are building a pool of freelance colleagues and get in touch when a project fits you. We cannot promise a certain number of assignments.",
  "roles_h": "Who we are looking for",
  "roles": [
   ("Camera operator (videographer) for events", "You film events on your own, handheld or with a gimbal, and record short interviews with clean sound. Your own equipment is an advantage."),
   ("Event photographer", "You photograph conferences, company parties and evening events discreetly and confidently in low light, ideally without flash. You deliver the selection the following day."),
   ("Video editor", "You edit event films and interviews in Adobe Premiere Pro with a feel for music and pace. A first cut within 48 hours is realistic for you."),
   ("Camera assistant and second camera", "You support larger shoots with lighting, sound or a second camera. Also suitable for beginners with first work samples."),
  ],
  "terms_h": "How we work together",
  "terms": [("Type", "Freelance work on invoice, project by project"), ("Region", "Frankfurt am Main and Rhine-Main; editing from anywhere"), ("Languages", "German or English on set"), ("Fee", "Day rate or project price by agreement")],
  "apply_h": "How to get in touch",
  "apply": "Send a short email to {{MAIL}} with:",
  "apply_list": ["a link to your showreel, portfolio or two or three work samples", "your focus (camera, photo, editing, assistance) and your equipment", "where you are based and your day rate"],
  "privacy": "We store your details only for the freelancer pool and do not pass them on. You can have them deleted at any time – a short email is enough. Please do not send certificates or copies of ID documents.",
  "stand": "Last updated",
 },
 "es": {
  "title": "Bolsa de freelancers: cámara, foto y edición en Fráncfort",
  "desc": "Buscamos operadores de cámara, fotógrafos de eventos y editores de vídeo freelance en Fráncfort para nuestra bolsa. Trabajo por proyecto, sin puesto fijo.",
  "h1": "Bolsa de freelancers: cámara, foto y edición en Fráncfort",
  "intro": "Grabamos y fotografiamos eventos, conferencias y vídeos corporativos en Fráncfort y la región Rin-Meno. Según el proyecto, trabajamos con profesionales autónomos. Si trabaja por cuenta propia y encaja con nosotros, le incluimos con gusto en nuestra bolsa.",
  "note_h": "Importante",
  "note": "No es un puesto fijo ni un empleo a tiempo parcial. Estamos formando una bolsa de profesionales autónomos y le contactamos cuando un proyecto encaja con su perfil. No podemos garantizar un número determinado de encargos.",
  "roles_h": "A quién buscamos",
  "roles": [
   ("Operador/a de cámara (videógrafo/a) para eventos", "Graba eventos de forma autónoma, a mano o con gimbal, y realiza entrevistas breves con buen sonido. Contar con equipo propio es una ventaja."),
   ("Fotógrafo/a de eventos", "Fotografía conferencias, fiestas de empresa y eventos nocturnos con discreción y seguridad con poca luz, a ser posible sin flash. Entrega la selección al día siguiente."),
   ("Editor/a de vídeo", "Edita vídeos de eventos y entrevistas en Adobe Premiere Pro, con sentido de la música y del ritmo. Un primer montaje en 48 horas le resulta viable."),
   ("Asistente de cámara y segunda cámara", "Apoya en rodajes grandes con iluminación, sonido o una segunda cámara. También para principiantes con primeros trabajos propios."),
  ],
  "terms_h": "Cómo trabajamos juntos",
  "terms": [("Tipo", "Colaboración autónoma con factura, por proyecto"), ("Región", "Fráncfort del Meno y Rin-Meno; edición desde cualquier lugar"), ("Idiomas", "Alemán o inglés en el rodaje"), ("Honorarios", "Tarifa diaria o precio por proyecto a convenir")],
  "apply_h": "Cómo contactar",
  "apply": "Envíenos un breve correo a {{MAIL}} con:",
  "apply_list": ["enlace a su showreel, portfolio o dos o tres muestras de trabajo", "su especialidad (cámara, foto, edición, asistencia) y su equipo", "su lugar de residencia y su tarifa diaria"],
  "privacy": "Guardamos sus datos únicamente para la bolsa de freelancers y no los cedemos a terceros. Puede solicitar su eliminación en cualquier momento con un breve correo. Por favor, no envíe certificados ni copias de documentos de identidad.",
  "stand": "Actualizado",
 },
}

#!/usr/bin/env python3
"""Baut die Website als statische Seiten in den Ordner docs/.

Aufruf:   python3 build.py
Inhalte:  content.py  Startseite DE/EN, Blog, Impressum, Datenschutz
          i18n.py     Startseite ES, Navigation, Buchung, Formular, Referenzen (DE/EN/ES)
          pages.py    Leistungsseiten, Fallbeispiele, Ratgeber, Filmverzeichnis (deutsch)
          pages_en.py / pages_es.py   dieselben Seiten auf Englisch und Spanisch (Schlüssel = deutscher Pfad)
          faq.py      Häufige Fragen (DE/EN/ES)
          static/     Bilder, CSS, JavaScript
Schalter: web3forms_key.txt   Zugangsschlüssel des Formular-Dienstes (ohne Datei öffnet das Formular das Mailprogramm)
          docs/CNAME wird immer geschrieben (eigene Domain mayorovmedia.com, seit 08.12.2026)
"""
import datetime, html, json, os, re, shutil
from content import T, VIDEOS, GALLERY, LOGOS, REVIEWS, POSTS, LEGAL
from pages import PAGES, FILME, HWW
from faq import FAQ, CATS
from i18n import PATHS, HOME_SEO, ES, U, REFS, HR_FILM
import pages_en, pages_es

import jobs

LOC = {"en": pages_en, "es": pages_es}
import pages_extra_loc as XL


def apply_extra_loc():
    """Zusatzabschnitte der Leistungsseiten auf Englisch und Spanisch einfügen (siehe pages_extra_loc.py)."""
    for lang, mod in LOC.items():
        for path, x in XL.PAGES.items():
            p = mod.PAGES[path]
            h = p["html"]
            before = x["before"][lang]
            assert before in h, (lang, path, before)
            h = h.replace(before, x["mid"][lang] + (XL.RULES[lang] if x["rules"] else "") + XL.REGION[lang] + before, 1)
            have = [q for q, _ in p.get("faq", [])]
            new = [XL.F[lang][k] for k in x["faq"] if XL.F[lang][k][0] not in have]
            p["faq"] = list(p.get("faq", [])) + new
            items = "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in new)
            head_ = f"<h2>{XL.FAQ_H[lang]}</h2>"
            h = h.rstrip() + "\n" + ("" if head_ in h else head_ + "\n") + items + XL.CLIENTS[lang]
            p["html"] = h


apply_extra_loc()

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "docs")
DOMAIN = "mayorovmedia.com"
SITE = "https://" + DOMAIN
PHONE, PHONE_H = "+4917622662285", "+49 176 2266 2285"
TODAY = datetime.date.today().isoformat()
LANGS = ["de", "en", "es"]
e = html.escape


def _read(name):
    p = os.path.join(HERE, name)
    return open(p, encoding="utf-8").read().strip() if os.path.exists(p) else ""


EMAIL = os.environ.get("CONTACT_EMAIL", "").strip() or _read("contact_email.txt")
W3F_KEY = os.environ.get("WEB3FORMS_KEY", "").strip() or _read("web3forms_key.txt")

T["es"] = ES
for _l, _o in HOME_SEO.items():
    T[_l].update(_o)
for _l in ("de", "en"):
    for _p, _k in zip(T[_l]["packages"], ("2h", "4h", "8h")):
        _p["key"] = _k
BIZ = {"@type": "ProfessionalService", "@id": SITE + "/#business", "name": "Mayorov Media", "url": SITE + "/",
       "image": SITE + "/assets/img/share.jpg", "logo": SITE + "/assets/img/logo.png", "telephone": PHONE, "email": EMAIL, "priceRange": "€€",
       "address": {"@type": "PostalAddress", "streetAddress": "Platz der Einheit 2", "postalCode": "60327", "addressLocality": "Frankfurt am Main", "addressRegion": "Hessen", "addressCountry": "DE"},
       "areaServed": [{"@type": "City", "name": "Frankfurt am Main"}, {"@type": "AdministrativeArea", "name": "Rhein-Main-Gebiet"}],
       "founder": {"@type": "Person", "name": "Daniel Mayorov"}, "knowsLanguage": ["de", "en", "es"],
       "sameAs": ["https://vimeo.com/mayorovmedia", "https://share.google/VeqyclJT7M4jQGLSe"]}


def mail_link():
    return f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ""


def fill(s, root=""):
    return (s.replace("{{MAIL}}", mail_link()).replace("{{PHONE}}", f'<a href="tel:{PHONE}">{PHONE_H}</a>')
            .replace("{{ROOT}}", root))


def ld(*graph):
    return f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": list(graph)}, ensure_ascii=False)}</script>\n'


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}


def link(lang, root, target):
    """Wandelt Kurzformen aus i18n.py in Adressen um: '#anker' (Startseite), '@faq', '@book', sonst Pfad ab Startseite."""
    if target.startswith("#"):
        return (root + PATHS[lang]["home"] or "./") + target
    if target.startswith("@"):
        return root + PATHS[lang][target[1:]]
    return (root + target) or "./"


def avail(p, lang):
    """Gibt es die Seite in dieser Sprache? Seiten mit 'de_only' nur auf Deutsch."""
    return lang == "de" or not p.get("de_only")


def lpath(lang, de_path):
    """Pfad einer Seite in der gewünschten Sprache (Schlüssel ist der deutsche Pfad)."""
    return de_path if lang == "de" else LOC[lang].SLUGS.get(de_path, de_path)


def ui(lang, key):
    return UI_DE[key] if lang == "de" else LOC[lang].UI[key]


def film_title(lang, vid):
    return FILME[vid]["title"] if lang == "de" else LOC[lang].FILMS[vid]


def loc_page(p, lang):
    """Seite aus pages.py, bei EN/ES mit den übersetzten Texten überschrieben."""
    if lang == "de":
        return p
    q = dict(p)
    q.update(LOC[lang].PAGES[p["path"]])
    q["de_path"], q["path"] = p["path"], lpath(lang, p["path"])
    return q


# Agentur-Look 17.12.2026: kurze Texte für Kopfbereich, Film-Fenster, Empfehlung, Handy-Menü und Buchen-Balken
LOOK = {
    "de": {"side_h": "Eventfilm ab 890 €", "side_points": ["Erster Schnitt in 48 Stunden", "Festpreis nach Eventdauer", "40 Fotos für 400 € dazu"], "side_vat": "zzgl. MwSt.",
           "side_h_firma": "Ihr Projekt besprechen", "film_h": "Der Film zum Projekt", "yt_note": "Ein Klick auf das Video lädt es von YouTube.",
           "hero_p": "Foto- und Videopakete zum Festpreis für Messen, Konferenzen und Firmenfeiern im Rhein-Main-Gebiet. Den ersten Schnitt bekommen Sie in 48 Stunden.",
           "watch": "Eventfilm ansehen", "rec": "Empfohlen", "menu": "Menü", "close": "Schließen", "from": "Eventfilm ab 890 €", "all_films": "Alle Projekte",
           "more_service": "Mehr über unsere Arbeitsweise", "to_submit": "Zur Anfrage",
           "why": [("Geliefert in 48 Stunden", "Fotos bekommen Sie spätestens am Folgetag der Veranstaltung, den ersten Videoschnitt maximal 48 Stunden nach dem Event."),
                   ("Festpreis nach Eventdauer", "Uns interessiert nur, wie lange Ihr Event dauert. Die Nutzungsrechte sind inklusive: Nutzen Sie das Material, wie Sie wollen."),
                   ("Wir kennen Ihre Location", "In fast jeder Eventlocation der Region haben wir bereits produziert. Sie müssen keine Fotos schicken und keine Besichtigung organisieren.")]},
    "en": {"side_h": "Event film from €890", "side_points": ["First cut within 48 hours", "Fixed price by event length", "Add 40 photos for €400"], "side_vat": "plus VAT",
           "side_h_firma": "Discuss your project", "film_h": "The film from this project", "yt_note": "Clicking the video loads it from YouTube.",
           "hero_p": "Photo and video packages at fixed prices for trade fairs, conferences and corporate events in the Rhine-Main area. You get the first cut within 48 hours.",
           "watch": "Watch an event film", "rec": "Recommended", "menu": "Menu", "close": "Close", "from": "Event film from €890", "all_films": "All projects",
           "more_service": "More about how we work", "to_submit": "Go to request",
           "why": [("Delivered within 48 hours", "You get photos by the day after the event at the latest and the first video cut no more than 48 hours after the event."),
                   ("Fixed price by event length", "All we need to know is how long your event runs. Usage rights are included: use the material however you like."),
                   ("We know your venue", "We have already produced at almost every event venue in the region. No need to send photos or arrange a site visit.")]},
    "es": {"side_h": "Vídeo de evento desde 890 €", "side_points": ["Primer montaje en 48 horas", "Precio fijo según la duración", "40 fotos por 400 € más"], "side_vat": "más IVA",
           "side_h_firma": "Hablemos de su proyecto", "film_h": "El vídeo del proyecto", "yt_note": "Al hacer clic, el vídeo se carga desde YouTube.",
           "hero_p": "Paquetes de foto y vídeo a precio fijo para ferias, conferencias y eventos de empresa en la región Rin-Meno. Recibe el primer montaje en 48 horas.",
           "watch": "Ver un vídeo de evento", "rec": "Recomendado", "menu": "Menú", "close": "Cerrar", "from": "Vídeo de evento desde 890 €", "all_films": "Todos los proyectos",
           "more_service": "Más sobre cómo trabajamos", "to_submit": "Ir a la solicitud",
           "why": [("Entrega en 48 horas", "Recibe las fotos como muy tarde al día siguiente del evento y el primer montaje del vídeo en un máximo de 48 horas."),
                   ("Precio fijo según la duración", "Solo necesitamos saber cuánto dura su evento. Los derechos de uso están incluidos: utilice el material como quiera."),
                   ("Conocemos su sede", "Ya hemos producido en casi todos los espacios para eventos de la región. No hace falta enviar fotos ni organizar una visita previa.")]},
}


def head(lang, title, desc, root, path, alts=None, extra="", og_image="/assets/img/share.jpg", og_type="website"):
    canon = SITE + path
    alt = ""
    if alts and len(set(alts.values())) > 1 and not alts.get("_de_only"):
        for l, p in alts.items():
            alt += f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">\n'
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alts["de"]}">\n'
    loc = {"de": "de_DE", "en": "en_GB", "es": "es_ES"}[lang]
    return f"""<!doctype html>
<html lang="{lang}" class="hell">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="canonical" href="{canon}">
{alt}<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{loc}">
<meta property="og:site_name" content="Mayorov Media">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f0f13">
<link rel="icon" type="image/png" href="{root}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/source-sans-3-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/archivo-latin-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/css/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">{U[lang]['skip']}</a>
"""


def nav(lang, root, alts=None):
    u = U[lang]
    items = "".join(f'<a href="{link(lang, root, t)}">{n}</a>' for n, t in u["nav"])
    sw = ""
    for l in LANGS:
        href = (root + (alts[l].lstrip("/") if alts else PATHS[l]["home"])) or "./"
        cur = ' aria-current="true"' if l == lang else ""
        sw += f'<a href="{href}" hreflang="{l}" lang="{l}"{cur}>{l.upper()}</a>'
    return f"""<header class="top">
  <div class="top-in">
    <a class="brand" href="{(root + PATHS[lang]['home']) or './'}" aria-label="Mayorov Media – {u['home']}"><img src="{root}assets/img/logo.png" alt="Mayorov Media" width="84" height="53"></a>
    <nav id="nav" aria-label="{T[lang]['nav_label']}">{items}</nav>
    <div class="langs" role="group" aria-label="Sprache / Language / Idioma">{sw}</div>
    <a class="btn small" href="{link(lang, root, '@book')}">{u['book_btn']}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav"><span class="menu-ico" aria-hidden="true"></span><span class="sr">{LOOK[lang]['menu']}</span></button>
  </div>
</header>
"""


def arbeitsweise_href(lang, root):
    """Link auf „Unser Service“/„Unser Mehrwert“ der Eventfilm-Seite (Daniel, 18.12.2026: stärkste Inhalte)."""
    return f'{root}{lpath(lang, "/eventfilm-frankfurt/").strip("/")}/#arbeitsweise'


def footer(lang, root):
    t, u = T[lang], U[lang]
    services = "".join(f'<li><a href="{root}{lpath(lang, p["path"]).strip("/")}/">{e(loc_page(p, lang)["h1"])}</a></li>' for p in PAGES if p["kind"] == "leistung" and avail(p, lang))
    more = "".join(f'<li><a href="{link(lang, root, tg)}">{n}</a></li>' for n, tg in u["foot_links"] + [(jobs.FOOT[lang], jobs.PATHS[lang])])
    conf = {"key": W3F_KEY, "mail": EMAIL, "lang": lang, "close": LOOK[lang]["close"], "to_submit": LOOK[lang]["to_submit"], "msg": {k: u[k] for k in ("err", "err_fast", "err_links", "err_limit", "sending", "sum_none", "mail_hint")}}
    return f"""<footer class="foot">
  <div class="foot-in">
    <div><img src="{root}assets/img/logo.png" alt="Mayorov Media" width="84" height="53" loading="lazy"><p class="slogan"><a href="{arbeitsweise_href(lang, root)}">{t['lead2']}</a></p><p>{u['foot_claim']}</p></div>
    <div><h2>{u['foot_services']}</h2><ul>{services}</ul></div>
    <div><h2>{u['foot_more']}</h2><ul>{more}</ul></div>
    <div data-nosnippet><h2>{u['foot_contact']}</h2><p>Mayorov Media<br>Platz der Einheit 2<br>60327 Frankfurt am Main</p><p><a href="tel:{PHONE}">{PHONE_H}</a><br>{mail_link()}</p></div>
  </div>
  <p class="legal">© {datetime.date.today().year} Mayorov Media · <a href="{root}impressum/">{t['imprint']}</a> · <a href="{root}datenschutz/">{t['privacy']}</a> · <a href="#" id="open_preferences_center">{t['cookies']}</a></p>
</footer>
<div class="bookbar" hidden><span>{LOOK[lang]['from']}</span><a class="btn small" href="{link(lang, root, '@book')}">{u['book_btn']}</a></div>
<script type="application/json" id="mm-cfg">{json.dumps(conf, ensure_ascii=False)}</script>
<script src="{root}assets/js/site.js" defer></script>
{CONSENT.replace('LANG', lang)}
</body>
</html>
"""


# Cookie-Banner (FreePrivacyPolicy.com) – Google Analytics startet erst nach Einwilligung.
# Kein SEA: Google Ads und Google Tag Manager sind bewusst nicht eingebaut (Daniel, 07.12.2026).
CONSENT = """<script src="https://www.freeprivacypolicy.com/public/cookie-consent/4.2.0/cookie-consent.js" charset="UTF-8" defer></script>
<script>
window.addEventListener('load', function () {
  if (!window.cookieconsent) return;
  cookieconsent.run({"notice_banner_type":"simple","consent_type":"express","palette":"dark","language":"LANG","page_load_consent_levels":["strictly-necessary"],"notice_banner_reject_button_hide":false,"preferences_center_close_button_hide":false,"page_refresh_confirmation_buttons":false,"website_name":"Mayorov Media"});
});
</script>
<script type="text/plain" data-cookie-consent="tracking" async src="https://www.googletagmanager.com/gtag/js?id=G-H5TB2QVDC5"></script>
<script type="text/plain" data-cookie-consent="tracking">
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'G-H5TB2QVDC5');
</script>"""


def page(lang, title, desc, path, body, root, alts=None, extra="", cls="panel prose", **kw):
    return (head(lang, title, desc, root, path, alts, extra, **kw) + nav(lang, root, alts)
            + f'<main id="main"><article class="{cls}">{fill(body, root)}</article></main>\n' + footer(lang, root))


def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if rel.startswith("es/"):
        # Daniel, 18.12.2026: auf Spanisch einheitlich „Fráncfort". Eigennamen (Messe Frankfurt, Flughafen Frankfurt …)
        # und die Postanschrift „Frankfurt am Main" bleiben; Adressen (URLs) haben keine Leerzeichen und sind nicht betroffen.
        text = text.replace("Frankfurt (Fráncfort)", "Fráncfort")
        text = re.sub(r"\b(en|de|desde|para|a) Frankfurt\b(?! am Main)", r"\1 Fráncfort", text)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


# ---------- Bausteine ----------
def video_tile(vid, title, root, play, h="", sq=False):
    clip = (f' data-clip="{root}assets/video/vorschau/{vid}.mp4"'
            if os.path.exists(os.path.join(HERE, "static", "video", "vorschau", f"{vid}.mp4")) else "")
    if sq:
        return (f'<button class="vid sq" type="button" data-vimeo="{vid}" data-h="{h}"{clip} aria-label="{e(play)}: {e(title)}">'
                f'<img src="{root}assets/img/video/{vid}.jpg" alt="" loading="lazy" width="960" height="960">'
                f'<span class="play" aria-hidden="true"></span><span class="vt">{e(title)}</span></button>')
    return (f'<button class="vid" type="button" data-vimeo="{vid}" data-h="{h}"{clip} aria-label="{e(play)}: {e(title)}">'
            f'<img src="{root}assets/img/video/{vid}.jpg" alt="" loading="lazy" width="960" height="540">'
            f'<span class="play" aria-hidden="true"></span><span class="vt">{e(title)}</span></button>')


def field(label, inner, cls=""):
    return f'<label class="{cls}"><span>{label}</span>{inner}</label>'


def honeypot():
    # Zwei unsichtbare Felder: füllt ein Bot sie aus, wird nichts gesendet.
    return ('<div class="hp" aria-hidden="true"><label>Bitte leer lassen<input type="text" name="website" tabindex="-1" autocomplete="off"></label>'
            '<input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></div>')


def form_end(lang, root, send):
    u = U[lang]
    return f"""{honeypot()}
    <label class="check"><input type="checkbox" name="Einwilligung" value="Ja" required> <span>{u['f_consent'].replace('HREF', root + 'datenschutz/')}</span></label>
    <button class="btn" type="submit">{send}</button>
    <p class="form-msg" role="alert" hidden></p>"""


def form_ok(lang):
    u = U[lang]
    return f'<div class="form-ok" role="status" hidden tabindex="-1"><p class="big">{u["ok_h"]}</p><p>{u["ok_p"].replace(". ", ".<br>", 1)} <a class="nowrap" href="tel:{PHONE}">{PHONE_H}</a></p></div>'


def contact_form(lang, root):
    u = U[lang]
    opt = f' <em>({u["optional"]})</em>'
    opts = "".join(f"<option>{e(x)}</option>" for x in u["topics"])
    return f"""<form class="form js-form" data-kind="contact" data-subject="Anfrage über mayorovmedia.com" method="post" accept-charset="utf-8">
    <div class="row2">
      {field(u['f_name'], '<input name="Name" autocomplete="name" required maxlength="100">')}
      {field(u['f_company'] + opt, '<input name="Firma" autocomplete="organization" maxlength="120">')}
    </div>
    <div class="row2">
      {field(u['f_email'], '<input name="email" type="email" autocomplete="email" required maxlength="120" inputmode="email">')}
      {field(u['f_phone'] + opt, '<input name="Telefon" type="tel" autocomplete="tel" maxlength="40" inputmode="tel">')}
    </div>
    <div class="row2">
      {field(u['f_topic'], f'<select name="Thema">{opts}</select>')}
      {field(u['f_date'] + opt, '<input name="Datum" type="date">')}
    </div>
    {field(u['f_msg_contact'], '<textarea name="Nachricht" rows="5" required maxlength="3000"></textarea>')}
    <input type="hidden" name="Sprache" value="{lang}">
{form_end(lang, root, u['contact_send'])}
  </form>
  {form_ok(lang)}"""


def faq_items(lang, root, only_top=False, cat=None):
    out = ""
    for f in FAQ:
        if (only_top and not f.get("top")) or (cat and f["cat"] != cat):
            continue
        q, a = f[lang]
        out += f'<details class="qa" id="{"frage-" + f["id"]}"><summary>{e(q)}</summary><div><p>{fill(a, root)}</p></div></details>\n'
    return out


def faq_ld(lang, items):
    strip = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s.replace("{{PHONE}}", PHONE_H)))
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f[lang][0], "acceptedAnswer": {"@type": "Answer", "text": strip(f[lang][1])}} for f in items]}


ES_TITLES = {"1053796329": "Vídeo de evento: fiesta de verano de Gauditours", "987127540": "Vídeo de evento: Brand USA, celebración del Día de la Independencia",
             "1010291924": "Vídeo de evento: inauguración de hotel CommerzReal", "1019813680": "Vídeo de evento: fiesta de empresa de Geiger",
             "718310627": "Vídeo de evento: final de copa de fútbol", "751280973": "Vídeo de evento: Investment Management Exhibition, Steigenberger Frankfurt",
             "885716472": "CVENT en Spark – evento para clientes"}


# Agentur-Look Stufe 3 (17.12.2026): Bilder von Daniel (Kameramann im Gegenlicht, Interview-Dreh im Lager, Team)
HERO_ALT = {"de": "Kameramann von Mayorov Media filmt bei einem Event im Bühnenlicht", "en": "Mayorov Media camera operator filming at an event in stage light", "es": "Operador de cámara de Mayorov Media rodando en un evento con luz de escenario"}
TEAM_PICS = [  # (Datei, Breite, Höhe, Bildtext de, en, es)
    ("interview-set-lager-kontrollmonitor.jpg", 1800, 1350, "Interview-Dreh im Lager: Kontrollmonitor, Licht und Team am Set.", "Interview shoot in a warehouse: control monitor, lighting and crew on set.", "Rodaje de entrevista en un almacén: monitor de control, luz y equipo en el set."),
    ("team-mayorov-media.jpg", 1600, 1066, "Ein Teil des Teams von Mayorov Media.", "Part of the Mayorov Media team.", "Parte del equipo de Mayorov Media."),
    ("team-delorean-museum-fuer-kommunikation.jpg", 1800, 1200, "Beim Dreh zur Ausstellung „Back to Future“ im Museum für Kommunikation Frankfurt.", "On the shoot for the exhibition “Back to Future” at the Museum für Kommunikation Frankfurt.", "En el rodaje de la exposición «Back to Future» en el Museum für Kommunikation de Fráncfort."),
]
LEAD_IMG = {  # Kopfbild je Leistungsseite: (Ordner, Datei)
    "/eventfilm-frankfurt/": ("content", "eventfilm-rooftop-sommerfest.jpg"),
    "/konferenz-video-frankfurt/": ("content", "konferenz-hauptkamera-kontrollmonitor.jpg"),
    "/eventfotograf-frankfurt/": ("gallery", "investmentkonferenz-steigenberger.jpg"),
    "/imagefilm-frankfurt/": ("content", "interview-set-lager-kontrollmonitor.jpg"),
    "/videograf-frankfurt/": ("content", "bts-kameramann-dreh-kongress-frankfurt.jpg"),
    "/eventfilm-rhein-main/": ("content", "bts-kameramann-gimbal-messehalle-frankfurt.jpg"),
}

YT_FILM = {"id": "tEWyGkbW-Dk", "title": "Connect the Unconnected: The Heidelberg Multiverse of Urology"}  # Film zum Klinik-Projekt (YouTube, Daniel 17.12.2026)
# Reihenfolge der Projekte in der Übersicht: Geiger zuerst (Daniel: „der coolste Projektbeitrag"), Medizin-Gipfel zuletzt
PROJ_FIRST, PROJ_LAST = "/projekte/recruitingfilm-geiger/", "/projekte/konferenz-aufzeichnung-medizin-gipfel/"

REV_PICK_EN = (7, 21, 13)  # englische Bewertungen für die englische und spanische Startseite
REV_PICK = (9, 17, 7)  # drei aussagekräftige Bewertungen für die Startseite (Rest über den Google-Link)

# ---------- Startseite ----------
def home(lang):
    t, u = T[lang], U[lang]
    root = "" if lang == "de" else "../"
    alts = {l: "/" + PATHS[l]["home"] for l in LANGS}
    vt = lambda v: ES_TITLES[v["id"]] if lang == "es" else v[lang]
    offers = [{"@type": "Offer", "name": p["name"], "price": p["price_raw"], "priceCurrency": "EUR", "url": SITE + "/" + PATHS[lang]["book"] + "?paket=" + p["key"]} for p in t["packages"]]
    extra = ld(dict(BIZ, makesOffer=offers, description=t["desc"]),
               {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Mayorov Media", "inLanguage": LANGS, "publisher": {"@id": SITE + "/#business"}})
    logos = "".join(f'<li><img src="{root}assets/img/logos/{f}" alt="{e(n)}" height="36" loading="lazy"></li>' for n, f in LOGOS)
    refs = "".join(f"<li>{fill(x, root)}</li>" for x in REFS[lang])
    vids = "".join(video_tile(v["id"], vt(v), root, t["play"], v.get("h", "")) for v in VIDEOS[:6])
    last = VIDEOS[6]
    pk = ""
    for p in t["packages"]:
        feats = "".join(f"<li>{e(f)}</li>" for f in p["features"])
        rec = p["key"] == "4h"
        pk += f"""<article class="pkg{' rec' if rec else ''}">
  <h3>{e(p['name'])}{f' <span class="badge">{LOOK[lang]["rec"]}</span>' if rec else ''}</h3>
  <p class="price"><span>€</span>{p['price']}</p>
  <p class="pkg-d">{e(p['desc'])}</p>
  <ul>{feats}</ul>
  <a class="btn{'' if rec else ' ghost'}" href="{root}{PATHS[lang]['book']}?paket={p['key']}">{e(p['btn'])}</a>
</article>"""
    gi = 1 if lang == "de" else 2
    gal = "".join(f'<figure><img src="{root}assets/img/gallery/{g[0]}" alt="{e(g[gi])}" loading="lazy" width="1200" height="800"></figure>' for g in GALLERY)
    revs = ""
    for r in [REVIEWS[i] for i in (REV_PICK if lang == "de" else REV_PICK_EN)]:
        revs += f"""<figure class="rev">
  <figcaption><span class="av" style="background:{r['col']}">{e(r['ini'])}</span>{e(r['name'])}</figcaption>
  <div class="stars" aria-label="{t['stars']}">★★★★★</div>
  <blockquote>{e(r['text'])}</blockquote>
</figure>"""
    hw = HOME_EXTRA[lang]
    cards = "".join(f'<a class="card" href="{root}{lpath(lang, p["path"]).strip("/")}/"><h3>{e(loc_page(p, lang)["h1"])}</h3><p>{e(loc_page(p, lang)["desc"])}</p></a>' for p in PAGES if p["kind"] == "leistung" and avail(p, lang))
    leistungen = f"""<section class="band" id="leistungen"><div class="band-in">
  <div class="band-head"><h2>{hw["services_h"]}</h2><p class="head-links"><a href="{root}{lpath(lang, "/projekte/").strip("/")}/">{hw["see_cases"]}</a><a href="{root}{lpath(lang, "/ratgeber/").strip("/")}/">{hw["see_guides"]}</a></p></div>
  <div class="cards">{cards}</div>
</div></section>

"""
    bts = "".join(video_tile(v, f"{film_title(lang, v)} ({FILME[v]['len']})", root, t["play"]) for v in ("562393646", "783682791", "846428069"))
    team = f"""<section class="band dark" id="team"><div class="band-in">
  <div class="team-top">
    <div class="finder" aria-hidden="true"><video class="hero-bg" muted loop playsinline preload="none" poster="{root}assets/img/hero-poster.jpg" data-src="{root}assets/video/bg.mp4" data-src-s="{root}assets/video/bg-s.mp4" width="1280" height="720"></video><span class="rec-dot"></span></div>
    <div><h2>{hw["team_h"]}</h2><p class="intro">{hw["team_p"]}</p><p class="more-link"><a href="{root}{lpath(lang, "/einblicke/eventtag-hinter-den-kulissen/").strip("/")}/">{hw["team_link"]}</a></p></div>
  </div>
  <div class="team-pics">{"".join(f'<figure><img src="{root}assets/img/content/{f}" alt="{e((de_, en_, es_)[LANGS.index(lang)])}" loading="lazy" width="{w}" height="{h}"><figcaption>{e((de_, en_, es_)[LANGS.index(lang)])}</figcaption></figure>' for f, w, h, de_, en_, es_ in TEAM_PICS)}</div>
  <div class="vgrid">{bts}</div>
  <div class="band-head minor"><h3>{hw["post_h"]}</h3><p class="head-p">{hw["post_p"]}</p></div>
  <div class="vgrid four">{"".join(video_tile(v, f"{film_title(lang, v)} ({FILME[v]['len']})", root, t["play"], sq=True) for v in HWW)}</div>
</div></section>

"""
    h = head(lang, t["title"], t["desc"], root, alts[lang], alts, extra) + nav(lang, root, alts)
    lk = LOOK[lang]
    first = VIDEOS[0]
    h += f"""<main id="main" class="home">
<section class="hero">
  <div class="hero-in">
    <p class="rec-line">{t['kicker']}</p>
    <h1>{t['h1']}</h1>
    <p class="lead">{lk['hero_p']}</p>
    <div class="cta">
      <a class="btn" href="{root}{PATHS[lang]['book']}">{t['btn_book']}</a>
      <button class="btn ghost play-btn" type="button" data-vimeo="{first['id']}" data-h="{first.get('h', '')}" aria-label="{e(lk['watch'])}: {e(vt(first))}">{lk['watch']}</button>
    </div>
  </div>
  <picture class="hero-pic"><source media="(max-width:700px)" srcset="{root}assets/img/content/kameramann-eventfilm-gegenlicht-s.jpg"><img src="{root}assets/img/content/kameramann-eventfilm-gegenlicht.jpg" alt="{e(HERO_ALT[lang])}" width="2400" height="1600" fetchpriority="high"></picture>
  <div class="stats" role="group" aria-label="{hw['stats_label']}">{"".join(f"<div><strong>{n}</strong><span>{x}</span></div>" for n, x in hw["stats"])}</div>
</section>

<section class="logo-strip"><ul class="logos" aria-label="{t['logos_label']}">{logos}</ul></section>

<section class="band dark" id="filme"><div class="band-in">
  <div class="band-head"><h2>{t['films_h']}</h2><p class="head-links"><a href="{root}{lpath(lang, "/projekte/").strip("/")}/">{lk['all_films']}</a></p></div>
  <div class="vgrid lead-first">{vids}</div>
  <p class="fine">{t['films_note']}</p>
</div></section>

<section class="band" id="service"><div class="band-in">
  <div class="band-head"><h2>{t['lead2']}</h2></div>
  <ol class="why">{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in lk["why"])}</ol>
  <div class="cta">
  <a class="btn" href="{root}{PATHS[lang]['book']}">{t['btn_book']}</a>
  <a class="btn ghost" href="{arbeitsweise_href(lang, root)}">{lk['more_service']}</a>
  <a class="btn ghost" href="#kontakt">{t['btn_contact']}</a>
</div>
</div></section>

{leistungen}<section class="band fog" id="preise"><div class="band-in">
  <div class="band-head"><h2>{t['prices_h']}</h2><p class="head-p">{t['prices_intro']}</p></div>
  <div class="pkgs">{pk}</div>
  <p class="addon"><span aria-hidden="true">+</span>{t['prices_note']}</p>
</div></section>

<section class="band" id="stimmen"><div class="band-in">
  <div class="band-head"><h2>{t['reviews_h']}</h2><p class="g"><img src="{root}assets/img/logos/google.svg" alt="Google" height="18"> <span class="stars">★★★★★</span> {t['reviews_sub']}</p></div>
  <div class="revs" tabindex="0">{revs}</div>
  <p class="more-link"><a href="https://share.google/VeqyclJT7M4jQGLSe" target="_blank" rel="noopener">{t['reviews_all']}</a></p>
</div></section>

{team}<section class="band" id="eindruecke"><div class="band-in">
  <div class="band-head"><h2>{t['gallery_h']}</h2></div>
  <div class="gal mosaic">{gal}</div>
</div></section>

<section class="band fog" id="track"><div class="band-in split">
  <div class="split-h"><h2>{t['track_h']}</h2><p class="big">{t['track_big']}</p>
    <div class="vgrid one">{video_tile(HR_FILM['id'], HR_FILM[lang], root, t['play'])}</div></div>
  <div>
    <p class="intro">{t['track_p']}</p>
    <h3 class="sub-h">{u['refs_h']}</h3>
    <ul class="points refs">{refs}</ul>
  </div>
</div></section>

<section class="band" id="faq"><div class="band-in split">
  <div class="split-h"><h2>{u['faq_h']}</h2><p class="more-link"><a href="{root}{PATHS[lang]['faq']}">{u['faq_all']}</a></p></div>
  <div>{faq_items(lang, root, only_top=True)}</div>
</div></section>

<section class="band" id="kontakt"><div class="band-in split">
  <div class="split-h"><h2>{t['contact_h']}</h2>
    <p class="contact-line"><a href="tel:{PHONE}">{PHONE_H}</a><br>{mail_link()}</p>
    <p class="fine">{u['contact_intro']}</p></div>
  <div>{contact_form(lang, root)}</div>
</div></section>
</main>
"""
    return h + footer(lang, root)


# ---------- Buchung ----------
def booking(lang):
    t, u = T[lang], U[lang]
    root = "../" * PATHS[lang]["book"].count("/")
    alts = {l: "/" + PATHS[l]["book"] for l in LANGS}
    cards = ""
    for i, p in enumerate(t["packages"]):
        feats = "".join(f"<li>{e(f)}</li>" for f in p["features"])
        cards += f"""<label class="opt">
      <input type="radio" name="Paket" value="{e(p['name'])} ({p['key'][0]} Std.) – {p['price']} €" data-price="{p['price_raw']}" data-key="{p['key']}" data-label="{e(p['name'])}" required{' checked' if i == 1 else ''}>
      <span class="opt-in"><strong>{e(p['name'])}</strong><span class="opt-price">{p['price']} €</span><span class="opt-d">{e(p['desc'])}</span><ul>{feats}</ul></span>
    </label>"""
    types = "".join(f"<option>{e(x)}</option>" for x in u["types"])
    opt = f' <em>({u["optional"]})</em>'
    offers = [{"@type": "Offer", "name": p["name"], "price": p["price_raw"], "priceCurrency": "EUR", "availability": "https://schema.org/InStock",
               "url": SITE + alts[lang] + "?paket=" + p["key"]} for p in t["packages"]]
    extra = ld({"@type": "Service", "name": u["book_h1"], "serviceType": "Event video production", "provider": {"@id": SITE + "/#business"}, "areaServed": "Frankfurt Rhein-Main", "offers": offers},
               crumbs_ld([(u["home"], "/" + PATHS[lang]["home"]), (u["book_h1"], alts[lang])]))
    body = f"""<p class="crumb"><a href="{(root + PATHS[lang]['home']) or './'}">{u['home']}</a></p>
<h1>{u['book_h1']}</h1>
<p class="intro">{u['book_intro']}</p>
<form class="form book js-form" data-kind="booking" data-subject="Buchungsanfrage über mayorovmedia.com" method="post" accept-charset="utf-8">
  <div class="book-main">
    <fieldset><legend>{u['step1']}</legend><div class="opts">{cards}</div></fieldset>
    <fieldset><legend>{u['step2']}</legend>
      <label class="opt wide-opt"><input type="checkbox" name="Fotos" value="Ja – 40 Fotos (+ 400 €)" data-price="400">
        <span class="opt-in"><strong>{u['photos_label']}</strong><span class="opt-price">{u['photos_price']}</span><span class="opt-d">{u['photos_hint']}</span></span></label>
    </fieldset>
    <fieldset><legend>{u['step3']}</legend>
      <div class="row2">
        {field(u['f_date'], '<input name="Datum" type="date" required>')}
        {field(u['f_time'] + opt, '<input name="Beginn" type="time">')}
      </div>
      <div class="row2">
        {field(u['f_place'], '<input name="Ort" required maxlength="160" autocomplete="off">')}
        {field(u['f_type'], f'<select name="Art des Events">{types}</select>')}
      </div>
      <div class="row2">
        {field(u['f_name'], '<input name="Name" autocomplete="name" required maxlength="100">')}
        {field(u['f_company'], '<input name="Firma" autocomplete="organization" required maxlength="120">')}
      </div>
      <div class="row2">
        {field(u['f_email'], '<input name="email" type="email" autocomplete="email" required maxlength="120" inputmode="email">')}
        {field(u['f_phone'], '<input name="Telefon" type="tel" autocomplete="tel" required maxlength="40" inputmode="tel">')}
      </div>
      {field(u['f_msg'], '<textarea name="Nachricht" rows="4" maxlength="3000"></textarea>')}
      <input type="hidden" name="Summe netto" value="">
      <input type="hidden" name="Sprache" value="{lang}">
    </fieldset>
  </div>
  <aside class="book-sum" aria-live="polite">
    <h2>{u['sum_h']}</h2>
    <dl><dt>{u['sum_pkg']}</dt><dd data-sum="pkg">–</dd><dt>{u['sum_photos']}</dt><dd data-sum="photos">{u['sum_none']}</dd></dl>
    <p class="total"><span>{u['sum_total']}</span> <strong data-sum="total">–</strong></p>
    <p class="note left">{u['sum_vat']}</p>
{form_end(lang, root, u['book_send'])}
    <p class="note left">{u['book_note']}</p>
  </aside>
</form>
{form_ok(lang)}
<section class="call">
  <h2>{u['call_h']}</h2>
  <p>{u['call_p']}</p>
  <p><a class="btn ghost" href="tel:{PHONE}">{u['call_btn']} {PHONE_H}</a></p>
</section>"""
    return page(lang, u["book_title"], u["book_desc"], alts[lang], body, root, alts, extra, cls="panel prose wide-panel")


# ---------- FAQ ----------
def faq_page(lang):
    u = U[lang]
    root = "../" * PATHS[lang]["faq"].count("/")
    alts = {l: "/" + PATHS[l]["faq"] for l in LANGS}
    body = f'<p class="crumb"><a href="{(root + PATHS[lang]["home"]) or "./"}">{u["home"]}</a></p>\n<h1>{u["faq_h1"]}</h1>\n<p class="intro">{u["faq_intro"]}</p>\n'
    for c, names in CATS.items():
        body += f'<h2 id="{c}">{names[lang]}</h2>\n{faq_items(lang, root, cat=c)}'
    body += f"""<div class="cta-box"><p class="big">{u['faq_cta']}</p>
<div class="cta"><a class="btn" href="{link(lang, root, '@book')}">{T[lang]['btn_book']}</a><a class="btn ghost" href="{link(lang, root, '#kontakt')}">{T[lang]['btn_contact']}</a><a class="btn ghost" href="tel:{PHONE}">{PHONE_H}</a></div></div>"""
    extra = ld(faq_ld(lang, FAQ), crumbs_ld([(u["home"], "/" + PATHS[lang]["home"]), (u["faq_h"], alts[lang])]))
    return page(lang, u["faq_title"], u["faq_desc"], alts[lang], body, root, alts, extra)


# ---------- Freelancer-Pool (jobs.py) ----------
def jobs_page(lang):
    """Seite für freie Mitarbeit. Bewusst ohne JobPosting-Angaben: es ist ein Pool, keine konkrete offene Stelle (siehe jobs.py)."""
    j, u = jobs.TEXT[lang], U[lang]
    root = "../" * jobs.PATHS[lang].count("/")
    alts = {l: "/" + jobs.PATHS[l] for l in LANGS}
    roles = "".join(f"<h3>{e(n)}</h3><p>{e(d)}</p>" for n, d in j["roles"])
    terms = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in j["terms"])
    todo = "".join(f"<li>{e(x)}</li>" for x in j["apply_list"])
    body = f"""<p class="crumb"><a href="{(root + PATHS[lang]["home"]) or "./"}">{u["home"]}</a></p>
<h1>{e(j["h1"])}</h1>
<p class="intro">{e(j["intro"])}</p>
<h2>{e(j["note_h"])}</h2>
<p>{e(j["note"])}</p>
<h2>{e(j["roles_h"])}</h2>
{roles}
<h2>{e(j["terms_h"])}</h2>
<dl class="facts">{terms}</dl>
<h2>{e(j["apply_h"])}</h2>
<p>{j["apply"]}</p>
<ul>{todo}</ul>
<p class="note left">{e(j["privacy"])}</p>
<p class="note left">{j["stand"]}: {datetime.date.today().strftime("%d.%m.%Y")}</p>"""
    return page(lang, j["title"] + " | Mayorov Media", j["desc"], alts[lang], body, root, alts,
                ld(crumbs_ld([(u["home"], "/" + PATHS[lang]["home"]), (j["h1"], alts[lang])])))


# ---------- Leistungsseiten, Fallbeispiele, Ratgeber (pages.py) ----------
UI_DE = {
    "home": "Startseite", "projects": "Projekte", "guides": "Ratgeber", "more": "Weiterlesen", "faq": "Häufige Fragen",
    "vimeo_note": "Ein Klick auf ein Video lädt es von Vimeo.", "play": "Video abspielen", "book_btn": "Paket buchen",
    "rating": "", "case": "Fallbeispiel", "guide": "Ratgeber",
    "projects_title": "Projekte: Eventfilm & Imagefilm Frankfurt | Mayorov Media",
    "projects_intro": "Fallbeispiele aus unserer Arbeit in Frankfurt und Rhein-Main: Konferenzaufzeichnung, Recruitingfilm, Interviewfilm und Eventfilm am selben Tag.",
    "guides_title": "Ratgeber Eventfilm: Kosten, Ablauf, Checklisten | Mayorov Media",
    "guides_intro": "Antworten auf die Fragen, die Veranstalter und Unternehmen vor einem Dreh haben: Kosten, Ablauf und Checklisten.",
    "author": ('<aside class="author"><strong>Über den Autor:</strong> Daniel Mayorov ist Gründer von Mayorov Media in Frankfurt und dreht '
          'Konferenzen, Firmenevents, Imagefilme und TV-Beiträge, unter anderem für den Hessischen Rundfunk (Doku-Reihe „Mittendrin – Flughafen Frankfurt“). '
          'Er ist Dozent für Bewegtbild an der Deutschen Akademie für Change &amp; Kommunikation (DEACK) und arbeitet in Frankfurt mit Partnern wie dem '
          'Businessfotografen Jens Braune zusammen.</aside>'),
    "cta": {
    "event": ("Sie planen eine Konferenz oder ein Firmenevent in Frankfurt oder Rhein-Main?",
              "Wählen Sie Ihr Paket online oder schicken Sie uns Datum und Programm. Pakete ab 890 € (2 Std.) · erster Schnitt in 48 Stunden · Fotos auf Wunsch.",
              "Paket buchen", "@book", "Angebot anfragen"),
    "firma": ("Sie möchten Ihr Unternehmen mit echten Menschen zeigen?",
              "Wir planen den Drehtag mit Ihnen so, dass Ihr Betrieb weiterläuft. Schreiben Sie uns kurz, was Sie vorhaben.",
              "Erstgespräch vereinbaren", "#kontakt", ""),
},
}
AUTHOR = UI_DE["author"]
# Startseite: Abschnitte, die es in allen drei Sprachen gibt
HOME_EXTRA = {
    "de": {"stats_label": 'Kennzahlen', "stats": [('10', 'Jahre Erfahrung'), ('400+', 'Events begleitet'), ('48 h', 'bis zum ersten Schnitt'), ('5,0 ★', 'bei Google')], "services_h": "Leistungen", "see_cases": "Fallbeispiele ansehen", "see_guides": "Ratgeber lesen",
           "team_h": "So arbeiten wir", "post_h": "Postproduktion", "post_p": "Die Hälfte eines Films entsteht am Schnittplatz. Vier kurze Clips zeigen Handgriffe aus unserer Nachbearbeitung.", "team_link": "So läuft ein Eventtag bei uns",
           "team_p": "Hinter jedem Film steht ein eingespieltes Team für Kamera, Ton, Licht, Bildregie und Schnitt. Drei kurze Einblicke zeigen, wie es bei uns am Set zugeht."},
    "en": {"stats_label": 'Key figures', "stats": [('10', 'years of experience'), ('400+', 'events covered'), ('48 h', 'to the first cut'), ('5.0 ★', 'on Google')], "services_h": "Services", "see_cases": "See case studies", "see_guides": "Read the guides",
           "team_h": "How we work", "post_h": "Post-production", "post_p": "Half of a film is made at the editing desk. Four short clips show techniques from our post-production.", "team_link": "What an event day looks like for us",
           "team_p": "Behind every film there is a well-rehearsed team for camera, sound, lighting, live vision mixing and editing. Three short clips show what it looks like on set."},
    "es": {"stats_label": 'Cifras', "stats": [('10', 'años de experiencia'), ('400+', 'eventos grabados'), ('48 h', 'hasta el primer montaje'), ('5,0 ★', 'en Google')], "services_h": "Servicios", "see_cases": "Ver casos prácticos", "see_guides": "Leer las guías",
           "team_h": "Así trabajamos", "post_h": "Posproducción", "post_p": "La mitad de un vídeo se hace en la sala de montaje. Cuatro clips breves muestran técnicas de nuestra posproducción.", "team_link": "Así es un día de evento con nosotros",
           "team_p": "Detrás de cada vídeo hay un equipo coordinado de cámara, sonido, iluminación, realización y montaje. Tres clips breves muestran cómo trabajamos en el set."},
}
SECTION = {"leistung": None, "projekt": ("projekte/", "Projekte"), "ratgeber": ("ratgeber/", "Ratgeber")}
# Themen-Schlagworte je Seite: sichtbar als Hashtags, verlinkt auf die passende Leistungsseite (interne Verlinkung)
EV, KO, FO, IM = "eventfilm-frankfurt/", "konferenz-video-frankfurt/", "eventfotograf-frankfurt/", "imagefilm-frankfurt/"
TAGS = {
    "/projekte/konferenz-aufzeichnung-medizin-gipfel/": [("Konferenzfilm", KO), ("Mehrkamera", KO), ("Kongress", KO), ("Frankfurt", "")],
    "/projekte/videodreh-klinik-op/": [("Klinikfilm", IM), ("Interview", IM), ("Medizin", IM)],
    "/projekte/recruitingfilm-geiger/": [("Recruitingfilm", IM), ("EmployerBranding", IM), ("Imagefilm", IM)],
    "/projekte/interviewfilm-frankfurt-mainufer/": [("Interviewfilm", IM), ("Wissenschaftsfilm", IM), ("Frankfurt", "")],
    "/projekte/ausstellungseroeffnung-museum-frankfurt/": [("Eventfilm", EV), ("Ausstellung", EV), ("Museum", EV), ("Frankfurt", "")],
    "/einblicke/eventtag-hinter-den-kulissen/": [("Eventfilm", EV), ("BehindTheScenes", EV), ("Eventfotografie", FO)],
    "/projekte/eventfilm-same-day-edit-frankfurt/": [("SameDayEdit", EV), ("Eventfilm", EV), ("Konferenz", KO), ("Frankfurt", "")],
    "/ratgeber/interview-video-unternehmen/": [("InterviewVideo", IM), ("Unternehmensfilm", IM), ("Imagefilm", IM)],
    "/ratgeber/konferenz-filmen-checkliste/": [("KonferenzFilmen", KO), ("Veranstalter", KO), ("Checkliste", KO)],
    "/ratgeber/eventvideo-verwendungen/": [("Eventvideo", EV), ("SocialMedia", EV), ("Eventfotos", FO)],
    "/ratgeber/eventfilm-kosten/": [("EventfilmKosten", EV), ("Preise", "buchen/"), ("Eventfilm", EV)],
}


def film_tile(vid, root, lang="de"):
    return video_tile(vid, f"{film_title(lang, vid)} ({FILME[vid]['len']})", root, ui(lang, "play"))


def _fig_sizes():
    """Breite/Höhe jedes Inhaltsbilds aus den deutschen Seiten (für die Kurzform {{FIG:datei|Text}})."""
    out = {}
    for p in PAGES:
        for m in re.finditer(r'assets/img/content/([^"]+)"[^>]*?width="(\d+)" height="(\d+)"', p["html"]):
            out[m.group(1)] = (m.group(2), m.group(3))
    return out


FIG = _fig_sizes()


def expand(html_, lang):
    """Löst die Kurzformen der übersetzten Seiten auf (siehe pages_en.py)."""
    m = LOC[lang]

    def fig(x):
        f, cap = x.group(1), x.group(2)
        w, h = FIG[f]
        return (f'<figure class="fig"><img src="{{{{ROOT}}}}assets/img/content/{f}" alt="{e(cap)}" loading="lazy" width="{w}" height="{h}">'
                f'<figcaption>{e(cap)}</figcaption></figure>')

    def quote(x):
        text, who = m.QUOTES[x.group(1)]
        return f'<blockquote class="quote"><p>“{e(text)}”</p><footer>{e(who)}</footer></blockquote>'

    html_ = re.sub(r"\{\{FIG:([^|}]+)\|([^}]+)\}\}", fig, html_)
    html_ = re.sub(r"\{\{Q:(\w+)\}\}", quote, html_)
    html_ = html_.replace("{{RATING}}", m.UI["rating"])
    return re.sub(r"\{\{P:([^}]+)\}\}", lambda x: "{{ROOT}}" + m.SLUGS[x.group(1)].lstrip("/"), html_)


# ---- 15.12.2026: eigener Behind-the-Scenes-Clip (liegt auf der Seite selbst, nicht bei Vimeo) und Standbilder daraus
BTS_CLIP = {
    "file": "behind-the-scenes-kongressfilm-frankfurt.mp4", "poster": "bts-kongressfilm-frankfurt.jpg", "dur": "PT14S", "date": "2026-12-15",
    "de": ("Behind the Scenes: Kongressfilm beim ESCRS-Kongress in Frankfurt",
           "14 Sekunden hinter den Kulissen: Kamera, Interview-Set, Drehplan und Schnitt direkt vor Ort bei einem Kongressfilm in Frankfurt."),
    "en": ("Behind the scenes: congress video at the ESCRS Congress in Frankfurt",
           "14 seconds behind the scenes: camera, interview set, shooting schedule and on-site editing for a congress video in Frankfurt."),
    "es": ("Entre bastidores: vídeo de congreso en el ESCRS de Fráncfort",
           "14 segundos entre bastidores: cámara, set de entrevista, plan de rodaje y montaje en el propio congreso en Fráncfort."),
}
BTS_STILLS = [  # (Datei, Bildtext de, en, es)
    ("bts-kamera-vorbereitung-kongress-frankfurt.jpg", "Vor dem Dreh: Objektive und Kamera werden vorbereitet.", "Before the shoot: lenses and camera are prepared.", "Antes del rodaje: se preparan los objetivos y la cámara."),
    ("bts-kameramann-dreh-kongress-frankfurt.jpg", "Kameramann von Mayorov Media beim Dreh auf einem Kongress in Frankfurt.", "Mayorov Media camera operator filming at a congress in Frankfurt.", "Operador de cámara de Mayorov Media rodando en un congreso en Fráncfort."),
    ("bts-kameramann-gimbal-messehalle-frankfurt.jpg", "Kamera auf dem Gimbal in der Ausstellungshalle.", "Camera on a gimbal in the exhibition hall.", "Cámara sobre gimbal en el pabellón de exposición."),
    ("bts-team-besprechung-drehplan-kongress.jpg", "Team-Besprechung mit Drehplan während des Kongresses.", "Team briefing with the shooting schedule during the congress.", "Reunión de equipo con el plan de rodaje durante el congreso."),
    ("bts-schnitt-vor-ort-kongress-frankfurt.jpg", "Schnitt direkt vor Ort: Ton und Bild werden noch am Kongresstag geprüft.", "Editing on site: sound and picture are checked on the congress day itself.", "Montaje en el lugar: sonido e imagen se revisan el mismo día del congreso."),
    ("bts-videoschnitt-kongressfilm-frankfurt.jpg", "Der Kongressfilm entsteht am Schnittplatz in der Halle.", "The congress video takes shape at the editing desk in the hall.", "El vídeo del congreso toma forma en el puesto de montaje del pabellón."),
]
BTS_H = {"de": ("Hinter den Kulissen eines Kongressfilms", "Clip direkt auf dieser Seite, mit Ton."),
         "en": ("Behind the scenes of a congress video", "Clip hosted on this page, with sound."),
         "es": ("Entre bastidores de un vídeo de congreso", "Clip alojado en esta página, con sonido.")}


def bts_block(lang, root, with_video=True, n=6):
    li = {"de": 1, "en": 2, "es": 3}[lang]
    t, d = BTS_CLIP[lang]
    vid = ""
    if with_video:
        vid = (f'<figure class="selfvid"><video controls playsinline preload="none" poster="{root}assets/img/video/{BTS_CLIP["poster"]}" '
               f'width="1280" height="720" aria-label="{e(t)}"><source src="{root}assets/video/{BTS_CLIP["file"]}" type="video/mp4"></video>'
               f'<figcaption>{e(t)}. {BTS_H[lang][1]}</figcaption></figure>')
    pics = "".join(f'<figure><img src="{root}assets/img/content/{s[0]}" alt="{e(s[li])}" loading="lazy" width="1600" height="900"></figure>' for s in BTS_STILLS[:n])
    return f'{vid}<div class="gal bts">{pics}</div>'


def bts_ld(lang):
    t, d = BTS_CLIP[lang]
    return {"@type": "VideoObject", "name": t, "description": d, "thumbnailUrl": f"{SITE}/assets/img/video/{BTS_CLIP['poster']}",
            "uploadDate": BTS_CLIP["date"], "duration": BTS_CLIP["dur"], "contentUrl": f"{SITE}/assets/video/{BTS_CLIP['file']}", "inLanguage": lang}


VALUE_H2 = {"en": "Our added value", "es": "Nuestro valor añadido"}  # sonst stünde die erste Überschrift der Seite zweimal da

MID_IMG = {  # großes Bild in der Seitenmitte der Leistungsseiten: Datei in static/img/content, Bildtext je Sprache
    "/eventfilm-frankfurt/": ("kameramann-eventfilm-gegenlicht.jpg", 2400, 1600,
        {"de": "Kameramann von Mayorov Media filmt ein Event im Gegenlicht", "en": "Mayorov Media camera operator filming an event against the stage lights", "es": "Operador de cámara de Mayorov Media grabando un evento a contraluz"}),
    "/imagefilm-frankfurt/": ("interview-dreh-lager-team.jpg", 1800, 1350,
        {"de": "Interview-Dreh im Lager: Team, Licht und zwei Kameras", "en": "Interview shoot in a warehouse: crew, light and two cameras", "es": "Rodaje de entrevista en un almacén: equipo, luz y dos cámaras"}),
    "/konferenz-video-frankfurt/": ("bts-schnitt-vor-ort-kongress-frankfurt.jpg", 1600, 900,
        {"de": "Schnitt direkt vor Ort während eines Kongresses in Frankfurt", "en": "Editing on site during a congress in Frankfurt", "es": "Montaje en el lugar durante un congreso en Fráncfort"}),
    "/videograf-frankfurt/": ("recruitingfilm-handkamera-halle.jpg", 1600, 1069,
        {"de": "Kameramann mit Handkamera beim Dreh in einer Halle", "en": "Camera operator with handheld camera on a shoot", "es": "Operador con cámara en mano durante un rodaje"}),
}


def tighten(body, lang, root, de_path):
    """Leistungsseiten straffen, ohne Inhalt zu streichen (Daniel, 18.12.2026):
    kurze Abschnitte paarweise nebeneinander, Fragen zum Aufklappen, in der Mitte ein großes Bild und ein Kundenzitat."""
    parts = re.split(r"(?=<h2[ >])", body)
    intro, secs = parts[0], parts[1:]
    txt = lambda h: re.sub(r"<[^>]+>", "", h)
    # Kundenzitat aus dem Preisabschnitt nach oben holen (das längere, zweite, falls es zwei gibt)
    pull = ""
    quotes = re.findall(r'<blockquote class="quote">.*?</blockquote>', body, re.S)
    if len(quotes) >= 2:
        q = quotes[1]
        secs = [x.replace(q, "", 1) for x in secs]
        pull = q.replace('class="quote"', 'class="quote pull"', 1)
    mid = ""
    if de_path in MID_IMG:
        fn, w, h, alt = MID_IMG[de_path]
        mid = f'<figure class="mid-fig"><img src="{root}assets/img/content/{fn}" alt="{e(alt[lang])}" loading="lazy" width="{w}" height="{h}"></figure>'
    out, i, placed = [], 0, False

    def short(x):
        rest = x[x.index("</h2>") + 5:].strip()
        if re.search(r"<(div|figure|blockquote|h3|ol|table|details)\b|class=\"(kern|more)\"", rest):
            return False
        return len(txt(rest)) <= 520

    def faq(x):
        rest = x[x.index("</h2>") + 5:].strip()
        if not re.fullmatch(r"(?:<h3>.*?</h3>\s*<p>.*?</p>\s*)+", rest, re.S):
            return x
        items = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", rest, re.S)
        return x[:x.index("</h2>") + 5] + "\n" + "".join(f'<details class="qa"><summary>{q}</summary><div><p>{a}</p></div></details>\n' for q, a in items)

    while i < len(secs):
        x = faq(secs[i])
        if i + 1 < len(secs) and short(secs[i]) and short(secs[i + 1]):
            out.append(f'<div class="duo"><section>{secs[i]}</section><section>{secs[i + 1]}</section></div>\n')
            i += 2
        else:
            out.append(x)
            i += 1
        # Bild und Zitat nach dem Ablauf (nummerierte Schritte), sonst nach dem dritten Block
        if not placed and (mid or pull) and ('class="steps"' in out[-1] or len(out) == 3):
            out.append(f'<div class="mid-break">{mid}{pull}</div>\n')
            placed = True
    if not placed and (mid or pull):
        out.append(f'<div class="mid-break">{mid}{pull}</div>\n')
    return intro + "".join(out)


def content_page(p0, lang="de"):
    p = loc_page(p0, lang)
    de_path = p0["path"]
    root = "../" * (p["path"].strip("/").count("/") + 1)
    body = p["html"] if lang == "de" else expand(p["html"], lang)
    body = re.sub(r"\{\{VID:(\d+)\}\}", lambda m: film_tile(m.group(1), root, lang), body)
    h2s = re.findall(r"<h2>(.*?)</h2>", body)
    if p["videos"]:
        i = body.find('<div class="vgrid">')
        j = body.find("</div>", i) + 6 if i >= 0 else -1
        if j > 5:
            body = body[:j] + f'<p class="fine">{ui(lang, "vimeo_note")}</p>' + body[j:]
    if de_path == "/eventfotograf-frankfurt/":
        gi = 1 if lang == "de" else 2
        gal = "".join(f'<figure><img src="{root}assets/img/gallery/{g[0]}" alt="{e(g[gi])}" loading="lazy" width="1200" height="800"></figure>' for g in GALLERY)
        body = body.replace(f"<h2>{h2s[0]}</h2>", f'<div class="gal">{gal}</div>\n<h2>{h2s[0]}</h2>', 1)
    if de_path == "/einblicke/eventtag-hinter-den-kulissen/":
        body = body.replace(f"<h2>{h2s[0]}</h2>", f'<h2>{BTS_H[lang][0]}</h2>\n{bts_block(lang, root)}\n<h2>{h2s[0]}</h2>', 1)
    if de_path == "/konferenz-video-frankfurt/":
        body = body.replace(f"<h2>{h2s[1]}</h2>", f'{bts_block(lang, root, with_video=False, n=3)}\n<h2>{h2s[1]}</h2>', 1)
    if de_path == "/eventfilm-frankfurt/":
        tt = T[lang]
        body += (f'\n<h2 id="arbeitsweise">{tt["service_h"]}</h2>\n<p>{tt["lead"]}</p>\n<ul class="kern">{"".join(f"<li>{x}</li>" for x in tt["service_points"])}</ul>'
                 f'\n<h2>{VALUE_H2.get(lang, tt["value_h"])}</h2>\n<ul class="kern">{"".join(f"<li>{x}</li>" for x in tt["value_points"])}</ul>')
    # Abläufe „1. … 2. …" als nummerierte Schritte statt Punkt plus Ziffer
    body = re.sub(r"<ul>(<li><strong>1\. .*?)</ul>", lambda m: '<ol class="steps">' + re.sub(r":</strong>", "</strong>", re.sub(r"<li><strong>\d+\. ", "<li><strong>", m.group(1))) + "</ol>", body, flags=re.S)
    if p["kind"] == "leistung" and p["cta"] == "event":
        h3 = re.search(r"<h3>(.*?)</h3>", body).group(0)
        body = body.replace(h3, f'<p><a class="btn" href="{root}{PATHS[lang]["book"]}">{ui(lang, "book_btn")}</a></p>\n{h3}', 1)
    if p["kind"] == "leistung":
        body = tighten(body, lang, root, de_path)
    home_href = (root + PATHS[lang]["home"]) or "./"
    sec = {"leistung": None, "projekt": ("/projekte/", ui(lang, "projects")), "ratgeber": ("/ratgeber/", ui(lang, "guides"))}[p["kind"]]
    crumb = f'<p class="crumb"><a href="{home_href}">{ui(lang, "home")}</a>' + (f' › <a href="{root}{lpath(lang, sec[0]).strip("/")}/">{sec[1]}</a>' if sec else "") + "</p>"
    tags = ""
    if lang == "de" and de_path in TAGS:
        tags = '<p class="tags">' + " ".join(f'<a href="{root}{h}">#{n}</a>' for n, h in TAGS[de_path]) + "</p>"
    more = ""
    if p0["links"]:
        items = ""
        for h, t in p0["links"]:
            if lang != "de":
                tp = loc_page(BY_PATH[h], lang)
                pre = {"projekt": ui(lang, "case") + ": ", "ratgeber": ui(lang, "guide") + ": ", "leistung": ""}[tp["kind"]]
                t = pre + tp["h1"]
            items += f'<li><a href="{root}{lpath(lang, h).lstrip("/")}">{e(t)}</a></li>'
        more = f'<h2>{ui(lang, "more")}</h2><ul class="more">{items}</ul>'
    c = ui(lang, "cta")[p["cta"] or "event"]
    second = f'<a class="btn ghost" href="{home_href}#kontakt">{c[4]}</a>' if c[4] else ""
    cta_box = (f'<div class="cta-box"><p class="big">{c[0]}</p><p>{c[1]}</p><div class="cta"><a class="btn" href="{link(lang, root, c[3])}">{c[2]}</a>{second}'
               f'<a class="btn ghost" href="tel:{PHONE}">{PHONE_H}</a></div><p class="note">{mail_link()} · <a href="{root}{PATHS[lang]["faq"]}">{ui(lang, "faq")}</a></p></div>')
    author = ui(lang, "author") if p["kind"] in ("projekt", "ratgeber") else ""
    lk = LOOK[lang]
    if de_path == "/projekte/videodreh-klinik-op/":
        yt = (f'<button class="vid" type="button" data-yt="{YT_FILM["id"]}" aria-label="{e(ui(lang, "play"))}: {e(YT_FILM["title"])}">'
              f'<img src="{root}assets/img/video/yt-{YT_FILM["id"]}.jpg" alt="" loading="lazy" width="960" height="540">'
              f'<span class="play" aria-hidden="true"></span><span class="vt">{e(YT_FILM["title"])}</span></button>')
        body += f'\n<h2>{lk["film_h"]}</h2>\n<div class="vgrid one">{yt}</div><p class="fine">{lk["yt_note"]}</p>'
    lead_fig, facts = "", ""
    if p["kind"] == "projekt":
        m = re.search(r'<figure class="fig">.*?</figure>', body, re.S)
        if m:
            lead_fig = "\n" + m.group(0).replace('class="fig"', 'class="lead-fig"', 1).replace(' loading="lazy"', ' fetchpriority="high"', 1)
            body = body.replace(m.group(0), "", 1)
        m = re.search(r'<dl class="facts">.*?</dl>', body, re.S)
        if m:
            facts = "\n" + m.group(0)
            body = body.replace(m.group(0), "", 1)
    if de_path in LEAD_IMG:
        d, fn = LEAD_IMG[de_path]
        lead_fig = f'\n<figure class="lead-fig{" ganz" if fn == "eventfilm-rooftop-sommerfest.jpg" else ""}"><img src="{root}assets/img/{d}/{fn}" alt="{e(p["h1"])}" width="2400" height="1600" fetchpriority="high"></figure>'
    if (p["cta"] or "event") == "event":
        side = (f'<aside class="page-side"><p class="side-h">{lk["side_h"]}</p><p class="side-vat">{lk["side_vat"]}</p><ul>{"".join(f"<li>{x}</li>" for x in lk["side_points"])}</ul>'
                f'<a class="btn" href="{link(lang, root, c[3])}">{c[2]}</a><a class="side-tel" href="tel:{PHONE}">{PHONE_H}</a></aside>')
    else:
        side = (f'<aside class="page-side"><p class="side-h">{lk["side_h_firma"]}</p><p>{c[1]}</p>'
                f'<a class="btn" href="{link(lang, root, c[3])}">{c[2]}</a><a class="side-tel" href="tel:{PHONE}">{PHONE_H}</a></aside>')
    html_ = (f'{crumb}\n<p class="kick">{e(p["kicker"])}</p>\n<h1>{e(p["h1"])}</h1>{lead_fig}{facts}\n'
             f'<div class="page-cols"><div class="page-main">{body}{tags}{more}</div>{side}</div>\n{cta_box}\n{author}')
    url = SITE + p["path"]
    alts = {l: lpath(l, de_path) for l in LANGS}
    if p0.get("de_only"):
        alts = {"de": de_path, "en": "/" + PATHS["en"]["home"], "es": "/" + PATHS["es"]["home"], "_de_only": True}
    graph, og = [], "/assets/img/share.jpg"
    trail = [(ui(lang, "home"), "/" + PATHS[lang]["home"])] + ([(sec[1], lpath(lang, sec[0]))] if sec else []) + [(p["h1"], p["path"])]
    if p["kind"] == "leistung":
        graph.append({"@type": "Service", "name": p["h1"], "description": p["desc"], "url": url, "areaServed": "Frankfurt Rhein-Main", "provider": BIZ})
    else:
        art = {"@type": "Article", "headline": p["h1"], "description": p["desc"], "mainEntityOfPage": url, "datePublished": "2026-12-07", "dateModified": TODAY, "inLanguage": lang,
               "author": {"@type": "Person", "name": "Daniel Mayorov", "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": "Mayorov Media", "url": SITE + "/", "logo": SITE + "/assets/img/logo.png"}}
        if p["image"]:
            og = f"/assets/img/content/{p['image']}"
            art["image"] = SITE + og
        graph.append(art)
    graph.append(crumbs_ld(trail))
    if p["faq"]:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    if de_path == "/einblicke/eventtag-hinter-den-kulissen/":
        graph.append(bts_ld(lang))
    by = {"de": "ein Film von Mayorov Media, Frankfurt.", "en": "a film by Mayorov Media, Frankfurt.", "es": "un vídeo de Mayorov Media, Fráncfort."}[lang]
    for vid in p0["videos"]:
        f = FILME[vid]
        graph.append({"@type": "VideoObject", "name": film_title(lang, vid), "description": f"{film_title(lang, vid)} – {by}",
                      "thumbnailUrl": f"{SITE}/assets/img/video/{vid}.jpg", "uploadDate": f["date"], "duration": f["dur"],
                      "embedUrl": f"https://player.vimeo.com/video/{vid}"})
    return page(lang, p["title"], p["desc"], p["path"], html_, root, alts=alts, extra=ld(*graph), og_image=og, og_type="website" if p["kind"] == "leistung" else "article", cls="panel prose k-" + p["kind"])


BY_PATH = {p["path"]: p for p in PAGES}

PROJ_GO = {"de": "Projekt ansehen", "en": "View project", "es": "Ver proyecto"}
REDIRECTS = {"/blog-1/": "/blog/", "/imprint/": "/impressum/"}


def overview(kind, lang="de", extra_cards=""):
    key = {"projekt": "projects", "ratgeber": "guides"}[kind]
    de_path = {"projekt": "/projekte/", "ratgeber": "/ratgeber/"}[kind]
    path = lpath(lang, de_path)
    root = "../" * (path.strip("/").count("/") + 1)
    title, h1, intro = ui(lang, key + "_title"), ui(lang, key), ui(lang, key + "_intro")
    cards, n = "", 0
    for p0 in sorted(PAGES, key=lambda x: (x["path"] != PROJ_FIRST, x["path"] == PROJ_LAST)):
        if p0["kind"] != kind or not avail(p0, lang):
            continue
        p = loc_page(p0, lang)
        href = f'{root}{p["path"].strip("/")}/'
        if kind == "projekt":
            # Projekte als Bildraster: großes Foto, Thema, Titel, Kurztext erst beim Überfahren (17.12.2026)
            n += 1
            cards += (f'<a class="proj-card{" feat" if n == 1 else ""}" href="{href}">'
                      f'<img src="{root}assets/img/content/{p["image"]}" alt="" loading="{"eager" if n == 1 else "lazy"}" width="1600" height="900">'
                      f'<span class="proj-no" aria-hidden="true">{n:02d}</span>'
                      f'<span class="proj-txt"><span class="proj-kick">{e(p["kicker"])}</span><h2>{e(p["h1"])}</h2>'
                      f'<span class="proj-desc" data-nosnippet><span>{e(p["desc"])}</span></span><span class="proj-go">{PROJ_GO[lang]}</span></span></a>')
            continue
        img = f'<img src="{root}assets/img/content/{p["image"]}" alt="" loading="lazy" width="640" height="360">' if p["image"] else '<span class="noimg" aria-hidden="true"></span>'
        cards += f'<a class="post-card" href="{href}">{img}<div><p class="date topic">{e(p["kicker"])}</p><h2>{e(p["h1"])}</h2><p data-nosnippet>{e(p["desc"])}</p></div></a>'
    home_href = (root + PATHS[lang]["home"]) or "./"
    grid = f'<div class="proj-grid">{cards}</div>' if kind == "projekt" else f'<div class="posts">{cards}{extra_cards}</div>'
    body = f'<p class="crumb"><a href="{home_href}">{ui(lang, "home")}</a></p><h1>{h1}</h1><p class="intro">{intro}</p>{grid}'
    alts = {l: lpath(l, de_path) for l in LANGS}
    return page(lang, title, intro, path, body, root, alts=alts, cls="panel prose" + (" roomy" if kind == "projekt" else ""), extra=ld(crumbs_ld([(ui(lang, "home"), "/" + PATHS[lang]["home"]), (h1, path)])))


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(HERE, "static"), os.path.join(OUT, "assets"))
    urls = []
    for lang in LANGS:
        for kind, fn in (("home", home), ("book", booking), ("faq", faq_page)):
            write(PATHS[lang][kind] + "index.html", fn(lang))
            urls.append("/" + PATHS[lang][kind])
    for lang in LANGS:
        write(jobs.PATHS[lang] + "index.html", jobs_page(lang))
        urls.append("/" + jobs.PATHS[lang])
    noidx = lambda h: h.replace('content="index, follow', 'content="noindex, follow')  # Rechtsseiten nicht in Google (Privatadresse)
    write("impressum/index.html", noidx(page("de", "Impressum | Mayorov Media", "Impressum von Mayorov Media, Frankfurt am Main.", "/impressum/", LEGAL["impressum"], "../")))
    ds = LEGAL["datenschutz"].replace("{{FORMULAR}}", LEGAL["formular_dienst" if W3F_KEY else "formular_mail"])
    write("datenschutz/index.html", noidx(page("de", "Datenschutzerklärung | Mayorov Media", "Datenschutzerklärung von Mayorov Media.", "/datenschutz/", ds, "../")))
    blog_cards = ""
    for p in POSTS:
        blog_cards += f"""<a class="post-card" href="HREF{p['slug']}/">
  <img src="../assets/img/gallery/{p['image']}" alt="" loading="lazy" width="1200" height="800">
  <div><p class="date">{p['date_h']}</p><h2>{e(p['title'])}</h2><p data-nosnippet>{e(p['teaser'])}</p></div>
</a>"""
        art = {"@type": "BlogPosting", "headline": p["title"], "description": p["teaser"], "datePublished": p["date"], "dateModified": TODAY, "inLanguage": "de",
               "author": {"@type": "Person", "name": "Daniel Mayorov"}, "publisher": {"@type": "Organization", "name": "Mayorov Media", "url": SITE + "/"},
               "image": f"{SITE}/assets/img/gallery/{p['image']}", "mainEntityOfPage": f"{SITE}/blog/{p['slug']}/"}
        body = f"""<p class="crumb"><a href="../../">Startseite</a> › <a href="../">Blog</a></p>
<h1>{e(p['title'])}</h1>
<p class="date">{p['date_h']}</p>
<img class="post-img" src="../../assets/img/gallery/{p['image']}" alt="{e(p['image_alt'])}" width="1200" height="800">
{re.sub(r"\{\{SQ:(\d+)\}\}", lambda m: video_tile(m.group(1), f"{FILME[m.group(1)]['title']} ({FILME[m.group(1)]['len']})", "../../", "Video abspielen", sq=True), p['html'])}
{AUTHOR}"""
        write(f"blog/{p['slug']}/index.html", page("de", p["title"] + ("" if len(p["title"]) > 45 else " | Mayorov Media"), p["teaser"], f"/blog/{p['slug']}/", body, "../../",
                                                    extra=ld(art, crumbs_ld([("Startseite", "/"), ("Blog", "/blog/"), (p["title"], f"/blog/{p['slug']}/")])),
                                                    og_image=f"/assets/img/gallery/{p['image']}", og_type="article"))
        urls.append(f"/blog/{p['slug']}/")
    blog_intro = "Einblicke in Dreharbeiten, Abläufe und Tipps rund um Eventfilm und Eventfotografie in Frankfurt und Rhein-Main."
    write("blog/index.html", page("de", "Blog: Eventfilm & Eventfotografie in Frankfurt | Mayorov Media", blog_intro, "/blog/",
                                  f'<p class="crumb"><a href="../">Startseite</a></p><h1>Blog</h1><p class="intro">{blog_intro}</p><div class="posts">{blog_cards.replace("HREF", "")}</div>'
                                  '<p class="note left">Mehr zum Lesen: <a href="../ratgeber/">Ratgeber</a> · <a href="../projekte/">Projekte</a> · <a href="../faq/">Häufige Fragen</a></p>', "../"))
    for lang in LANGS:
        for p in PAGES:
            if not avail(p, lang):
                continue
            path = lpath(lang, p["path"])
            write(path.strip("/") + "/index.html", content_page(p, lang))
            urls.append(path)
        write(lpath(lang, "/projekte/").strip("/") + "/index.html", overview("projekt", lang))
        write(lpath(lang, "/ratgeber/").strip("/") + "/index.html", overview("ratgeber", lang, blog_cards.replace("HREF", "../blog/") if lang == "de" else ""))
        urls += [lpath(lang, "/projekte/"), lpath(lang, "/ratgeber/")]
    urls += ["/blog/"]
    nf = page("de", "Seite nicht gefunden | Mayorov Media", "Diese Seite gibt es nicht.", "/404.html",
              '<h1>Seite nicht gefunden</h1><p>Diese Seite gibt es nicht (mehr).</p><p><a class="btn" href="/">Zur Startseite</a></p>', "/")
    write("404.html", nf.replace('content="index, follow', 'content="noindex, follow'))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    # Alte Carrd-Adressen (aus der Search Console, 10.12.2026) auf die neuen Seiten umleiten.
    # GitHub Pages kann keine Server-Weiterleitung; sofortige Meta-Weiterleitung wertet Google als dauerhafte Umleitung.
    for old, new in REDIRECTS.items():
        write(old.strip("/") + "/index.html", f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Weiterleitung</title>
<link rel="canonical" href="{SITE}{new}"><meta http-equiv="refresh" content="0; url={new}">
<script>location.replace("{new}")</script></head><body><p><a href="{new}">Weiter zu {SITE}{new}</a></p></body></html>
''')
    write(".nojekyll", "")
    # Seit der Domain-Umstellung am 08.12.2026 immer: ohne diese Datei verliert GitHub Pages die eigene Domain.
    write("CNAME", DOMAIN + "\n")
    print("gebaut:", len(urls), "Seiten | Kontaktadresse:", bool(EMAIL), "| Formular-Dienst:", "Web3Forms" if W3F_KEY else "nein (Mailprogramm)", "| CNAME:", DOMAIN)
    return urls


if __name__ == "__main__":
    main()

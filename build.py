#!/usr/bin/env python3
"""Baut die Website als statische Seiten in den Ordner docs/.

Aufruf:   python3 build.py
Inhalte:  content.py  Startseite DE/EN, Blog, Impressum, Datenschutz
          i18n.py     Startseite ES, Navigation, Buchung, Formular, Referenzen (DE/EN/ES)
          pages.py    Leistungsseiten, Fallbeispiele, Ratgeber, Filmverzeichnis
          faq.py      Häufige Fragen (DE/EN/ES)
          static/     Bilder, CSS, JavaScript
Schalter: web3forms_key.txt   Zugangsschlüssel des Formular-Dienstes (ohne Datei öffnet das Formular das Mailprogramm)
          CUSTOM_DOMAIN=1     schreibt docs/CNAME für die eigene Domain (erst bei der Umstellung setzen)
"""
import datetime, html, json, os, re, shutil
from content import T, VIDEOS, GALLERY, LOGOS, REVIEWS, POSTS, LEGAL
from pages import PAGES, FILME
from faq import FAQ, CATS
from i18n import PATHS, HOME_SEO, ES, U, REFS, HR_FILM

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "docs")
DOMAIN = "mayorovmedia.com"
SITE = "https://" + DOMAIN
CAL = "https://calendly.com/eventfilm-frankfurt-team"
PHONE, PHONE_H = "+4917622662285", "+49 176 22662285"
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
       "address": {"@type": "PostalAddress", "streetAddress": "Seehofstr. 35", "postalCode": "60594", "addressLocality": "Frankfurt am Main", "addressRegion": "Hessen", "addressCountry": "DE"},
       "areaServed": [{"@type": "City", "name": "Frankfurt am Main"}, {"@type": "AdministrativeArea", "name": "Rhein-Main-Gebiet"}],
       "founder": {"@type": "Person", "name": "Daniel Mayorov"}, "knowsLanguage": ["de", "en"],
       "sameAs": ["https://vimeo.com/mayorovmedia", "https://share.google/VeqyclJT7M4jQGLSe"]}


def mail_link():
    return f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ""


def fill(s, root=""):
    return (s.replace("{{MAIL}}", mail_link()).replace("{{PHONE}}", f'<a href="tel:{PHONE}">{PHONE_H}</a>')
            .replace("{{ROOT}}", root).replace("{{CAL}}", CAL))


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


def head(lang, title, desc, root, path, alts=None, extra="", og_image="/assets/img/share.jpg", og_type="website"):
    canon = SITE + path
    alt = ""
    if alts:
        for l, p in alts.items():
            alt += f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">\n'
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alts["de"]}">\n'
    loc = {"de": "de_DE", "en": "en_GB", "es": "es_ES"}[lang]
    return f"""<!doctype html>
<html lang="{lang}">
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
<meta name="theme-color" content="#000000">
<link rel="icon" type="image/png" href="{root}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/source-sans-3-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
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
    <nav aria-label="{T[lang]['nav_label']}">{items}</nav>
    <a class="btn small" href="{link(lang, root, '@book')}">{u['book_btn']}</a>
    <div class="langs" role="group" aria-label="Sprache / Language / Idioma">{sw}</div>
  </div>
</header>
"""


def footer(lang, root):
    t, u = T[lang], U[lang]
    services = "".join(f'<li><a href="{root}{p["path"].strip("/")}/">{e(p["h1"])}{"" if lang == "de" else " (DE)"}</a></li>' for p in PAGES if p["kind"] == "leistung")
    more = "".join(f'<li><a href="{link(lang, root, tg)}">{n}</a></li>' for n, tg in u["foot_links"])
    conf = {"key": W3F_KEY, "mail": EMAIL, "lang": lang, "msg": {k: u[k] for k in ("err", "err_fast", "err_links", "err_limit", "sending", "sum_none", "mail_hint")}}
    return f"""<footer class="foot">
  <div class="foot-in">
    <div><img src="{root}assets/img/logo.png" alt="Mayorov Media" width="84" height="53" loading="lazy"><p>{u['foot_claim']}</p></div>
    <div><h2>{u['foot_services']}</h2><ul>{services}</ul></div>
    <div><h2>{u['foot_more']}</h2><ul>{more}</ul></div>
    <div><h2>{u['foot_contact']}</h2><p>Mayorov Media<br>Seehofstr. 35<br>60594 Frankfurt am Main</p><p><a href="tel:{PHONE}">{PHONE_H}</a><br>{mail_link()}</p></div>
  </div>
  <p class="legal">© {datetime.date.today().year} Mayorov Media · <a href="{root}impressum/">{t['imprint']}</a> · <a href="{root}datenschutz/">{t['privacy']}</a> · <a href="#" id="open_preferences_center">{t['cookies']}</a></p>
</footer>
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
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


# ---------- Bausteine ----------
def video_tile(vid, title, root, play, h=""):
    return (f'<button class="vid" type="button" data-vimeo="{vid}" data-h="{h}" aria-label="{e(play)}: {e(title)}">'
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
    return f'<div class="form-ok" role="status" hidden tabindex="-1"><p class="big">{u["ok_h"]}</p><p>{u["ok_p"]} <a href="tel:{PHONE}">{PHONE_H}</a></p></div>'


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
    strip = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s))
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f[lang][0], "acceptedAnswer": {"@type": "Answer", "text": strip(f[lang][1])}} for f in items]}


ES_TITLES = {"1053796329": "Vídeo de evento: fiesta de verano de Gauditours", "987127540": "Vídeo de evento: Brand USA, celebración del Día de la Independencia",
             "1010291924": "Vídeo de evento: inauguración de hotel CommerzReal", "1019813680": "Vídeo de evento: fiesta de empresa de Geiger",
             "718310627": "Vídeo de evento: final de copa de fútbol", "751280973": "Vídeo de evento: Investment Management Exhibition, Steigenberger Frankfurt",
             "885716472": "CVENT en Spark – evento para clientes"}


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
        pk += f"""<article class="pkg">
  <h3>{e(p['name'])}</h3>
  <p class="price"><span>€</span>{p['price']}</p>
  <p class="pkg-d">{e(p['desc'])}</p>
  <ul>{feats}</ul>
  <a class="btn" href="{root}{PATHS[lang]['book']}?paket={p['key']}">{e(p['btn'])}</a>
</article>"""
    gi = 1 if lang == "de" else 2
    gal = "".join(f'<figure><img src="{root}assets/img/gallery/{g[0]}" alt="{e(g[gi])}" loading="lazy" width="1200" height="800"></figure>' for g in GALLERY)
    revs = ""
    for r in REVIEWS:
        revs += f"""<figure class="rev">
  <figcaption><span class="av" style="background:{r['col']}">{e(r['ini'])}</span>{e(r['name'])}</figcaption>
  <div class="stars" aria-label="{t['stars']}">★★★★★</div>
  <blockquote>{e(r['text'])}</blockquote>
</figure>"""
    leistungen = ""
    if lang == "de":
        cards = "".join(f'<a class="card" href="{p["path"].strip("/")}/"><h3>{e(p["h1"])}</h3><p>{e(p["desc"])}</p></a>' for p in PAGES if p["kind"] == "leistung")
        leistungen = f"""<section class="panel" id="leistungen">
  <h2>Leistungen</h2>
  <div class="cards">{cards}</div>
  <p class="note"><a href="projekte/">Fallbeispiele ansehen</a> · <a href="ratgeber/">Ratgeber lesen</a></p>
</section>

"""
    cta = f"""<div class="cta">
  <a class="btn" href="{root}{PATHS[lang]['book']}">{t['btn_book']}</a>
  <a class="btn ghost" href="#kontakt">{t['btn_contact']}</a>
</div>"""
    h = head(lang, t["title"], t["desc"], root, alts[lang], alts, extra) + nav(lang, root, alts)
    h += f"""<main id="main">
<section class="hero">
  <video class="hero-bg" autoplay muted loop playsinline preload="metadata" poster="{root}assets/img/hero-poster.jpg" aria-hidden="true"><source src="{root}assets/video/bg.mp4" type="video/mp4"></video>
  <div class="hero-in">
    <h1>{t['h1']}</h1>
    <p class="kicker">{t['kicker']}</p>
    <p class="sub">{t['sub']}</p>
    <p class="lead">{t['lead']}</p>
    <p class="lead"><strong>{t['lead2']}</strong></p>
    {cta}
  </div>
</section>

<section class="panel" id="track">
  <h2>{t['track_h']}</h2>
  <p class="big">{t['track_big']}</p>
  <p>{t['track_p']}</p>
  <ul class="logos" aria-label="{t['logos_label']}">{logos}</ul>
  <h3 class="sub-h">{u['refs_h']}</h3>
  <ul class="points refs">{refs}</ul>
  <div class="vgrid one">{video_tile(HR_FILM['id'], HR_FILM[lang], root, t['play'])}</div>
</section>

<section class="panel" id="service">
  <h2>{t['service_h']}</h2>
  <p class="kicker">{t['kicker']}</p>
  <p>{t['service_intro']}</p>
  <ul class="points">{"".join(f"<li>{x}</li>" for x in t["service_points"])}</ul>
  {cta}
</section>

{leistungen}<section class="panel" id="filme">
  <h2>{t['films_h']}</h2>
  <p class="note">{t['films_note']}</p>
  <div class="vgrid">{vids}</div>
</section>

<section class="panel" id="mehrwert">
  <h2>{t['value_h']}</h2>
  <ul class="points">{"".join(f"<li>{x}</li>" for x in t["value_points"])}</ul>
</section>

<section class="panel" id="eindruecke">
  <h2>{t['gallery_h']}</h2>
  <div class="gal">{gal}</div>
</section>

<section class="panel" id="preise">
  <h2>{t['prices_h']}</h2>
  <p>{t['prices_intro']}</p>
  <div class="pkgs">{pk}</div>
  <p class="note"><strong>{t['prices_note']}</strong></p>
</section>

<section class="wide" id="stimmen">
  <h2>{t['reviews_h']}</h2>
  <p class="g"><img src="{root}assets/img/logos/google.svg" alt="Google" height="18"> <span class="stars">★★★★★</span> {t['reviews_sub']}</p>
  <div class="revs" tabindex="0">{revs}</div>
  <p><a href="https://share.google/VeqyclJT7M4jQGLSe" target="_blank" rel="noopener">{t['reviews_all']}</a></p>
</section>

<section class="panel" id="faq">
  <h2>{u['faq_h']}</h2>
  {faq_items(lang, root, only_top=True)}
  <p class="note"><a href="{root}{PATHS[lang]['faq']}">{u['faq_all']}</a></p>
</section>

<section class="panel" id="warum">
  <p class="big">{t['closing_1']}</p>
  <p>{t['closing_q']}</p>
  <ul class="points">{''.join(f'<li>{x}</li>' for x in t['closing_points'])}</ul>
  <p>{t['closing_2']}</p>
  <div class="vgrid one">{video_tile(last['id'], vt(last), root, t['play'])}</div>
  {cta}
</section>

<section class="panel" id="kontakt">
  <h2>{t['contact_h']}</h2>
  <p class="contact-line">{mail_link()} · <a href="tel:{PHONE}">{PHONE_H}</a></p>
  <p class="note">{u['contact_intro']}</p>
  {contact_form(lang, root)}
</section>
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
  <p><a class="btn ghost" href="{CAL}" target="_blank" rel="noopener">{u['call_btn']}</a></p>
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


# ---------- Leistungsseiten, Fallbeispiele, Ratgeber (pages.py) ----------
AUTHOR = ('<aside class="author"><strong>Über den Autor:</strong> Daniel Mayorov ist Gründer von Mayorov Media in Frankfurt und dreht '
          'Konferenzen, Firmenevents, Imagefilme und TV-Beiträge, unter anderem für den Hessischen Rundfunk (Doku-Reihe „Mittendrin – Flughafen Frankfurt“). '
          'Er ist Dozent für Bewegtbild an der Deutschen Akademie für Change &amp; Kommunikation (DEACK) und arbeitet in Frankfurt mit Partnern wie dem '
          'Businessfotografen Jens Braune zusammen.</aside>')
CTA_TEXT = {
    "event": ("Sie planen eine Konferenz oder ein Firmenevent in Frankfurt oder Rhein-Main?",
              "Wählen Sie Ihr Paket online oder schicken Sie uns Datum und Programm. Pakete ab 890 € (2 Std.) · erster Schnitt in 48 Stunden · Fotos auf Wunsch.",
              "Paket buchen", "@book", "Angebot anfragen"),
    "firma": ("Sie möchten Ihr Unternehmen mit echten Menschen zeigen?",
              "Wir planen den Drehtag mit Ihnen so, dass Ihr Betrieb weiterläuft. Schreiben Sie uns kurz, was Sie vorhaben.",
              "Erstgespräch vereinbaren", "#kontakt", ""),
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


def film_tile(vid, root):
    f = FILME[vid]
    return video_tile(vid, f"{f['title']} ({f['len']})", root, "Video abspielen")


def content_page(p):
    root = "../" * (p["path"].strip("/").count("/") + 1)
    body = re.sub(r"\{\{VID:(\d+)\}\}", lambda m: film_tile(m.group(1), root), p["html"])
    if p["videos"]:
        body = body.replace('<div class="vgrid">', '<p class="note left">Ein Klick auf ein Video lädt es von Vimeo.</p><div class="vgrid">', 1)
    if p["path"] == "/eventfotograf-frankfurt/":
        gal = "".join(f'<figure><img src="{root}assets/img/gallery/{f}" alt="{e(a)}" loading="lazy" width="1200" height="800"></figure>' for f, a, _ in GALLERY)
        body = body.replace("<h2>Was Sie davon haben</h2>", f'<div class="gal">{gal}</div>\n<h2>Was Sie davon haben</h2>', 1)
    if p["kind"] == "leistung" and p["cta"] == "event":
        body = body.replace("<h3>Referenzfilme</h3>", f'<p><a class="btn" href="{root}buchen/">Paket online buchen</a></p>\n<h3>Referenzfilme</h3>', 1)
    sec = SECTION[p["kind"]]
    crumb = f'<p class="crumb"><a href="{root}">Startseite</a>' + (f' › <a href="{root}{sec[0]}">{sec[1]}</a>' if sec else "") + "</p>"
    tags = ""
    if p["path"] in TAGS:
        tags = '<p class="tags">' + " ".join(f'<a href="{root}{h}">#{n}</a>' for n, h in TAGS[p["path"]]) + "</p>"
    more = ""
    if p["links"]:
        more = '<h2>Weiterlesen</h2><ul class="more">' + "".join(f'<li><a href="{root}{h.lstrip("/")}">{e(t)}</a></li>' for h, t in p["links"]) + "</ul>"
    c = CTA_TEXT[p["cta"] or "event"]
    second = f'<a class="btn ghost" href="{root}#kontakt">{c[4]}</a>' if c[4] else ""
    cta_box = (f'<div class="cta-box"><p class="big">{c[0]}</p><p>{c[1]}</p><div class="cta"><a class="btn" href="{link("de", root, c[3])}">{c[2]}</a>{second}'
               f'<a class="btn ghost" href="tel:{PHONE}">{PHONE_H}</a></div><p class="note">{mail_link()} · <a href="{root}faq/">Häufige Fragen</a></p></div>')
    author = AUTHOR if p["kind"] in ("projekt", "ratgeber") else ""
    html_ = f'{crumb}\n<p class="kick">{e(p["kicker"])}</p>\n<h1>{e(p["h1"])}</h1>\n{body}{tags}{more}\n{cta_box}\n{author}'
    url = SITE + p["path"]
    graph, og = [], "/assets/img/share.jpg"
    trail = [("Startseite", "/")] + ([(sec[1], "/" + sec[0])] if sec else []) + [(p["h1"], p["path"])]
    if p["kind"] == "leistung":
        graph.append({"@type": "Service", "name": p["h1"], "description": p["desc"], "url": url, "areaServed": "Frankfurt Rhein-Main", "provider": BIZ})
    else:
        art = {"@type": "Article", "headline": p["h1"], "description": p["desc"], "mainEntityOfPage": url, "datePublished": "2026-12-07", "dateModified": TODAY, "inLanguage": "de",
               "author": {"@type": "Person", "name": "Daniel Mayorov", "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": "Mayorov Media", "url": SITE + "/", "logo": SITE + "/assets/img/logo.png"}}
        if p["image"]:
            og = f"/assets/img/content/{p['image']}"
            art["image"] = SITE + og
        graph.append(art)
    graph.append(crumbs_ld(trail))
    if p["faq"]:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    for vid in p["videos"]:
        f = FILME[vid]
        graph.append({"@type": "VideoObject", "name": f["title"], "description": f"{f['title']} – ein Film von Mayorov Media, Frankfurt.",
                      "thumbnailUrl": f"{SITE}/assets/img/video/{vid}.jpg", "uploadDate": f["date"], "duration": f["dur"],
                      "embedUrl": f"https://player.vimeo.com/video/{vid}"})
    return page("de", p["title"], p["desc"], p["path"], html_, root, extra=ld(*graph), og_image=og, og_type="website" if p["kind"] == "leistung" else "article")


def overview(kind, title, h1, intro, path, extra_cards=""):
    cards = ""
    for p in PAGES:
        if p["kind"] != kind:
            continue
        href = "../" + p["path"].strip("/") + "/"
        img = f'<img src="../assets/img/content/{p["image"]}" alt="" loading="lazy" width="600" height="400">' if p["image"] else '<span class="noimg" aria-hidden="true"></span>'
        cards += f'<a class="post-card" href="{href}">{img}<div><p class="date">{e(p["kicker"])}</p><h2>{e(p["h1"])}</h2><p>{e(p["desc"])}</p></div></a>'
    body = f'<p class="crumb"><a href="../">Startseite</a></p><h1>{h1}</h1><p class="intro">{intro}</p><div class="posts">{cards}{extra_cards}</div>'
    return page("de", title, intro, path, body, "../", extra=ld(crumbs_ld([("Startseite", "/"), (h1, path)])))


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(HERE, "static"), os.path.join(OUT, "assets"))
    urls = []
    for lang in LANGS:
        for kind, fn in (("home", home), ("book", booking), ("faq", faq_page)):
            write(PATHS[lang][kind] + "index.html", fn(lang))
            urls.append("/" + PATHS[lang][kind])
    write("impressum/index.html", page("de", "Impressum | Mayorov Media", "Impressum von Mayorov Media, Frankfurt am Main.", "/impressum/", LEGAL["impressum"], "../"))
    ds = LEGAL["datenschutz"].replace("{{FORMULAR}}", LEGAL["formular_dienst" if W3F_KEY else "formular_mail"])
    write("datenschutz/index.html", page("de", "Datenschutzerklärung | Mayorov Media", "Datenschutzerklärung von Mayorov Media.", "/datenschutz/", ds, "../"))
    blog_cards = ""
    for p in POSTS:
        blog_cards += f"""<a class="post-card" href="HREF{p['slug']}/">
  <img src="../assets/img/gallery/{p['image']}" alt="" loading="lazy" width="1200" height="800">
  <div><p class="date">{p['date_h']}</p><h2>{e(p['title'])}</h2><p>{e(p['teaser'])}</p></div>
</a>"""
        art = {"@type": "BlogPosting", "headline": p["title"], "description": p["teaser"], "datePublished": p["date"], "dateModified": TODAY, "inLanguage": "de",
               "author": {"@type": "Person", "name": "Daniel Mayorov"}, "publisher": {"@type": "Organization", "name": "Mayorov Media", "url": SITE + "/"},
               "image": f"{SITE}/assets/img/gallery/{p['image']}", "mainEntityOfPage": f"{SITE}/blog/{p['slug']}/"}
        body = f"""<p class="crumb"><a href="../../">Startseite</a> › <a href="../">Blog</a></p>
<h1>{e(p['title'])}</h1>
<p class="date">{p['date_h']}</p>
<img class="post-img" src="../../assets/img/gallery/{p['image']}" alt="{e(p['image_alt'])}" width="1200" height="800">
{p['html']}
{AUTHOR}"""
        write(f"blog/{p['slug']}/index.html", page("de", p["title"] + ("" if len(p["title"]) > 45 else " | Mayorov Media"), p["teaser"], f"/blog/{p['slug']}/", body, "../../",
                                                    extra=ld(art, crumbs_ld([("Startseite", "/"), ("Blog", "/blog/"), (p["title"], f"/blog/{p['slug']}/")])),
                                                    og_image=f"/assets/img/gallery/{p['image']}", og_type="article"))
        urls.append(f"/blog/{p['slug']}/")
    blog_intro = "Einblicke in Dreharbeiten, Abläufe und Tipps rund um Eventfilm und Eventfotografie in Frankfurt und Rhein-Main."
    write("blog/index.html", page("de", "Blog: Eventfilm & Eventfotografie in Frankfurt | Mayorov Media", blog_intro, "/blog/",
                                  f'<p class="crumb"><a href="../">Startseite</a></p><h1>Blog</h1><p class="intro">{blog_intro}</p><div class="posts">{blog_cards.replace("HREF", "")}</div>'
                                  '<p class="note left">Mehr zum Lesen: <a href="../ratgeber/">Ratgeber</a> · <a href="../projekte/">Projekte</a> · <a href="../faq/">Häufige Fragen</a></p>', "../"))
    for p in PAGES:
        write(p["path"].strip("/") + "/index.html", content_page(p))
        urls.append(p["path"])
    write("projekte/index.html", overview("projekt", "Projekte: Eventfilm & Imagefilm Frankfurt | Mayorov Media", "Projekte",
                                          "Fallbeispiele aus unserer Arbeit in Frankfurt und Rhein-Main: Konferenzaufzeichnung, Recruitingfilm, Interviewfilm und Eventfilm am selben Tag.", "/projekte/"))
    write("ratgeber/index.html", overview("ratgeber", "Ratgeber Eventfilm: Kosten, Ablauf, Checklisten | Mayorov Media", "Ratgeber",
                                          "Antworten auf die Fragen, die Veranstalter und Unternehmen vor einem Dreh haben: Kosten, Ablauf und Checklisten.", "/ratgeber/",
                                          blog_cards.replace("HREF", "../blog/")))
    urls += ["/projekte/", "/ratgeber/", "/blog/", "/impressum/", "/datenschutz/"]
    nf = page("de", "Seite nicht gefunden | Mayorov Media", "Diese Seite gibt es nicht.", "/404.html",
              '<h1>Seite nicht gefunden</h1><p>Diese Seite gibt es nicht (mehr).</p><p><a class="btn" href="/">Zur Startseite</a></p>', "/")
    write("404.html", nf.replace('content="index, follow', 'content="noindex, follow'))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write(".nojekyll", "")
    if os.environ.get("CUSTOM_DOMAIN"):
        write("CNAME", DOMAIN + "\n")
    print("gebaut:", len(urls), "Seiten | Kontaktadresse:", bool(EMAIL), "| Formular-Dienst:", "Web3Forms" if W3F_KEY else "nein (Mailprogramm)", "| CNAME:", bool(os.environ.get("CUSTOM_DOMAIN")))
    return urls


if __name__ == "__main__":
    main()

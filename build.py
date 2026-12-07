#!/usr/bin/env python3
"""Baut die Website als statische Seiten in den Ordner docs/.

Aufruf:  CONTACT_EMAIL=<Kontaktadresse> python3 build.py
Inhalte: content.py (Startseite DE/EN, Blog, Impressum), pages.py (Leistungsseiten, Fallbeispiele, Ratgeber),
         static/ (Bilder, CSS, JS)
"""
import html, json, os, shutil, datetime
from content import T, VIDEOS, GALLERY, LOGOS, REVIEWS, POSTS, LEGAL
from pages import PAGES, FILME

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "docs")
SITE = "https://mayorovmedia.com"
CAL = "https://calendly.com/eventfilm-frankfurt-team"
PHONE, PHONE_H = "+4917622662285", "+49 176 22662285"
# Kontaktadresse kommt aus der Umgebung (oder aus der Datei contact_email.txt), nicht aus dem Code.
EMAIL = os.environ.get("CONTACT_EMAIL", "").strip()
if not EMAIL and os.path.exists(os.path.join(HERE, "contact_email.txt")):
    EMAIL = open(os.path.join(HERE, "contact_email.txt")).read().strip()
FORM_ENDPOINT = os.environ.get("FORM_ENDPOINT", "").strip()  # z. B. Formspree-Adresse; leer = Mailprogramm
e = html.escape


def mail_link():
    if EMAIL:
        return f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    return '<span class="todo">[E-Mail-Adresse folgt]</span>'


def fill(s, root=""):
    return s.replace("{{MAIL}}", mail_link()).replace("{{PHONE}}", f'<a href="tel:{PHONE}">{PHONE_H}</a>').replace("{{ROOT}}", root).replace("{{CAL}}", CAL)


def head(lang, title, desc, root, path, alt=None, extra=""):
    canon = SITE + path
    alts = ""
    if alt:
        for l, p in alt.items():
            alts += f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">\n'
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alt["de"]}">\n'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="Mayorov Media">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{root}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/source-sans-3-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/css/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">{'Zum Inhalt' if lang == 'de' else 'Skip to content'}</a>
"""


def nav(lang, root, home, other_href):
    t = T[lang]
    blog = "Blog" if lang == "de" else "Blog (DE)"
    other = "EN" if lang == "de" else "DE"
    return f"""<header class="top">
  <div class="top-in">
    <a class="brand" href="{home}" aria-label="Mayorov Media"><img src="{root}assets/img/logo.png" alt="Mayorov Media" width="84" height="53"></a>
    <nav aria-label="{t['nav_label']}">
      <a href="{home}#service">{t['nav_service']}</a>
      <a href="{home}#filme">{t['nav_films']}</a>
      <a href="{home}#preise">{t['nav_prices']}</a>
      <a href="{home}#stimmen">{t['nav_reviews']}</a>
      <a href="{root}projekte/">{'Projekte' if lang == 'de' else 'Projects (DE)'}</a>
      <a href="{root}ratgeber/">{'Ratgeber' if lang == 'de' else 'Guides (DE)'}</a>
      <a href="{root}blog/">{blog}</a>
      <a href="{home}#kontakt">{t['nav_contact']}</a>
    </nav>
    <a class="lang" href="{other_href}" hreflang="{other.lower()}" lang="{other.lower()}">{other}</a>
  </div>
</header>
"""


def footer(lang, root):
    t = T[lang]
    return f"""<footer class="foot">
  <p>© {datetime.date.today().year} Mayorov Media · <a href="{root}impressum/">{t['imprint']}</a> · <a href="{root}datenschutz/">{t['privacy']}</a> · <a href="#" id="open_preferences_center">{t['cookies']}</a></p>
</footer>
<script src="{root}assets/js/site.js" defer></script>
{CONSENT.replace('LANG', lang)}
</body>
</html>
"""


# Cookie-Banner (FreePrivacyPolicy.com) – Google Analytics startet erst nach Einwilligung.
# Kein SEA: Google Ads und Google Tag Manager sind bewusst nicht eingebaut (Daniel, 07.12.2026).
CONSENT = """<script src="https://www.freeprivacypolicy.com/public/cookie-consent/4.2.0/cookie-consent.js" charset="UTF-8"></script>
<script>
document.addEventListener('DOMContentLoaded', function () {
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


def cta(lang):
    t = T[lang]
    return f"""<div class="cta">
  <a class="btn" href="#kontakt">{t['btn_contact']}</a>
  <a class="btn" href="{CAL}" target="_blank" rel="noopener">{t['btn_book']}</a>
</div>"""


def video_tile(v, lang, root):
    title = v["en"] if lang == "en" else v["de"]
    return f"""<button class="vid" type="button" data-vimeo="{v['id']}" data-h="{v.get('h', '')}" aria-label="{e(T[lang]['play'])}: {e(title)}">
  <img src="{root}assets/img/video/{v['id']}.jpg" alt="" loading="lazy" width="960" height="540">
  <span class="play" aria-hidden="true"></span>
  <span class="vt">{e(title)}</span>
</button>"""


def home(lang):
    t = T[lang]
    root = "" if lang == "de" else "../"
    path = "/" if lang == "de" else "/en/"
    ld = {
        "@context": "https://schema.org", "@type": "ProfessionalService", "name": "Mayorov Media",
        "url": SITE + "/", "image": SITE + "/assets/img/share.jpg", "telephone": PHONE, "priceRange": "€€",
        "address": {"@type": "PostalAddress", "streetAddress": "Seehofstr. 35", "postalCode": "60594",
                    "addressLocality": "Frankfurt am Main", "addressCountry": "DE"},
        "areaServed": "Frankfurt Rhein-Main",
        "makesOffer": [{"@type": "Offer", "name": p["name"], "price": p["price_raw"], "priceCurrency": "EUR"} for p in t["packages"]],
    }
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    h = head(lang, t["title"], t["desc"], root, path, {"de": "/", "en": "/en/"}, extra)
    h += nav(lang, root, "./", "en/" if lang == "de" else "../")
    logos = "".join(f'<li><img src="{root}assets/img/logos/{f}" alt="{e(n)}" height="36" loading="lazy"></li>' for n, f in LOGOS)
    service = "".join(f"<li>{x}</li>" for x in t["service_points"])
    value = "".join(f"<li>{x}</li>" for x in t["value_points"])
    vids = "".join(video_tile(v, lang, root) for v in VIDEOS[:6])
    pk = ""
    for p in t["packages"]:
        feats = "".join(f"<li>{e(f)}</li>" for f in p["features"])
        pk += f"""<article class="pkg">
  <h3>{e(p['name'])}</h3>
  <p class="price"><span>€</span>{p['price']}</p>
  <p class="pkg-d">{e(p['desc'])}</p>
  <ul>{feats}</ul>
  <a class="btn" href="{CAL}/{p['cal']}" target="_blank" rel="noopener">{e(p['btn'])}</a>
</article>"""
    gal = "".join(f'<figure><img src="{root}assets/img/gallery/{f}" alt="{e(a_en if lang == "en" else a_de)}" loading="lazy" width="1200" height="800"></figure>' for f, a_de, a_en in GALLERY)
    revs = ""
    for r in REVIEWS:
        revs += f"""<figure class="rev">
  <figcaption><span class="av" style="background:{r['col']}">{e(r['ini'])}</span>{e(r['name'])}</figcaption>
  <div class="stars" aria-label="{t['stars']}">★★★★★</div>
  <blockquote>{e(r['text'])}</blockquote>
</figure>"""
    if FORM_ENDPOINT:
        action = f'action="{FORM_ENDPOINT}" method="post"'
    else:
        action = f'action="mailto:{EMAIL}" method="post" enctype="text/plain" data-mailto="{EMAIL}"'
    leistungen = ""
    if lang == "de":
        cards = "".join(f'<a class="card" href="{p["path"].strip("/")}/"><h3>{e(p["h1"])}</h3><p>{e(p["desc"])}</p></a>' for p in PAGES if p["kind"] == "leistung")
        leistungen = f"""<section class="panel" id="leistungen">
  <h2>Leistungen</h2>
  <div class="cards">{cards}</div>
  <p class="note"><a href="projekte/">Fallbeispiele ansehen</a> · <a href="ratgeber/">Ratgeber lesen</a></p>
</section>
"""
    h += f"""<main id="main">
<section class="hero">
  <video class="hero-bg" autoplay muted loop playsinline poster="{root}assets/img/hero-poster.jpg" aria-hidden="true"><source src="{root}assets/video/bg.mp4" type="video/mp4"></video>
  <div class="hero-in">
    <h1>{t['h1']}</h1>
    <p class="kicker">{t['kicker']}</p>
    <p class="sub">{t['sub']}</p>
    <p class="lead">{t['lead']}</p>
    <p class="lead"><strong>{t['lead2']}</strong></p>
    {cta(lang)}
  </div>
</section>

<section class="panel" id="track">
  <h2>{t['track_h']}</h2>
  <p class="big">{t['track_big']}</p>
  <p>{t['track_p']}</p>
  <ul class="logos" aria-label="{t['logos_label']}">{logos}</ul>
</section>

<section class="panel" id="service">
  <h2>{t['service_h']}</h2>
  <p class="kicker">{t['kicker']}</p>
  <p>{t['service_intro']}</p>
  <ul class="points">{service}</ul>
  {cta(lang)}
</section>

{leistungen}
<section class="panel" id="filme">
  <h2>{t['films_h']}</h2>
  <p class="note">{t['films_note']}</p>
  <div class="vgrid">{vids}</div>
</section>

<section class="panel" id="mehrwert">
  <h2>{t['value_h']}</h2>
  <ul class="points">{value}</ul>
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

<section class="panel" id="warum">
  <p class="big">{t['closing_1']}</p>
  <p>{t['closing_q']}</p>
  <ul class="points">{''.join(f'<li>{x}</li>' for x in t['closing_points'])}</ul>
  <p>{t['closing_2']}</p>
  <div class="vgrid one">{video_tile(VIDEOS[6], lang, root)}</div>
  {cta(lang)}
</section>

<section class="panel" id="kontakt">
  <h2>{t['contact_h']}</h2>
  <p class="contact-line">{mail_link()} · <a href="tel:{PHONE}">{PHONE_H}</a></p>
  <form class="form" {action}>
    <label>{t['f_name']}<input name="name" autocomplete="name" required></label>
    <label>{t['f_email']}<input name="email" type="email" autocomplete="email" required></label>
    <label>{t['f_phone']}<input name="telefon" type="tel" autocomplete="tel"></label>
    <label>{t['f_msg']}<textarea name="nachricht" rows="6" required></textarea></label>
    <input class="hp" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label class="check"><input type="checkbox" required> <span>{t['f_consent'].replace('HREF', root + 'datenschutz/')}</span></label>
    <button class="btn" type="submit">{t['f_send']}</button>
    <p class="form-msg" role="status" hidden>{t['f_done']}</p>
  </form>
</section>
</main>
"""
    h += footer(lang, root)
    return h


def simple_page(lang, title, desc, path, body, root, alt=None, extra=""):
    home_href = root if lang == "de" else root + "en/"
    other = (root + "en/") if lang == "de" else root
    return (head(lang, title, desc, root, path, alt, extra) + nav(lang, root, home_href or "./", other)
            + f'<main id="main"><article class="panel prose">{fill(body, root)}</article></main>\n' + footer(lang, root))


# ---------- Leistungsseiten, Fallbeispiele, Ratgeber (pages.py) ----------
AUTHOR = ('<aside class="author"><strong>Über den Autor:</strong> Daniel Mayorov ist Gründer von Mayorov Media in Frankfurt und dreht '
          'Konferenzen, Firmenevents, Imagefilme und TV-Beiträge, unter anderem für den Hessischen Rundfunk. Er ist Dozent für Bewegtbild '
          'an der Deutschen Akademie für Change &amp; Kommunikation (DEACK) und arbeitet in Frankfurt mit Partnern wie dem '
          'Businessfotografen Jens Braune zusammen.</aside>')
CTA_TEXT = {
    "event": ("Sie planen eine Konferenz oder ein Firmenevent in Frankfurt oder Rhein-Main?",
              "Schicken Sie uns Datum und Programm – Sie erhalten ein Angebot zum Festpreis. Pakete ab 890 € (2 Std.) · erster Schnitt in 48 Stunden · Fotos auf Wunsch.",
              "Angebot anfragen"),
    "firma": ("Sie möchten Ihr Unternehmen mit echten Menschen zeigen?",
              "Wir planen den Drehtag mit Ihnen so, dass Ihr Betrieb weiterläuft.", "Erstgespräch vereinbaren"),
}
SECTION = {"leistung": None, "projekt": ("projekte/", "Projekte"), "ratgeber": ("ratgeber/", "Ratgeber")}


def film_tile(vid, root):
    f = FILME[vid]
    return (f'<button class="vid" type="button" data-vimeo="{vid}" data-h="" aria-label="Video abspielen: {e(f["title"])}">'
            f'<img src="{root}assets/img/video/{vid}.jpg" alt="" loading="lazy" width="960" height="540">'
            f'<span class="play" aria-hidden="true"></span><span class="vt">{e(f["title"])} ({f["len"]})</span></button>')


def content_page(p):
    import re as _re
    depth = p["path"].strip("/").count("/") + 1
    root = "../" * depth
    body = _re.sub(r"\{\{VID:(\d+)\}\}", lambda m: film_tile(m.group(1), root), p["html"])
    if p["videos"]:
        body = body.replace('<div class="vgrid">', '<p class="note left">Ein Klick auf ein Video lädt es von Vimeo.</p><div class="vgrid">', 1)
    if p["kind"] == "leistung" and p["path"] == "/eventfotograf-frankfurt/":
        gal = "".join(f'<figure><img src="{root}assets/img/gallery/{f}" alt="{e(a)}" loading="lazy" width="1200" height="800"></figure>' for f, a, _ in GALLERY)
        body = body.replace("<h2>Was Sie davon haben</h2>", f'<div class="gal">{gal}</div>\n<h2>Was Sie davon haben</h2>', 1)
    sec = SECTION[p["kind"]]
    crumb = f'<p class="crumb"><a href="{root}">Startseite</a>' + (f' › <a href="{root}{sec[0]}">{sec[1]}</a>' if sec else "") + "</p>"
    more = ""
    if p["links"]:
        more = '<h2>Weiterlesen</h2><ul class="more">' + "".join(f'<li><a href="{root}{h.lstrip("/")}">{e(t)}</a></li>' for h, t in p["links"]) + "</ul>"
    c = CTA_TEXT[p["cta"] or "event"]
    cta_box = (f'<div class="cta-box"><p class="big">{c[0]}</p><p>{c[1]}</p><div class="cta"><a class="btn" href="{root}#kontakt">{c[2]}</a>'
               f'<a class="btn ghost" href="tel:{PHONE}">{PHONE_H}</a></div><p class="note">{mail_link()}</p></div>')
    author = AUTHOR if p["kind"] in ("projekt", "ratgeber") else ""
    html_ = f'{crumb}\n<p class="kick">{e(p["kicker"])}</p>\n<h1>{e(p["h1"])}</h1>\n{body}{more}\n{cta_box}\n{author}'
    url = SITE + p["path"]
    biz = {"@type": "ProfessionalService", "name": "Mayorov Media", "url": SITE + "/", "telephone": PHONE,
           "address": {"@type": "PostalAddress", "streetAddress": "Seehofstr. 35", "postalCode": "60594", "addressLocality": "Frankfurt am Main", "addressCountry": "DE"},
           "areaServed": "Frankfurt Rhein-Main"}
    graph = []
    if p["kind"] == "leistung":
        graph.append({"@type": "Service", "name": p["h1"], "description": p["desc"], "url": url, "areaServed": "Frankfurt Rhein-Main", "provider": biz})
    else:
        art = {"@type": "Article", "headline": p["h1"], "description": p["desc"], "mainEntityOfPage": url, "datePublished": "2026-12-07",
               "author": {"@type": "Person", "name": "Daniel Mayorov"}, "publisher": {"@type": "Organization", "name": "Mayorov Media", "url": SITE + "/"}}
        if p["image"]:
            art["image"] = f"{SITE}/assets/img/content/{p['image']}"
        graph.append(art)
    if p["faq"]:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    for vid in p["videos"]:
        f = FILME[vid]
        if f.get("date"):
            graph.append({"@type": "VideoObject", "name": f["title"], "description": f"{f['title']} – ein Film von Mayorov Media, Frankfurt.",
                          "thumbnailUrl": f"{SITE}/assets/img/video/{vid}.jpg", "uploadDate": f["date"], "duration": f["dur"],
                          "embedUrl": f"https://player.vimeo.com/video/{vid}"})
    extra = f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>\n'
    return simple_page("de", p["title"], p["desc"], p["path"], html_, root, extra=extra)


def overview(kind, title, h1, intro, path):
    cards = ""
    for p in PAGES:
        if p["kind"] != kind:
            continue
        href = "../" + p["path"].strip("/") + "/"
        img = f'<img src="../assets/img/content/{p["image"]}" alt="" loading="lazy" width="600" height="400">' if p["image"] else '<span class="noimg" aria-hidden="true"></span>'
        cards += f'<a class="post-card" href="{href}">{img}<div><p class="date">{e(p["kicker"])}</p><h2>{e(p["h1"])}</h2><p>{e(p["desc"])}</p></div></a>'
    body = f'<p class="crumb"><a href="../">Startseite</a></p><h1>{h1}</h1><p>{intro}</p><div class="posts">{cards}</div>'
    return simple_page("de", title, intro, path, body, "../")


def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(HERE, "static"), os.path.join(OUT, "assets"))
    write("index.html", home("de"))
    write("en/index.html", home("en"))
    write("impressum/index.html", simple_page("de", "Impressum | Mayorov Media", "Impressum von Mayorov Media, Frankfurt am Main.", "/impressum/", LEGAL["impressum"], "../"))
    write("datenschutz/index.html", simple_page("de", "Datenschutzerklärung | Mayorov Media", "Datenschutzerklärung von Mayorov Media.", "/datenschutz/", LEGAL["datenschutz"], "../"))
    cards = ""
    for p in POSTS:
        cards += f"""<a class="post-card" href="{p['slug']}/">
  <img src="../assets/img/gallery/{p['image']}" alt="" loading="lazy" width="1200" height="800">
  <div><h2>{e(p['title'])}</h2><p class="date">{p['date_h']}</p><p>{e(p['teaser'])}</p></div>
</a>"""
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "datePublished": p["date"],
              "publisher": {"@type": "Organization", "name": "Mayorov Media"},
              "image": f"{SITE}/assets/img/gallery/{p['image']}", "mainEntityOfPage": f"{SITE}/blog/{p['slug']}/"}
        body = f"""<p class="crumb"><a href="../">← Blog</a></p>
<h1>{e(p['title'])}</h1>
<p class="date">{p['date_h']}</p>
<img class="post-img" src="../../assets/img/gallery/{p['image']}" alt="{e(p['image_alt'])}" width="1200" height="800">
{p['html']}"""
        write(f"blog/{p['slug']}/index.html", simple_page("de", p["title"] + " | Mayorov Media", p["teaser"], f"/blog/{p['slug']}/", body, "../../",
                                                           extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'))
    write("blog/index.html", simple_page("de", "Blog: Eventfilm & Eventfotografie in Frankfurt | Mayorov Media",
                                         "Einblicke in Dreharbeiten, Abläufe und Tipps rund um Eventfilm und Eventfotografie in Frankfurt und Rhein-Main.",
                                         "/blog/", f'<h1>Blog</h1><p>Einblicke in Dreharbeiten, Abläufe und Tipps rund um Eventfilm und Eventfotografie in Frankfurt.</p><div class="posts">{cards}</div>', "../"))
    for p in PAGES:
        write(p["path"].strip("/") + "/index.html", content_page(p))
    write("projekte/index.html", overview("projekt", "Projekte & Fallbeispiele: Eventfilm, Konferenz, Imagefilm | Mayorov Media", "Projekte",
                                          "Fallbeispiele aus unserer Arbeit in Frankfurt und Rhein-Main: Konferenzaufzeichnung, Recruitingfilm, Interviewfilm, Eventfilm am selben Tag.", "/projekte/"))
    write("ratgeber/index.html", overview("ratgeber", "Ratgeber: Eventfilm, Konferenzvideo und Interview-Dreh | Mayorov Media", "Ratgeber",
                                          "Antworten auf die Fragen, die Veranstalter und Unternehmen vor einem Dreh haben: Kosten, Ablauf, Checklisten.", "/ratgeber/"))
    write("404.html", simple_page("de", "Seite nicht gefunden | Mayorov Media", "Diese Seite gibt es nicht.", "/404.html",
                                  '<h1>Seite nicht gefunden</h1><p>Diese Seite gibt es nicht (mehr). <a href="/">Zur Startseite</a></p>', "/"))
    urls = ["/", "/en/", "/projekte/", "/ratgeber/", "/blog/", "/impressum/", "/datenschutz/"] + [p["path"] for p in PAGES] + [f"/blog/{p['slug']}/" for p in POSTS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    write(".nojekyll", "")
    print("gebaut:", len(urls) + 1, "Seiten ->", OUT, "| Kontaktadresse gesetzt:", bool(EMAIL))


if __name__ == "__main__":
    main()

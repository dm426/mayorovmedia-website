# Passive Sicherheitsprüfung – v2

http://127.0.0.1:8102 · 2026-12-20T12:47:31.262Z · Nur passive GETs; keine Angriffe, kein Scannen von Pfaden.

## Befunde

| Schwere | Befund | Detail |
|---|---|---|
| medium | Header fehlt: strict-transport-security | auf 6/6 geprüften Seiten |
| medium | Header fehlt: content-security-policy | auf 6/6 geprüften Seiten (teilweise per <meta> gesetzt) |
| low | Header fehlt: x-frame-options | auf 6/6 geprüften Seiten – Clickjacking-Schutz nur via CSP frame-ancestors möglich (nicht per <meta>); GitHub Pages erlaubt keine eigenen Header |
| low | Header fehlt: referrer-policy | auf 6/6 geprüften Seiten (per <meta name=referrer>: strict-origin-when-cross-origin) |
| low | Header fehlt: permissions-policy | auf 6/6 geprüften Seiten |
| low | Header fehlt: x-content-type-options | auf 6/6 geprüften Seiten |
| info | Header fehlt: cross-origin-opener-policy | auf 6/6 geprüften Seiten |
| info | target=_blank | alle mit rel=noopener oder keine vorhanden |
| info | Mixed Content (http://-Ressourcen) | keine |
| info | Sensible Dateien im veröffentlichten Docroot | keine (/home/user/mayorovmedia-website/v2/dist) |

## Header je Seite

| page | status | strict-transport-security | content-security-policy | x-frame-options | referrer-policy | permissions-policy | x-content-type-options | cross-origin-opener-policy | server | x-powered-by |
|---|---|---|---|---|---|---|---|---|---|---|
| / | 200 | – | – | – | – | – | – | – | SimpleHTTP/0.6 Python/3.13.18 | – |
| /buchen/ | 200 | – | – | – | – | – | – | – | SimpleHTTP/0.6 Python/3.13.18 | – |
| /en/booking/ | 200 | – | – | – | – | – | – | – | SimpleHTTP/0.6 Python/3.13.18 | – |
| /es/reservar/ | 200 | – | – | – | – | – | – | – | SimpleHTTP/0.6 Python/3.13.18 | – |
| /projekte/ | 200 | – | – | – | – | – | – | – | SimpleHTTP/0.6 Python/3.13.18 | – |
| /datenschutz/ | 200 | – | – | – | – | – | – | – | SimpleHTTP/0.6 Python/3.13.18 | – |

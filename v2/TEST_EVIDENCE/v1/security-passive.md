# Passive Sicherheitsprüfung – v1

https://mayorovmedia.com · 2026-12-20T00:38:40.977Z · Nur passive GETs; keine Angriffe, kein Scannen von Pfaden.

## Befunde

| Schwere | Befund | Detail |
|---|---|---|
| medium | Header fehlt: strict-transport-security | auf 6/6 geprüften Seiten |
| medium | Header fehlt: content-security-policy | auf 6/6 geprüften Seiten |
| medium | Öffentlich einsehbarer Formular-Schlüssel im Quelltext | web3forms access key (JSON "key"): 393d…6da9 (auf 6 Seiten) – erlaubt Dritten, Anfragen im Namen der Site an das Postfach zu senden (Spam-Risiko); bei web3forms technisch so vorgesehen, Domain-Beschränkung im web3forms-Konto prüfen. NICHT verwendet. |
| low | Header fehlt: x-frame-options | auf 6/6 geprüften Seiten – Clickjacking-Schutz nur via CSP frame-ancestors möglich (nicht per <meta>); GitHub Pages erlaubt keine eigenen Header |
| low | Header fehlt: referrer-policy | auf 6/6 geprüften Seiten |
| low | Header fehlt: permissions-policy | auf 6/6 geprüften Seiten |
| low | Header fehlt: x-content-type-options | auf 6/6 geprüften Seiten |
| low | Externes Skript ohne SRI | https://www.freeprivacypolicy.com/public/cookie-consent/4.2.0/cookie-consent.js |
| low | Externes Skript ohne SRI | https://www.googletagmanager.com/gtag/js?id=G-H5TB2QVDC5 |
| info | Header fehlt: cross-origin-opener-policy | auf 6/6 geprüften Seiten |
| info | target=_blank | alle mit rel=noopener oder keine vorhanden |
| info | Mixed Content (http://-Ressourcen) | keine |
| info | TLS | NICHT AUSSAGEKRÄFTIG: TLS wird in der Testumgebung von einem Egress-Proxy neu terminiert (Aussteller „CCR agent-proxy interception CA (production) 2026-08“). Zertifikat/Protokoll des Origins extern prüfen (z. B. SSL Labs). |
| info | Messweg | Header über den Egress-Proxy der Testumgebung beobachtet. Ein Entfernen von Headern durch den Proxy ist nicht ausgeschlossen → fehlende Header (insb. HSTS) extern gegenprüfen (z. B. securityheaders.com / curl außerhalb). |
| info | Sensible Dateien im veröffentlichten Docroot | keine (/home/user/mayorovmedia-website/docs) |

## Header je Seite

| page | status | strict-transport-security | content-security-policy | x-frame-options | referrer-policy | permissions-policy | x-content-type-options | cross-origin-opener-policy | server | x-powered-by |
|---|---|---|---|---|---|---|---|---|---|---|
| / | 200 | – | – | – | – | – | – | – | GitHub.com | – |
| /buchen/ | 200 | – | – | – | – | – | – | – | GitHub.com | – |
| /en/booking/ | 200 | – | – | – | – | – | – | – | GitHub.com | – |
| /es/reservar/ | 200 | – | – | – | – | – | – | – | GitHub.com | – |
| /projekte/ | 200 | – | – | – | – | – | – | – | GitHub.com | – |
| /datenschutz/ | 200 | – | – | – | – | – | – | – | GitHub.com | – |

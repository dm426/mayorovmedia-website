# Datenschutz-Beobachtung – v1

https://mayorovmedia.com · 2026-12-20T00:37:46.537Z · Nur lesend. Kein Formularversand. GA-collect-Hits nach „Akzeptieren“ abgebrochen (nicht an Google gesendet).

| Szenario | Drittanbieter-Hosts | Cookies | Storage-Keys |
|---|---|---|---|
| Erstbesuch (keine Interaktion, 5 s + Scroll) | www.freeprivacypolicy.com | cookie_consent_level (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict) | {"local":[],"session":[]} |
| „Ablehnen“ (.cc-nb-reject) + /projekte/ | www.freeprivacypolicy.com | cookie_consent_level (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_consent_token (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_accepted (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict) | {"local":[],"session":[]} |
| Sprachwechsel DE→EN | www.freeprivacypolicy.com | cookie_consent_level (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_consent_token (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_accepted (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict) | {"local":[],"session":[]} |
| Video-Kachel: vor Klick / nach Klick | vor: – · nach: player.vimeo.com, challenges.cloudflare.com, brunhild.challenges.cloudflare.com | __cf_ob (player.vimeo.com, Session, Secure=true, SameSite=None); cookie_consent_level (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_consent_token (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_accepted (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cf_clearance (.vimeo.com, 2027-12-20, Secure=true, SameSite=None); __cf_bm (.vimeo.com, 2026-12-20, Secure=true, SameSite=None) | {"local":[],"session":[]} |
| Buchungsformular ausfüllen (ohne Absenden) | 0 Requests beim Tippen; Formular-API-Versuche: 0 | __cf_ob (player.vimeo.com, Session, Secure=true, SameSite=None); cookie_consent_level (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_consent_token (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_accepted (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cf_clearance (.vimeo.com, 2027-12-20, Secure=true, SameSite=None); __cf_bm (.vimeo.com, 2026-12-20, Secure=true, SameSite=None) | {"local":[],"session":[]} |
| „Alle akzeptieren“ (.cc-nb-okagree) + /projekte/ | www.googletagmanager.com, www.google.com, analytics.google.com, stats.g.doubleclick.net, www.freeprivacypolicy.com (Google-Messhits abgebrochen: 7) | cookie_consent_user_consent_token (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_user_accepted (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); cookie_consent_level (mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Strict); _gcl_au (.mayorovmedia.com, 2027-03-20, Secure=false, SameSite=Lax); _ga (.mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Lax); _ga_H5TB2QVDC5 (.mayorovmedia.com, 2028-01-24, Secure=false, SameSite=Lax) · Tracking-Cookies: _gcl_au, _ga, _ga_H5TB2QVDC5 | {"local":["_gcl_ls"],"session":[]} |

## Befunde

- Vor jeder Einwilligung kontaktierte Drittanbieter: www.freeprivacypolicy.com

## Requests an Dritte beim Erstbesuch

- GET https://www.freeprivacypolicy.com/public/cookie-consent/4.2.0/cookie-consent.js

## Requests an Dritte nach „Alle akzeptieren“

- GET https://www.googletagmanager.com/gtag/js?id=G-H5TB2QVDC5
- [ABGEBROCHEN] POST https://www.google.com/measurement/conversion?random=1797727059377&cv=11&tid=G-H5TB2QVDC5&fst=1797727059377&fmt=8&en=first_visit&gtm=45je6cg
- [ABGEBROCHEN] POST https://analytics.google.com/g/collect?v=2&tid=G-H5TB2QVDC5&gtm=45je6cg1v9204752647za208zd9204752647xf1&_p=1797727059184&_gaz=1&gcs=G1--&gcd
- [ABGEBROCHEN] POST https://stats.g.doubleclick.net/g/collect?v=2&tid=G-H5TB2QVDC5&cid=237429206.1797727059&gtm=45je6cg1v9204752647za208zd9204752647xf1&rcb=7&ai
- [ABGEBROCHEN] GET https://www.google.com/measurement/conversion?random=1797727059377&cv=11&tid=G-H5TB2QVDC5&fst=1797727059377&fmt=3&en=first_visit&gtm=45je6cg
- [ABGEBROCHEN] POST https://www.google.com/g/collect?v=2&tid=G-H5TB2QVDC5&gtm=45je6cg1v9204752647za208zd9204752647xf1&_p=1797727059184&_gaz=1&gcs=G1--&gcd=13l3l
- GET https://www.freeprivacypolicy.com/public/cookie-consent/4.2.0/cookie-consent.js
- GET https://www.googletagmanager.com/gtag/js?id=G-H5TB2QVDC5
- [ABGEBROCHEN] POST https://analytics.google.com/g/collect?v=2&tid=G-H5TB2QVDC5&gtm=45je6cg1h1v9204752647za208zd9204752647xf1&_p=1797727063492&gcs=G1--&gcd=13l3
- [ABGEBROCHEN] POST https://www.google.com/g/collect?v=2&tid=G-H5TB2QVDC5&gtm=45je6cg1h1v9204752647za208zd9204752647xf1&_p=1797727063492&gcs=G1--&gcd=13l3l3R3l5

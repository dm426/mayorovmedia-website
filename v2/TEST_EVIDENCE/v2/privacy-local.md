# Datenschutz-Beobachtung – v2

http://127.0.0.1:8102 · 2026-12-20T12:47:31.035Z · Nur lesend. Kein Formularversand. GA-collect-Hits nach „Akzeptieren“ abgebrochen (nicht an Google gesendet).

| Szenario | Drittanbieter-Hosts | Cookies | Storage-Keys |
|---|---|---|---|
| Erstbesuch (keine Interaktion, 5 s + Scroll) |  | – | {"local":[],"session":[]} |
| „Ablehnen“ ([data-consent="reject"]) + /projekte/ |  | – | {"local":["mm_consent"],"session":[]} |
| Sprachwechsel DE→EN |  | – | {"local":["mm_consent"],"session":[]} |
| Video-Kachel: vor Klick / nach Klick | vor: – · nach: player.vimeo.com, challenges.cloudflare.com, brunhild.challenges.cloudflare.com | __cf_ob (player.vimeo.com, Session, Secure=true, SameSite=None); cf_clearance (.vimeo.com, 2027-12-20, Secure=true, SameSite=None); __cf_bm (.vimeo.com, 2026-12-20, Secure=true, SameSite=None) | {"local":["mm_consent"],"session":[]} |
| Buchungsformular ausfüllen (ohne Absenden) | 0 Requests beim Tippen; Formular-API-Versuche: 0 | __cf_ob (player.vimeo.com, Session, Secure=true, SameSite=None); cf_clearance (.vimeo.com, 2027-12-20, Secure=true, SameSite=None); __cf_bm (.vimeo.com, 2026-12-20, Secure=true, SameSite=None) | {"local":["mm_consent"],"session":["mm_rq"]} |
| „Alle akzeptieren“ ([data-consent="accept"]) + /projekte/ |  (Google-Messhits abgebrochen: 0) | – · Tracking-Cookies: – | {"local":["mm_consent"],"session":[]} |

## Befunde

- keine

## Requests an Dritte beim Erstbesuch



## Requests an Dritte nach „Alle akzeptieren“



# PERFORMANCE_COMPARISON.md – Ladezeit V1 ↔ V2

Stand: 20.12.2026. Werkzeug: Lighthouse 12.8.2 in Chromium (headless). Jeder Wert ist der Median aus 2 Läufen.
Rohdaten:
- `TEST_EVIDENCE/v1/perf-local.*`
- `TEST_EVIDENCE/v1/perf-live.*`
- `TEST_EVIDENCE/v2/perf-local.*`
- Lighthouse-Berichte in den Ordnern `lighthouse-*`

## Wichtige Einschränkungen
- **Labordaten, keine Felddaten.**
  - INP ist eine Feldmetrik und im Labor nicht messbar. Als Ersatz dient TBT (Total Blocking Time).
  - Echte INP- und CrUX-Werte gibt es erst nach dem Livegang (PageSpeed Insights / Search Console).
- **Der faire Vergleich ist „V1 lokal ↔ V2 lokal“.** Beide liefen auf demselben einfachen Python-Testserver: ohne Komprimierung und ohne Cache-Header, mit simuliertem mobilem Netz.
  - Die Live-Werte von V1 (GitHub Pages, mit gzip) sind etwas besser als die lokalen Werte.
  - V2 ist nicht live und lässt sich daher nicht so messen.
- Die SEO-Punktzahl von V2 (69) ist absichtlich niedrig: Die Testversion ist auf **noindex** gesetzt. Im Live-Build entfällt das.

## Mobil (Moto-G-Profil, gedrosselt) – LCP und Performance-Punkte

| Seite | V1 lokal Perf / LCP | **V2 lokal Perf / LCP** | V1 live Perf / LCP | Veränderung LCP (lokal) |
|---|---|---|---|---|
| / | 91 / 3455 ms | **91 / 3379 ms** | 98 / 2337 ms | −2 % |
| /buchen/ | 99 / 2179 ms | **96 / 2703 ms** | 97,5 / 2548 ms | +24 % (schlechter) |
| /eventfilm-frankfurt/ | 82 / 4954 ms | **94 / 3077 ms** | 87 / 4103 ms | −38 % |
| /eventfotograf-frankfurt/ | 83 / 4765 ms | **92 / 3378 ms** | 98 / 2333 ms | −29 % |
| /konferenz-video-frankfurt/ | 88 / 3905 ms | **94 / 3080 ms** | 97 / 2553 ms | −21 % |
| /projekte/ | 76,5 / 7242 ms | **93 / 3228 ms** | 87 / 4047 ms | −55 % |
| /en/ | 90,5 / 3528 ms | **92,5 / 3268 ms** | 98 / 2326 ms | −7 % |
| /es/ | 90 / 3528 ms | **92 / 3303 ms** | 98,5 / 2316 ms | −6 % |

CLS ist bei V2 auf allen Seiten ≤ 0,002. TBT liegt bei V2 mobil zwischen 1 und 35 ms (V1: 0–90 ms).

## Desktop
Bei V2 erreichen die 8 Seiten 99,5–100 Punkte, mit LCP 585–784 ms.
Bei V1 lokal sind es 97–100 Punkte, mit LCP 463–1305 ms.

## Bewertung gegen die Zielwerte des Briefings

| Ziel | V2 (Labor, lokal) | Status |
|---|---|---|
| Performance ≥ 90 mobil | 91–96 auf allen 8 Seiten | **erreicht** (Labor) |
| CLS ≤ 0,1 | 0,000–0,002 | **erreicht** |
| INP ≤ 200 ms | nicht messbar. Ersatzwert TBT ≤ 35 ms | Prüfung nach Livegang |
| LCP ≤ 2,5 s mobil | 2,7–3,4 s lokal **ohne Komprimierung** | **verifikation ausstehend**: Der Testserver komprimiert nicht. Bei V1 ist live ~1 s schneller als lokal. Für V2 ist deshalb live ≈ 2,3–2,5 s zu erwarten. Messung nach Livegang nötig. |

## Was V2 an der Ladezeit geändert hat
1. **Responsive WebP-Bilder.** Für große Fotos werden beim Bauen automatisch Varianten in 640, 1024 und 1600 px erzeugt. Der Browser lädt nur die passende Größe.
   - Wirkung: Die Seiten /projekte/ und /eventfilm-frankfurt/ sind mobil 38–55 % schneller (V1-013 behoben).
2. Kein externes Cookie-Skript (freeprivacypolicy.com) mehr. Das Banner ist eigener Code: kein Drittanbieter-Request und kein Render-Blocker von außen.
3. Feste Bildgrößen für alle Bilder, deshalb CLS nahe 0.

## Bekannte Rückschritte / offene Punkte
- **/buchen/ mobil ist etwas langsamer** (LCP 2,7 s statt 2,2 s lokal).
  - Grund: Der neue 7-Schritt-Assistent bringt mehr JavaScript und CSS mit. `site.js` hat 42 KB statt 14 KB, CSS 83 KB statt 74 KB (unkomprimiert).
  - Möglicher Schritt vor dem Livegang: CSS und JS beim Bauen verkleinern (Minify). Lighthouse meldet `unminified-css`/`unminified-javascript`. Auf der Live-Domain mit gzip ist der Unterschied kleiner.
- Die Cache-Dauer bestimmt GitHub Pages (`max-age=600`). Sie ist im Projekt nicht änderbar.

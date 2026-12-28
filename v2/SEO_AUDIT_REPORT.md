# SEO_AUDIT_REPORT.md – Technische SEO-Prüfung V1 ↔ V2

Stand: 20.12.2026.

**Werkzeug:** eigener Crawler `qa/crawl.js` (folgt allen internen Links und der Sitemap) sowie Lighthouse-SEO.

**Rohdaten**
- `TEST_EVIDENCE/v1/seo-crawl*.{md,json}`: V1 lokal und live (Status-Crawl)
- `TEST_EVIDENCE/v2/seo-crawl.{md,json}`: V2 lokal

## Überblick

| Kennzahl | V1 | V2 (Testversion) |
|---|---|---|
| Gecrawlte URLs | 78 (Sitemap 67) | 105 (Sitemap 79) |
| HTTP-Status | alle 200 | alle 200 |
| Defekte interne Links / Anker | 0 | 0 |
| Fehlende `alt`-Texte | 0 | 0 |
| hreflang DE/EN/ES gegenseitig | ok | ok (auch für neue Seiten) |
| Canonical | ok | ok. Parameter-URLs `?leistung=…&paket=…` zeigen auf die Seite ohne Parameter |
| JSON-LD gültig | ok | ok |
| Doppelte Titles/Descriptions | 0 | 0 |
| noindex | nur Datenschutz/Impressum | **alle Seiten (absichtlich: Testversion)** |

## Neue indexierbare Seiten in V2
Diese Seiten gibt es jeweils in DE, EN und ES:
- /leistungen/
- /preise/
- /ueber-uns/
- /kontakt/

Sie stehen in der Sitemap von V2. Alle URLs aus V1 bleiben erhalten, dadurch gehen keine Rankings durch Umzüge verloren.

## Befunde V2

| Schwere | Befund | Anzahl | Bewertung / Maßnahme | Status |
|---|---|---|---|---|
| (erwartet) | Sitemap-URL mit noindex | 79 | Gewollt in der Testversion (Briefing: „noindex, nicht allein robots.txt“). Der Live-Build (`MM_ENV=production`) setzt `index, follow` | Not applicable (Testmodus) |
| low | Meta-Description > 160 Zeichen | 16 | Google kürzt das Snippet. Betroffen sind vor allem neue Seiten und EN/ES-Leistungsseiten (z. B. /es/video-de-conferencias-frankfurt/ 205 Zeichen). Vor dem Livegang kürzen | Deferred (P3, Textrunde) |
| low | Title > 60 Zeichen | 9 | z. B. /leistungen/ 76 Zeichen, Blog-Artikel 81 Zeichen. V1 hatte hier 0. Ursache sind die neuen, ausführlicheren Titel. Vor dem Livegang kürzen | Deferred (P3, Textrunde) |
| low | Description < 70 Zeichen | 2 | /datenschutz/, /impressum/ (wie in V1, beide ohnehin noindex) | Not applicable |
| info | Meta-Refresh statt 301 | 2 | /imprint/, /blog-1/ (wie V1; GitHub Pages kann keine 301) | Deferred (Hosting) |

## Lighthouse-SEO
- V1 live: 100.
- V2 lokal: 69. Die Ursache ist **ausschließlich** das Audit `is-crawlable`, also noindex in der Testversion.
- Alle anderen SEO-Audits bestehen in V2.

## Vor dem Livegang (siehe `LAUNCH_CHECKLIST.md` §5)
1. Live-Build prüfen:
   - robots-Meta `index, follow`
   - `robots.txt` ohne `Disallow: /`
   - Sitemap mit allen 79 URLs
2. Die 25 zu langen Titles/Descriptions kürzen. Das ist eine Textarbeit; die Inhalte bitte freigeben.
3. Nach dem Livegang: Sitemap in der Search Console einreichen, Abdeckung und Rankings der bisherigen Seiten 4 Wochen beobachten.

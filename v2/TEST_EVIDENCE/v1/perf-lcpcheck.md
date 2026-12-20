# Performance (LABOR) – v1

https://mayorovmedia.com · 2026-12-20T00:44:10.220Z · Lighthouse 12.8.2 · Labordaten, keine Felddaten. INP nicht messbar (Feldmetrik) → TBT als Labor-Proxy. Netzwerkpfad über Egress-Proxy der Testumgebung: TTFB/LCP gegenüber echten Nutzern tendenziell erhöht. Median aus 1 Läufen.

| Seite | Profil | Perf | LCP ms | CLS | TBT ms | FCP ms | TTFB ms | KB | Req | A11y | BP | SEO | Läufe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| /eventfilm-frankfurt/ | mobile | 89 | 3795 | 0.000 | 20 | 930 | 18 | 848 | 10 | 100 | 100 | 100 | 1 |
| /projekte/ | mobile | 84 | 4605 | 0.003 | 0 | 1080 | 14 | 1664 | 15 | 100 | 100 | 100 | 1 |

## Audits < 0,9 (Vereinigung über Läufe)

- /eventfilm-frankfurt/ mobile: largest-contentful-paint, interactive, largest-contentful-paint-element, uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, forced-reflow-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /projekte/ mobile: largest-contentful-paint, interactive, largest-contentful-paint-element, uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, lcp-discovery-insight, network-dependency-tree-insight, render-blocking-insight

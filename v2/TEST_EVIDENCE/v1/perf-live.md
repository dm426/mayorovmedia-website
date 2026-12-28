# Performance (LABOR) – v1

https://mayorovmedia.com · 2026-12-20T00:42:52.612Z · Lighthouse 12.8.2 · Labordaten, keine Felddaten. INP nicht messbar (Feldmetrik) → TBT als Labor-Proxy. Netzwerkpfad über Egress-Proxy der Testumgebung: TTFB/LCP gegenüber echten Nutzern tendenziell erhöht. Median aus 2 Läufen.

| Seite | Profil | Perf | LCP ms | CLS | TBT ms | FCP ms | TTFB ms | KB | Req | A11y | BP | SEO | Läufe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| / | mobile | 98 | 2337 | 0.000 | 36 | 903 | 17 | 869 | 29 | 97 | 100 | 100 | 2 |
| / | desktop | 99 | 931 | 0.000 | 0 | 337 | 20 | 1037 | 29 | 97 | 100 | 100 | 2 |
| /buchen/ | mobile | 97.5 | 2548 | 0.000 | 18 | 1066 | 33 | 240 | 10 | 97 | 100 | 100 | 2 |
| /buchen/ | desktop | 100 | 482 | 0.000 | 0 | 282 | 18 | 240 | 10 | 97 | 100 | 100 | 2 |
| /eventfilm-frankfurt/ | mobile | 87 | 4103 | 0.002 | 5 | 918 | 31 | 848 | 10 | 100 | 100 | 100 | 2 |
| /eventfilm-frankfurt/ | desktop | 99 | 929 | 0.000 | 0 | 279 | 30 | 848 | 10 | 100 | 100 | 100 | 2 |
| /eventfotograf-frankfurt/ | mobile | 98 | 2333 | 0.000 | 5 | 994 | 42 | 1682 | 20 | 100 | 100 | 100 | 2 |
| /eventfotograf-frankfurt/ | desktop | 100 | 588 | 0.000 | 0 | 294 | 21 | 1682 | 20 | 100 | 100 | 100 | 2 |
| /konferenz-video-frankfurt/ | mobile | 97 | 2553 | 0.003 | 0 | 1110 | 24 | 614 | 13 | 100 | 100 | 100 | 2 |
| /konferenz-video-frankfurt/ | desktop | 100 | 543 | 0.000 | 0 | 313 | 17 | 614 | 13 | 100 | 100 | 100 | 2 |
| /projekte/ | mobile | 87 | 4047 | 0.000 | 2 | 1065 | 18 | 1664 | 15 | 100 | 100 | 100 | 2 |
| /projekte/ | desktop | 100 | 794 | 0.000 | 0 | 324 | 17 | 1664 | 15 | 100 | 100 | 100 | 2 |
| /en/ | mobile | 98 | 2326 | 0.000 | 30 | 934 | 17 | 868 | 29 | 97 | 100 | 100 | 2 |
| /en/ | desktop | 100 | 735 | 0.000 | 0 | 270 | 15 | 1036 | 29 | 97 | 100 | 100 | 2 |
| /es/ | mobile | 98.5 | 2316 | 0.002 | 44 | 930 | 28 | 868 | 29 | 97 | 100 | 100 | 2 |
| /es/ | desktop | 99.5 | 743 | 0.000 | 0 | 268 | 20 | 1036 | 29 | 97 | 100 | 100 | 2 |

## Audits < 0,9 (Vereinigung über Läufe)

- / mobile: mainthread-work-breakdown, unsized-images, color-contrast, uses-long-cache-ttl, offscreen-images, render-blocking-resources, modern-image-formats, uses-responsive-images, cache-insight, forced-reflow-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- / desktop: unsized-images, color-contrast, uses-long-cache-ttl, render-blocking-resources, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /buchen/ mobile: max-potential-fid, color-contrast, uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight, largest-contentful-paint, largest-contentful-paint-element, forced-reflow-insight
- /buchen/ desktop: color-contrast, uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /eventfilm-frankfurt/ mobile: largest-contentful-paint, interactive, largest-contentful-paint-element, uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, forced-reflow-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /eventfilm-frankfurt/ desktop: uses-long-cache-ttl, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, forced-reflow-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /eventfotograf-frankfurt/ mobile: uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /eventfotograf-frankfurt/ desktop: uses-long-cache-ttl, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, forced-reflow-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /konferenz-video-frankfurt/ mobile: largest-contentful-paint, largest-contentful-paint-element, uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /konferenz-video-frankfurt/ desktop: uses-long-cache-ttl, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight, forced-reflow-insight
- /projekte/ mobile: largest-contentful-paint, interactive, largest-contentful-paint-element, uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, lcp-discovery-insight, network-dependency-tree-insight, render-blocking-insight
- /projekte/ desktop: uses-long-cache-ttl, render-blocking-resources, unused-css-rules, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, lcp-discovery-insight, network-dependency-tree-insight, render-blocking-insight
- /en/ mobile: unsized-images, color-contrast, uses-long-cache-ttl, offscreen-images, render-blocking-resources, modern-image-formats, uses-responsive-images, cache-insight, forced-reflow-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /en/ desktop: unsized-images, color-contrast, uses-long-cache-ttl, modern-image-formats, uses-responsive-images, cache-insight, forced-reflow-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight
- /es/ mobile: max-potential-fid, unsized-images, color-contrast, uses-long-cache-ttl, render-blocking-resources, modern-image-formats, uses-responsive-images, cache-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight, offscreen-images, forced-reflow-insight
- /es/ desktop: unsized-images, color-contrast, uses-long-cache-ttl, modern-image-formats, uses-responsive-images, cache-insight, forced-reflow-insight, image-delivery-insight, network-dependency-tree-insight, render-blocking-insight

# Barrierefreiheit – v2

http://127.0.0.1:8102 · 2026-12-20T12:38:24.948Z · axe-core 4.14.1 (wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa) · Chromium

Automatisierte Prüfung deckt nur einen Teil der WCAG ab; kein Screenreader-Test.

## axe-Verstöße (nach Regel)

keine

## Skriptprüfungen

| Prüfung | status | Detail |
|---|---|---|
| Tab-Reihenfolge erreicht alle Formularfelder und Absenden | Pass | 6 Formular-Stopps: radio:service → Weiter |
| Tab-Reihenfolge folgt visueller Reihenfolge (Heuristik) | Info | Rücksprünge (>400px nach oben) bei: radio:service, radio:service – bei zweispaltigem Layout (Zusammenfassung rechts, sticky) erwartbar; manuell bewerten |
| Sichtbarer Fokus bei allen per Tab erreichten Elementen | Pass | 116 Fokus-Stopps geprüft (outline/box-shadow) |
| lang-Attribut gesetzt | Pass | html lang="de" |
| Erster Tab-Stopp (Erstbesuch mit Cookie-Banner) | Info | „Zum Inhalt“  |
| Skip-Link vorhanden, sichtbar bei Fokus und funktionsfähig | Pass | „Zum Inhalt“ → #main; sichtbar=true; nächster Tab landet im Ziel=true |
| prefers-reduced-motion: keine Hintergrund-/Vorschauvideos, keine Endlos-Animationen, keine Scroll-Einblendungen | Pass | laufende Videos: 0 (1 video-Elemente), Endlos-Animationen: keine, .rv-Einblendungen: 0, scroll-behavior=auto |
| 200 % Zoom (640 CSS-px): kein horizontales Scrollen | Pass | 14 Seiten ohne Overflow |

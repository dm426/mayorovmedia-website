# ACCESSIBILITY_REPORT.md – Barrierefreiheit V2 (Ziel: WCAG 2.2 AA)

Stand: 20.12.2026.

**Werkzeuge**
- axe-core 4.14.1, Regelsätze wcag2a/aa, wcag21a/aa, wcag22aa
- eigene Playwright-Skriptprüfungen
- Lighthouse-A11y
- Journeys J-14 (nur Tastatur) und J-15 (Screenreader-Struktur)

**Rohdaten**
- `TEST_EVIDENCE/v2/a11y-results.*`
- `TEST_EVIDENCE/v2/journeys/J-14*`, `J-15*`
- `TEST_EVIDENCE/v2/journeys/J-15-aria-snapshot.yml`

> **Grenze:** Automatische Prüfungen finden erfahrungsgemäß nur einen Teil der WCAG-Probleme. Folgendes **wurde nicht durchgeführt** (nicht verfügbar in der Testumgebung):
> - Test mit einem echten Screenreader (NVDA, JAWS, VoiceOver, TalkBack)
> - manuelle Prüfung durch Menschen mit Behinderung
>
> Beides steht in `LAUNCH_CHECKLIST.md`.

## Ergebnis V1 ↔ V2

| Prüfung | V1 | V2 |
|---|---|---|
| axe-Verstöße (14 Seiten + 3 Zustände) | 1 Regel: color-contrast, 19 Knoten auf 9 Seiten/Zuständen | **0** |
| Lighthouse-A11y (8 Seiten) | 97–100 | **100** auf allen 8 Seiten |
| Tab erreicht alle Formularfelder + Absenden | Pass | Pass (je Schritt) |
| Sichtbarer Fokus | Pass | Pass (116 Fokus-Stopps) |
| Skip-Link „Zum Inhalt“ | Pass | Pass |
| `lang`-Attribut | Pass | Pass (de/en/es) |
| prefers-reduced-motion | Pass | Pass. Zusätzlich gibt es in V2 keinen Seitenübergang mehr. |
| 200 % Zoom ohne horizontales Scrollen | Pass | Pass (14 Seiten) |
| Touch-Ziele ≥ 24 px (WCAG 2.5.8) | 0 Verstöße | 0 Verstöße (121 Prüfungen 320–2560 px) |
| Nur Tastatur: komplette Anfrage | Pass | **J-14 Pass** (89 Tastendrücke, Anfrage bestätigt) |

## Was V2 für Barrierefreiheit geändert hat
1. **Kontrast:** Der Zusatz „(optional)“ hat jetzt etwa 7:1 statt 3,29:1 (V1-012).
2. **Fehlermeldungen im Formular:**
   - Jedes fehlerhafte Feld bekommt `aria-invalid="true"`, einen sichtbaren Rahmen und einen Fehlertext, der per `aria-describedby` verknüpft ist.
   - Oberhalb des Schritts steht eine Fehlerzusammenfassung mit Links zu den Feldern. Sie erhält den Fokus.
   - Die Fehlertexte sind in der Seitensprache und nicht in der Browsersprache.
3. **Assistent mit 7 Schritten:**
   - Nach „Weiter“ springt der Fokus auf die Überschrift des neuen Schritts.
   - Die Fortschrittsanzeige markiert den aktuellen Schritt mit `aria-current="step"`.
   - Auswahlgruppen haben `fieldset`/`legend`.
   - In J-15 waren alle Bedienelemente benannt.
4. **Projektfilter auf /projekte/:**
   - Die Knöpfe zeigen den Zustand mit `aria-pressed`.
   - Die Trefferzahl wird über `aria-live="polite"` angesagt.
   - Mindesthöhe 44 px.
5. **Eigenes Cookie-Banner:**
   - Nicht modal, also keine Fokusfalle.
   - Am unteren Rand. Auf dem Handy verdeckt es nicht mehr 62 % des Bildschirms (V1-022).
   - Die Knöpfe sind gleichwertig gestaltet.
6. **Video-Fenster:** Beim Öffnen liegt der Fokus auf „Schließen“, damit Esc funktioniert (V1-019). Nach dem Schließen springt der Fokus zurück zur Videokachel.

## Hinweise zur manuellen Bewertung
- **Tab-Reihenfolge Buchungsseite (Info):** Der Seitenkasten mit der Zusammenfassung steht rechts. Beim Tabben springt der Fokus nach dem Formular optisch nach oben. Bei einem zweispaltigen Layout ist das üblich und kein Verstoß. Trotzdem sollte es bei einem Test mit Screenreader beurteilt werden.
- **„Incomplete“-Meldungen von axe:** Bei Text über Fotos/Videos (Startseite) kann axe den Kontrast nicht automatisch bestimmen. Dort sorgen dunkle Verläufe für den Kontrast. Visuell geprüft auf den Screenshots in `TEST_EVIDENCE/v2/responsive/`, ohne Messung.
- **J-15 Screenreader** ist nur **strukturell** geprüft (ARIA-Baum, Fokus, Namen), nicht mit einem echten Screenreader. Status: *Partial*.

## Status
- WCAG 2.2 AA, automatisch prüfbarer Teil: **erfüllt** (0 Verstöße).
- WCAG 2.2 AA vollständig: **Implemented, verification pending.** Es fehlen der Screenreader-Test und eine manuelle Expertenprüfung.

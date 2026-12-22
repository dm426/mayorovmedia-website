# Website V2 – Anleitung

V2 ist die neue Version der Website von Mayorov Media. Sie ist eine **Testversion** und **nicht live**.
Die echte Website (V1) liegt unverändert im Ordner `docs/` und wird weiterhin von dort veröffentlicht.


## Test-URL (privat)

Die komplette Testversion ist als **private Vorschau** abgelegt:
https://claude.ai/artifact/7SDaA43Ux2FjQptA5yx7AB

- Nur für den Inhaber sichtbar (nicht öffentlich, nicht indexierbar, zusätzlich `noindex` und gelber Testbalken).
- Formulare laufen im Testmodus: Es wird nichts versendet.
- Vimeo-Videos spielen in dieser Vorschau nicht ab (fremder Videodienst, in der Vorschau gesperrt). Die eigenen Vorschauclips laufen.
- Alternativ lokal: `cd v2/dist && python3 -m http.server 8102`, dann http://127.0.0.1:8102 öffnen.

## Was liegt wo?

| Ordner/Datei | Inhalt |
|---|---|
| `v2/src/offer.py` | **Die einzige Stelle für Preise und Pakete.** Pakete, Fotos, Leistungen, Zusatzleistungen, MwSt.-Satz. Alle Seiten holen die Preise von hier. |
| `v2/src/pages_v2.py` | Navigation, Startseiten-Text, neue Seiten (Leistungen, Preise, Über uns, Kontakt) in DE/EN/ES |
| `v2/src/booking_i18n.py` | Alle Texte der Anfrage-Strecke `/buchen/` in DE/EN/ES |
| `v2/src/content.py`, `i18n.py`, `pages*.py`, `faq.py` | Texte der übrigen Seiten (aus V1 übernommen und korrigiert) |
| `v2/src/build.py` | Baut aus allem die fertige Website nach `v2/dist/` |
| `v2/static/` | CSS, JavaScript und Test-Antwort (überschreibt die V1-Dateien aus `static/`) |
| `v2/qa/` | Automatische Tests (Playwright, axe, Lighthouse) |
| `v2/TEST_EVIDENCE/` | Messergebnisse, Screenshots, Logs |
| `v2/*.md` | Berichte, offene Entscheidungen, Launch-Checkliste |

## Website bauen

```bash
cd v2/src
python3 build.py              # Testversion (Standard)
```

Die Testversion:
- hat auf jeder Seite einen gelben Hinweis „Testversion“,
- trägt `noindex, nofollow` auf jeder Seite und hat eine sperrende `robots.txt`,
- hat keine `CNAME`-Datei, kann also nicht versehentlich unter mayorovmedia.com erscheinen,
- **versendet keine Formulare**: Anfragen landen nur im Browser (`window.__mmLastSubmission`, `localStorage mm_test_submissions`),
- lädt kein Google Analytics.

Für den späteren Livegang: `MM_ENV=production python3 build.py`. Das darf erst nach der `LAUNCH_CHECKLIST.md` passieren.

## Feste Regeln (aus dem Briefing und den Korrekturen des Inhabers)

1. **Preise nur in `offer.py` ändern.** In Texten stehen Platzhalter wie `{{PRICE:4h}}` oder `{{GROSS:2h+p}}`. Der Build bricht ab, wenn ein Platzhalter übrig bleibt.
2. **Preisprüfung:** Jeder Build prüft alle sichtbaren €-Beträge gegen die erlaubten Werte aus `offer.py`. Bei einem unbekannten Betrag erscheint „Preisprüfung: FEHLER“ (Details in `TEST_EVIDENCE/v2/price_audit.txt`).
3. **Preise immer mit „netto“ / „zzgl. MwSt.“** und, wo sinnvoll, mit Bruttobetrag (19 %).
4. **„Erster Videoschnitt innerhalb von 48 Stunden“**, nie „fertiger Film in 48 Stunden“.
5. **Nichts erfinden:** keine neuen Preise, Rabatte, Adressen, Teamgrößen, Bewertungen, Fristen oder Rechte. Offene Punkte gehören in `BUSINESS_DECISIONS.md`.
6. **Kein „Beliebtestes Paket“** ohne Beleg.
7. **Rechtstexte (Impressum, Datenschutz) und Adressen** werden nicht ohne den Inhaber geändert.
8. V1 (`docs/`, `build.py`, `static/` im Hauptordner) wird von V2 **nicht** verändert.

## Tests ausführen

```bash
cd v2/dist && python3 -m http.server 8102 &        # Testversion lokal starten
cd v2/qa && npm install                             # einmalig
./run-all.sh http://localhost:8102 v2               # alle Tests
```

Die Ergebnisse stehen danach in `v2/TEST_EVIDENCE/v2/`.
Tests dürfen **nie** gegen die echte Website Formulare absenden und **nie** `api.web3forms.com` aufrufen.

## Ablauf bei Änderungen

1. Text oder Preis in der passenden Datei ändern.
2. `python3 build.py`, und prüfen, dass „Preisprüfung: OK“ erscheint.
3. Tests laufen lassen (`run-all.sh`).
4. Änderung in `CHANGELOG_V2.md` eintragen.
5. Committen und pushen (Branch `claude/…`, Draft-PR). **Nicht** in `main` zusammenführen, solange V2 nicht freigegeben ist.

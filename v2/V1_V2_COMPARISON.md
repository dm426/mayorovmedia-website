# V1_V2_COMPARISON.md – Vorher / Nachher

Stand: 20.12.2026.
- Vorher: V1 = produktive Website (`docs/`).
- Nachher: V2 = Testversion (`v2/dist`).

Screenshots: Chromium, gleiche Fenstergröße, Cookie-Banner ausgeblendet. Erzeugt mit `qa/compare-shots.js`.
- Desktop 1280 × 900.
- Mobil: iPhone-13-Emulation.

Die gelbe Leiste oben in V2 („Testversion V2 – nicht öffentlich“) gibt es nur in der Testversion.

## Zusammenfassung in Zahlen

| Bereich | V1 | V2 |
|---|---|---|
| Funktionstests TC-01…40 | 25 Pass · 13 Fail · 1 Blocked · 1 N/A | **39 Pass · 0 Fail · 1 Blocked** |
| Customer Journeys (16) | nicht gemessen (Strecke deckte 6 Profile nicht ab: nur Foto, Konferenz, mehrtägig, Imagefilm, unbekannte Location, außerhalb) | siehe `CUSTOMER_JOURNEY_REPORT.md` |
| axe-Verstöße | 1 Regel / 19 Knoten | **0** |
| Mobil-Performance lokal (8 Seiten) | 76,5–99 | **92–97** |
| Mobil-LCP /projekte/ (lokal) | 7,2 s | **3,2 s** |
| Drittanbieter vor Einwilligung | freeprivacypolicy.com | **keine** |
| Preisangabe | netto, Brutto nicht sichtbar | netto **und** brutto, zentral gepflegt, automatisch geprüft |
| Anfragbare Leistungen | nur Videopaket (+ Fotos) | Eventfilm, Eventfotografie, Foto+Video, Konferenz, Imagefilm, Individuell |
| Sprachen | DE/EN/ES | DE/EN/ES. Eingaben bleiben beim Sprachwechsel erhalten |

## Wesentliche Änderungen
1. **Navigation nach Briefing:**
   - Menüpunkte: Leistungen · Preise und Pakete · Referenzen · Über uns · FAQ · Kontakt
   - roter Knopf „Projekt anfragen“
   - neue Seiten /leistungen/, /preise/, /ueber-uns/, /kontakt/ in drei Sprachen
2. **Anfrage statt „Buchung“:**
   - Assistent in 7 Schritten: Leistung → Paket → Extras → Event → Kontakt → Prüfen → Bestätigung
   - Fehlermeldungen direkt am Feld
   - Zwischenstand bleibt erhalten
   - verständliche Bestätigung mit Vorgangsnummer
3. **Preise:**
   - Alle Preise kommen aus einer zentralen Datei (`src/offer.py`).
   - Netto und brutto werden gezeigt.
   - Hinweis auf Fahrtkosten und „auf Anfrage“-Posten.
   - Der Build bricht ab, wenn irgendwo ein Preis abweicht.
4. **Leistungsseiten** führen mit Vorauswahl direkt in die passende Anfrage.
5. **Referenzen** sind nach Eventfilm / Konferenz / Imagefilm / Foto filterbar.
6. **Datenschutz:**
   - eigenes, schlankes Cookie-Banner
   - Google Analytics nur nach Einwilligung
   - Videos laden erst nach Klick
7. **Ladezeit:** Bilder in passenden Größen als WebP.
8. **Barrierefreiheit:** Kontrast, Fehlermeldungen, Fokusführung, Tastaturbedienung.

Was **nicht** geändert wurde:
- Inhalte ohne Beleg wurden nicht erfunden: keine neuen Bewertungen, Teamgrößen, Bedingungen oder Nutzungsrechte.
- Rechtstexte (Impressum/Datenschutz) und Anschriften sind unverändert.
- Offene Fragen stehen in `BUSINESS_DECISIONS.md`.

## Screenshots

### Startseite (Desktop)
| V1 | V2 |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/startseite_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/startseite_v2.jpg) |

Neue Navigation nach Briefing. Klare Aussage „Eventfilme und Eventfotografie für Unternehmen“ mit Preisanker „ab 890 € netto“ und „Erster Videoschnitt innerhalb von 48 Stunden“.

### Startseite (Mobil)
| V1 | V2 |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/startseite-mobil_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/startseite-mobil_v2.jpg) |

### Preise
| V1 (Preisbereich der Startseite) | V2 (eigene Seite /preise/) |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/preise_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/preise_v2.jpg) |

V2 zeigt den Bruttobetrag unter jedem Paket. Die Paketinhalte (Std., Full HD/4K, Korrekturrunden, Musik) sind unverändert aus V1 übernommen. Das Etikett „Empfohlen“ ist entfernt (keine Datengrundlage, X-03).

### Anfrage / Buchung (Desktop)
| V1 | V2 |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/buchung_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/buchung_v2.jpg) |

V2: Zusammenfassung rechts mit netto, MwSt. und brutto sowie Kostenhinweis.

### Anfrage / Buchung (Mobil)
| V1 | V2 |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/buchung-mobil_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/buchung-mobil_v2.jpg) |

### Eventfotograf
| V1 | V2 |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/eventfotograf_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/eventfotograf_v2.jpg) |

V2: Der Knopf führt mit „Eventfotografie“ vorausgewählt in die Anfrage (V1: Videopaket).

### Konferenz
| V1 | V2 |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/konferenz_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/konferenz_v2.jpg) |

### Referenzen
| V1 | V2 |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/projekte_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/projekte_v2.jpg) |

V2: Filter nach Kategorie. Lädt mobil deutlich schneller.

### Englisch (Desktop) und Spanisch (Mobil)
| V1 | V2 |
|---|---|
| ![V1](TEST_EVIDENCE/comparison/englisch_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/englisch_v2.jpg) |
| ![V1](TEST_EVIDENCE/comparison/spanisch-mobil_v1.jpg) | ![V2](TEST_EVIDENCE/comparison/spanisch-mobil_v2.jpg) |

## Bekannte Nachteile von V2 gegenüber V1
- /buchen/ lädt mobil etwas langsamer (+0,45 s LCP im Labor), weil der neue Assistent mehr Code braucht (`PERFORMANCE_COMPARISON.md`).
- Der weiche Seitenübergang (0,28 s Überblendung) ist entfernt, weil er Browserfehler erzeugte (V2-007).
- 25 Titles/Descriptions sind länger als empfohlen (`SEO_AUDIT_REPORT.md`, P3).
- Die Anfrage ist mehrstufig: im Durchschnitt 14–19 Klicks/Eingaben statt eines langen Formulars. Dafür werden Pflichtangaben je Schritt geprüft, und ein Abbruch ist seltener ein Totalverlust (Zwischenstand bleibt erhalten).

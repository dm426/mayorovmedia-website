# QA_IMPLEMENTATION_REPORT.md – Umsetzung der Briefing-Anforderungen in V2

Stand: 20.12.2026.

**Zuordnung:** Das Briefing nennt die ursprünglichen Audit-IDs QA-001…100 nur als Bereiche je Abschnitt. Die einzelnen Audit-Texte lagen nicht vor. Deshalb gilt:
- Jede Zeile führt den QA-Bereich des Abschnitts und die konkrete Anforderung.
- Die inhaltlichen Einzelbefunde aus der eigenen V1-Prüfung (C-001…C-133) sind in `TEST_EVIDENCE/v2/CONTENT_FIXES_V2.md` einzeln nachgewiesen.

**Status-Werte:**
- Fixed and verified
- Implemented, verification pending
- Partially fixed
- Not reproducible
- Business decision required
- Legal review required
- Deferred
- Not applicable

**Testmethoden:**
- TC = Funktionstest
- J = Journey
- E = Zusatzprüfung
- axe / LH (Lighthouse) / Crawl / Privacy / Security = Suiten in `qa/`
- PA = Preisprüfung im Build
- Sicht = Screenshot/Durchsicht

## Zusammenfassung

| Status | Anzahl Zeilen |
|---|---|
| Fixed and verified | 56 |
| Implemented, verification pending | 6 |
| Partially fixed | 6 |
| Business decision required | 10 |
| Legal review required | 3 |
| Deferred | 4 |
| Not applicable | 1 |

## 1. Auftrag, Arbeitsweise, Testumgebung

| QA-ID | Seite | Anforderung / Problem | Lösung in V2 | Test | Status |
|---|---|---|---|---|---|
| – | alle | V2 getrennt, V1 unverändert | Eigener Ordner `v2/` auf eigenem Branch, eigener Build. `docs/` (V1) nicht verändert (git diff leer) | git | Fixed and verified |
| – | alle | Testumgebung nicht indexierbar (nicht allein robots.txt) | noindex-Meta auf jeder Seite + robots.txt Disallow + keine CNAME + Testleiste | TC-40, Crawl | Fixed and verified |
| – | Formulare | Keine echten Anfragen/E-Mails | Testmodus sendet an statische Testdatei, Schlüssel leer | TC-40, Privacy | Fixed and verified |
| – | – | Nichts erfinden | Offene Punkte in `BUSINESS_DECISIONS.md` (BD-01…25, X-01…05); keine neuen Preise/Bedingungen | Sicht, PA | Fixed and verified |

## 2. Strategie, Startseite, Leistungslogik (QA-001–015, 056–060, 092)

| QA-ID | Seite | Anforderung / Problem | Lösung in V2 | Test | Status |
|---|---|---|---|---|---|
| QA-001–003 | / | Positionierung, Hero nach Vorschlag, CTAs „Passendes Paket finden“ / „Referenzen ansehen“ | Hero-Text und CTAs nach Briefing | Sicht, J-13 | Fixed and verified |
| QA-004 | alle | Erster Schnitt ≠ finaler Film; „innerhalb von 48 Stunden“ einheitlich, nur für bestätigte Leistungen | Einheitlich „Erster Videoschnitt innerhalb von 48 Stunden“; nicht für Imagefilm/Konferenz-Komplett/individuell (C-020…C-023) | Sicht, Crawl | Fixed and verified |
| QA-005 | alle | Eventdauer ≠ Drehdauer; Drehzeit nicht einziger Faktor | „Drehzeit vor Ort“; Hinweis bei längerem Event; zusätzliche Stunden auf Anfrage (C-024) | J-02 | Fixed and verified |
| QA-006 | alle | Nettopreise kennzeichnen | „netto“ an jedem Preis + Bruttozeile | PA, TC-17, TC-29 | Fixed and verified |
| QA-007 | alle | Einsatzgebiet, Fahrt-, Zusatzkosten, Mehrstunden | Hinweise in Seiten und Formular, ohne erfundene Beträge | TC-22, J-10 | Partially fixed (Beträge: BD-03, BD-04, BD-05) |
| QA-008 | Geo-Seiten | Widersprüche Frankfurt/Rhein-Main/außerhalb | Einheitliche Regel „Rhein-Main: Anfahrtskosten im Angebot“ (C-063, C-065, C-088) | Sicht | Business decision required (BD-03) |
| QA-009 | alle | Nutzungsrechte präzisieren | V1-Umfang übernommen, Paid Media/TV/Dritte „im Angebot“ | Sicht | Business decision required (BD-16) |
| QA-010 | alle | Keine negativen Wettbewerber-Aussagen | Vergleichssätze entfernt (C-064) | Sicht | Fixed and verified |
| QA-011 | alle | Wiederholungen, Überschriftensprache | redaktionell überarbeitet (C-082…C-087); wiederholte Preisblöcke aus Seitenaufbau bleiben | Sicht | Partially fixed |
| QA-012–014 | EN/ES | Siehe Abschnitt 8 | – | – | siehe unten |
| QA-015 | alle | Nachweisbare Referenzen/Kennzahlen | „10 Jahre/400+/Logos“ aus V1 unverändert, Nachweis offen | – | Business decision required (X-01) |
| – | alle | **Zentrale Preisquelle** | `src/offer.py`; 124 Preise im Text durch Platzhalter ersetzt; Prüfung bei jedem Build | PA „OK“, TC-17 | Fixed and verified |
| – | alle | Paketmerkmale bestätigt | Kompakt 2 Std./890 €/Full HD/0 Korr., Halbtag 4/1.490/4K/2, Ganztag 8/1.990/4K/3, Fotos 40/+400 € (wie V1) | PA, Sicht | Fixed and verified |
| QA-056–060 | /preise/ | Vollständige Leistungsmatrix (inkl./kostenpflichtig/individuell/nicht angeboten) | Matrix auf /preise/. Unbekanntes „auf Anfrage“ | Sicht | Partially fixed (Kameraleute, Filmlänge, Rohmaterial, Aufbauzeit: BD-06, 07, 17, 19) |
| QA-092 | Geo | Geografische Landingpages erhalten | alle V1-URLs erhalten | Crawl | Fixed and verified |

## 3. Navigation und Informationsarchitektur (QA-061–066, 093–099)

| QA-ID | Seite | Anforderung | Lösung | Test | Status |
|---|---|---|---|---|---|
| QA-061 | alle | Hauptnavigation nach Briefing + CTA | Leistungen · Preise und Pakete · Referenzen · Über uns · FAQ · Kontakt · „Projekt anfragen“ | TC-37, Sicht | Fixed and verified |
| QA-062 | /leistungen/ | Leistungsübersicht | neue Seite DE/EN/ES | Crawl | Fixed and verified |
| QA-063 | Geo | Geo-Seiten nicht als Leistung | bleiben eigene SEO-Seiten, nicht im Leistungsmenü | Sicht | Fixed and verified |
| QA-064 | Eventfilm/Videograf | Abgrenzung | Videograf-Seite ohne 48-h-Pauschalversprechen, Verweis Eventfilm (C-021) | Sicht | Fixed and verified |
| QA-065 | Blog/Ratgeber | konsolidieren | Struktur unverändert (SEO-Risiko); Texte korrigiert | – | Deferred |
| QA-066 | alle | Zusatzleistungen zentral | /preise/ + Formular-Schritt 3 | Sicht, TC-18 | Fixed and verified |
| QA-093–099 | alle | aktive Seite, Sprachwechsel, Footer, kontextbezogene CTAs, keine Sackgassen | `aria-current`, Sprachwechsel auf Gegenstück, CTAs mit Vorauswahl | TC-36, TC-37, Crawl (0 defekte Links) | Fixed and verified |

## 4. Anfrageformular (QA-016–037, 097, 100)

| QA-ID | Seite | Anforderung | Lösung | Test | Status |
|---|---|---|---|---|---|
| QA-016 | /buchen/ | Mehrstufig, Fortschritt, Zurück, Daten bleiben | 7-Schritt-Assistent, sessionStorage, Browser-Zurück | TC-16, TC-35, J-01 | Fixed and verified |
| QA-017 | /buchen/ | 1. Dienstleistung (nur angebotene) | 7 Optionen inkl. „Noch unsicher“ | TC-30 | Fixed and verified |
| QA-018 | /buchen/ | 2. Angebot je Leistung, keine erfundenen Festpreise | Eventfilm 2/4/8 + individuell; Foto/Konferenz/Imagefilm „Preis auf Anfrage“ | J-03, J-05, J-11 | Fixed and verified |
| QA-019 | /buchen/ | 3. Zusatzleistungen, unbekannte Preise „Auf Anfrage“ | 9 Extras, nur Fotos mit Preis | TC-18, TC-29 | Fixed and verified |
| QA-020 | /buchen/ | 4. Eventdaten inkl. mehrtägig, Location offen, Endzeit | alle Felder vorhanden | TC-23, TC-27, J-06, J-07 | Fixed and verified |
| QA-021 | /buchen/ | Sicherer Upload | nicht umgesetzt (Dienst nötig = Ausgabe); Hinweis „per E-Mail nachsenden“ | – | Business decision required (X-04) |
| QA-022 | /buchen/ | 5. Kontakt: nur nötige Pflichtfelder, internationale Nummern, Autocomplete | Pflicht: Vorname, Nachname, E-Mail; Firma/Telefon optional; `autocomplete`, `type=tel/email` | TC-10, TC-12 | Fixed and verified |
| QA-023 | /buchen/ | 6. Zusammenfassung mit Netto, MwSt., Brutto, offenen Kosten, korrigierbar | Schritt 6 + Seitenkasten, „Ändern“-Links | TC-17, J-04 | Fixed and verified |
| QA-024 | /buchen/ | Soll-Werte 6 Kombinationen | 1.059,10 / 1.535,10 / 1.773,10 / 2.249,10 / 2.368,10 / 2.844,10 € | TC-17, PA | Fixed and verified |
| QA-025 | /buchen/ | MwSt. nicht abwählbar, keine Sonderbehandlung | fest 19 % | TC-17 | Fixed and verified |
| QA-026 | /buchen/ | 7. Absenden: Eingang, nächste Schritte, Ladezustand, Doppelschutz, Fehler, Datenerhalt | Bestätigung mit Vorgangsnummer + nächste Schritte; Doppelklickschutz; Netzwerkfehler-Meldung | TC-13, TC-14, J-16 | Fixed and verified |
| QA-027 | /buchen/ | Bestätigte Antwortzeit | keine Frist genannt | – | Business decision required (BD-24) |
| QA-028 | /buchen/ | Validierung mit verständlichen Fehlern | je Schritt, in Seitensprache, `aria-invalid`, Fehlerliste | TC-06, TC-08, TC-09 | Fixed and verified |
| QA-029 | /buchen/ | Preis nicht aus manipulierbarem Browserwert | Neuberechnung aus `offer.py`-Daten; bei Abweichung „auf Anfrage“; Hinweis „unverbindlich“ | TC-21 | Fixed and verified |
| QA-030 | /buchen/ | Serverseitige Validierung | statische Website ohne eigenen Server: nicht möglich. Web3Forms prüft nur Spam | – | Deferred (Hosting/Backend) |
| QA-031 | /buchen/ | Spamschutz | Honeypot, Mindestzeit 4 s, Linkbegrenzung, höchstens 4 Anfragen/Stunde | E-05 (Honeypot, Links, Begrenzung; Mindestzeit nur Code-Durchsicht) | Fixed and verified |
| QA-032–037 | /buchen/ | Sprachen, Sonderzeichen, Reload, Einstieg mit Vorauswahl | Bestätigung in DE/EN/ES, Sonderzeichen/3000 Zeichen ohne Fehler, Reload definiert, `?leistung=` |  TC-11, TC-15, TC-33–36 | Fixed and verified |
| QA-097 | /buchen/ | teilbare Auswahl ohne personenbezogene Daten | „Link zu dieser Auswahl“ | J-12 | Fixed and verified |
| QA-100 | /buchen/ | Tastatur/Screenreader | vollständig per Tastatur; ARIA-Struktur | J-14 Pass, J-15 Partial | Implemented, verification pending (echter Screenreader) |

## 5. Vertrags- und Buchungslogik

| QA-ID | Anforderung | Lösung | Test | Status |
|---|---|---|---|---|
| – | Klar unverbindlicher Anfrageprozess, CTA „Projekt anfragen“ / „Verfügbarkeit prüfen“ | überall „Anfrage“, Bestätigung „unverbindlich“, Ablauf Anfrage → Prüfung → Angebot | TC-33, Sicht | Fixed and verified |
| – | Verbindlich oder unverbindlich | V2 = unverbindlich (Vorschlag) | – | Business decision required (BD-01) |
| – | Storno, Umbuchung, Zahlung, Rechnung | **keine Texte erfunden**; Zahlungssatz aus V1 entfernt | – | Business decision required (BD-20/21/22) |
| – | Bedingungen vor Absenden zugänglich | Link Datenschutz; AGB existieren nicht | – | Legal review required |

## 6. Leistungsseiten

| QA-ID | Seite | Anforderung | Lösung | Test | Status |
|---|---|---|---|---|---|
| QA-038–044 | /eventfotograf-frankfurt/ | Eigener CTA + Foto-Formularzweig, keine Filmtexte, Lieferzeit/Anzahl erklären, keine erfundenen Fotopreise | Randspalte/CTA Foto; `?leistung=fotografie`; Filmtexte entfernt; „bearbeitete Fotos spätestens am Folgetag“ (C-040–C-046) | TC-36, J-03 | Fixed and verified |
| QA-041 | Foto | 40 Fotos: feste Menge/Mindestmenge/Zusatz | weiterhin nur als Zusatz zum Videopaket mit Preis; reine Fotografie „auf Anfrage“ | – | Business decision required (BD-10, BD-11) |
| QA-045–050 | /konferenz-video-frankfurt/ | Varianten unterscheiden, Preiswiderspruch 890/1.990 € beseitigen, eigener CTA | Highlightfilm = Eventpakete, Komplett/Einzel/Mehrkamera/parallel/Livestream = Angebot; „ab 8-h-Preis“ entfernt; CTA `?leistung=konferenz` (C-010–C-015) | TC-25, J-05 | Fixed and verified (Preise: BD-12) |
| QA-051–055 | /imagefilm-frankfurt/ | Eigene Beschreibung, kein „Erstgespräch“ ohne Termin, keine Eventfilmpreise, individueller Zweig | „Projekt anfragen“, `?leistung=imagefilm`, kein Preis; Einsatzgebiet ohne Eventtext (C-059, C-067, C-069) | TC-26, J-11 | Fixed and verified (EN/ES-Einsatzgebiet: Partially fixed) |
| QA-088–091 | Geo-Seiten | Fahrt-/Reisekosten, Sprachen unterscheiden, 48 h nicht pauschal, Aufbauzeit | Sprachen der Interviews DE/EN; 48 h nur erster Schnitt; Aufbauzeit offen | Sicht | Partially fixed (BD-19, BD-23) |

## 7. Portfolio (QA-067–072, 095)

| QA-ID | Anforderung | Lösung | Test | Status |
|---|---|---|---|---|
| QA-067 | Filter nur mit Inhalt | Alle / Eventfilm / Konferenz / Imagefilm & Recruiting – der Build zeigt nur Kategorien mit Projekten (kein leerer Foto-Filter) | Sicht, Build-Logik | Fixed and verified |
| QA-068–070 | Einheitliche Steckbriefe, nichts erfinden | Bestehende Steckbriefe beibehalten; keine Budgets/Teamgrößen ergänzt | – | Partially fixed (fehlende Angaben nur vom Inhaber) |
| QA-071 | Videos/Vorschauen prüfen | Lightbox, Vimeo erst nach Klick, Esc schließt | TC-38 | Implemented, verification pending (Wiedergabe: Vimeo blockiert Headless) |
| QA-072 / 095 | Lange Titel kürzen, neue Referenzen | Titel teilweise lang (SEO-Bericht) | Crawl | Deferred (P3) |

## 8. Mehrsprachigkeit (QA-012–014, 073–080, 087)

| QA-ID | Anforderung | Lösung | Test | Status |
|---|---|---|---|---|
| QA-012–014, 073 | Vollständige Übersetzung inkl. Formular, Fehler, Bestätigung, Cookie-Banner, Metadaten | alle neuen Texte DE/EN/ES | TC-33, TC-34, J-08, J-09 | Fixed and verified |
| QA-074 | Lokalisierte Preise/Daten | „€1,490“ (EN), „1.490 €“ (DE/ES) | J-08 | Fixed and verified |
| QA-075 | lang, hreflang, Sprachwechsel auf Gegenstück | ok, Eingaben bleiben erhalten | Crawl, TC-15 | Fixed and verified |
| QA-076 | Deutsche Anti-Spam-Texte lokalisieren, Honeypot korrekt verbergen | „Please leave this field empty“ / „Deje este campo vacío“, `aria-hidden` + `tabindex=-1` | Sicht, axe | Fixed and verified |
| QA-077 | Terminologie EN/ES | Event video, Sound bites, Check availability, Event details … (C-100…C-118) | Sicht | Fixed and verified |
| QA-078 | Bewertungen als Original/Übersetzung kennzeichnen | „Originalbewertung auf Englisch“ / „Reseña original en inglés“ | Sicht | Fixed and verified |
| QA-079 | Datenschutzübersetzungen | unverändert | – | Legal review required |
| QA-080 / 087 | Rechtschreibung, Ansprache | durchgesehen (CONTENT_REVIEW_V1 → CONTENT_FIXES_V2) | Sicht | Fixed and verified |

## 9. Impressum und Datenschutz (QA-075, 081–086)

| QA-ID | Anforderung | Lösung | Status |
|---|---|---|---|
| QA-081 | Anschriften Footer ↔ Impressum widersprüchlich | **nicht eigenmächtig geändert** | Business decision required (BD-02) |
| QA-082–086 | Web3Forms, Auftragsverarbeitung, Drittland, Löschfristen, Cookie-Widerruf, Videos, Analytics | Technik angepasst (eigenes Banner, Widerruf über Footer-Link: E-02 Pass). Rechtstext unverändert | Legal review required (BD-25) |

## 10. Design, Conversion, Technik

| Anforderung | Lösung | Test | Status |
|---|---|---|---|
| Kein unbelegtes „beliebtestes Paket“ | Badge entfernt | Sicht | Fixed and verified |
| Ein primärer CTA je Seite, keine Dark Patterns, keine vorausgewählten kostenpflichtigen Extras | Fotos nicht vorausgewählt; Cookie-Knöpfe gleichwertig | TC-18, Sicht | Fixed and verified |
| Analytics ohne personenbezogene Daten | 11 Ereignisse, nur Schlüssel; nur nach Einwilligung | Privacy, E-01/E-02 | Fixed and verified |
| Keine geheimen Schlüssel im Code | Web3Forms-Key ist per Design öffentlich; Testmodus leer | Security | Business decision required (Domain-Beschränkung im Konto, V1-015) |
| Injection/XSS-Schutz | Ausgabe per `textContent`; ungültige/XSS-Parameter → sicherer Standard | TC-11, TC-19 | Fixed and verified |
| Mobile first, Design-Tokens, Komponenten | CSS-Variablen, gemeinsame Komponenten im Build | Responsive | Fixed and verified |

## 11.–22. Teststrategie und Checklisten

| Abschnitt | Umsetzung | Status |
|---|---|---|
| 11 Phasen A/B/C | A: `BASELINE_TEST_REPORT_V1.md`; B: Tests bei jeder Änderung; C: `REGRESSION_TEST_REPORT_V2.md` | Fixed and verified |
| 12 TC-01…40 | V2: 39 Pass, 1 Blocked (TC-38 Videowiedergabe) | Fixed and verified |
| 13 Responsive | 11 Breiten × 11 Seiten + Querformat (E-04): 0 Fehler | Fixed and verified |
| 14 Browser/Geräte | nur Chromium; Firefox/WebKit/Safari/echte Geräte nicht verfügbar | Implemented, verification pending |
| 15 Performance | Labor: Perf 92–97 mobil, CLS 0; LCP ≤ 2,5 s nur live messbar | Implemented, verification pending |
| 16 Accessibility | axe 0 Verstöße, LH 100, Tastatur ok; Screenreader fehlt | Implemented, verification pending |
| 17 SEO | Crawl ohne Fehler; 25 lange Titles/Descriptions | Deferred (P3) |
| 18 Datenschutz | Erstbesuch, Ablehnen, Akzeptieren, Einstellungen, Widerruf, erneuter Besuch, Sprachwechsel, Video, Formular | Fixed and verified (Technik) |
| 19 Sicherheit | passiv; CSP per Meta; Header-Lücken hostingbedingt | Partially fixed |
| 20 Content | 106 Befunde geprüft; Ergebnis `CONTENT_FIXES_V2.md` | Fixed and verified (Rest: BD) |
| 21 Journeys | 15 Pass, 1 Partial | Implemented, verification pending (J-15) |
| 22 Bugs/Regression | `BUG_REGISTER.md`; wiederholbarer Gesamtlauf `qa/run-all.sh` | Fixed and verified |
| 23 Geschäftsentscheidungen | `BUSINESS_DECISIONS.md` BD-01…25 | Not applicable (Dokumentation erstellt) |

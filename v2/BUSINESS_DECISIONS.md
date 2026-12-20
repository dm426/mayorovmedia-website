# BUSINESS_DECISIONS.md – Offene Geschäftsentscheidungen (BD-01 … BD-25)

Stand: 20.12.2026 · Website V2 (Testversion, nicht live)

Diese Punkte kann nur der Inhaber festlegen. Die Website darf hier nichts erfinden (Briefing Abschnitt 1 und 23).
V2 arbeitet bis zur Entscheidung mit **vorläufigen, neutralen Formulierungen** („nennen wir Ihnen im Angebot“, „auf Anfrage“).
In der Preistabelle unter `/preise/` steht für jeden offenen Punkt „auf Anfrage“. Sobald ein Punkt entschieden ist, wird er an **einer** Stelle eingetragen:
- Preise und Pakete: `v2/src/offer.py`
- Matrix-Texte: `v2/src/pages_v2.py`
- Anfrage-Strecke: `v2/src/booking_i18n.py`

Danach wird neu gebaut, und die Preisprüfung kontrolliert automatisch alle Beträge.

**Legende Launch-Relevanz:**
- **Blocker:** muss vor dem Livegang entschieden sein.
- **Wichtig:** sollte vor dem Livegang entschieden sein; die vorläufige Formulierung ist vertretbar.
- **Später:** kann nach dem Livegang ergänzt werden.

Fundstellen (C-xxx) beziehen sich auf `TEST_EVIDENCE/v1/CONTENT_REVIEW_V1.md`.

| BD | Frage an den Inhaber | Stand V1 (alt) | Vorläufige Lösung in V2 | Optionen | Launch |
|---|---|---|---|---|---|
| BD-01 | Ist die Online-Anfrage **verbindlich** (Buchung) oder **unverbindlich** (Anfrage → Angebot → Auftrag)? | „Verbindlich anfragen“, „Rechnung zahlbar vor dem Event“ an 10+ Stellen, ohne AGB/Storno (C-030 ff.) | Unverbindlicher Prozess: Anfrage → Verfügbarkeitsprüfung → Angebot → Auftrag erst nach Bestätigung des Kunden. Knöpfe „Projekt anfragen“, „Verfügbarkeit prüfen“. | a) unverbindlich (empfohlen, rechtlich einfacher) · b) verbindlich mit AGB, Storno, Widerrufs- und Zahlungsregeln | **Blocker** |
| BD-02 | Welche Anschrift gilt öffentlich? Footer: Platz der Einheit 2, 60327 Frankfurt · Impressum: Seehofstr. 35 · Texte: „Wir sitzen in Sachsenhausen“ | widersprüchlich (C-060) | **Nicht geändert**, weil das Briefing Adressänderungen verbietet. Der Widerspruch ist hier dokumentiert. „Sachsenhausen“-Sätze sind in V2 neutralisiert („in Frankfurt“). | Büroadresse = Ladungsfähige Anschrift? Rechtliche Prüfung | **Blocker** |
| BD-03 | Für welches Gebiet gelten die Festpreise? | „Frankfurt und Rhein-Main“, teils ohne Grenze (C-063) | „Frankfurt und Rhein-Main; außerhalb individuelles Angebot“. In der Anfrage gibt es die Auswahl Rhein-Main / Deutschland / Ausland. | Stadtgebiet · Radius in km · Liste von Städten | Wichtig |
| BD-04 | Wie werden Fahrt- und Reisekosten berechnet? | nicht geregelt | „Fahrt- und ggf. Reisekosten individuell im Angebot“ | Pauschale je km · Pauschale je Zone · Bahn/Hotel nach Aufwand | Wichtig |
| BD-05 | Was kostet eine zusätzliche Stunde, wenn das Event länger dauert? | nicht geregelt (C-024, C-057) | Extra „Zusätzliche Stunden“ ohne Preis. Die Anfrage-Strecke weist automatisch hin, wenn die Eventdauer länger als das Paket ist. | Stundensatz netto · Aufstockung auf nächstes Paket | Wichtig |
| BD-06 | Wie viele Kameraleute / Fotografen sind je Paket enthalten? | teils „ein Team“, teils offen (C-043, C-054) | „Team richtet sich nach Ihrem Event“, „Weitere Kameraperson“ als Extra ohne Preis | 1 Person je Paket · Ganztag mit 2 | Wichtig |
| BD-07 | Wie lang ist der Highlightfilm? | uneinheitlich (C-055) | „meist 60 Sek. bis gut 2 Min.“ (aus V1 übernommen) | feste Länge je Paket | Später |
| BD-08 | Welche Videoformate sind enthalten (16:9, Hochformat 9:16, 1:1)? | „auch Hochformat“ vs. „Zusatzleistung“ (C-051) | Hochformat als Extra „auf Anfrage“ | inkl. ab Halbtag · immer Extra mit Preis | Wichtig |
| BD-09 | Sind Kurzinterviews/O-Töne enthalten? | „Statements“ inkl. vs. „Interviews“ als Extra (C-050) | Extra „Kurzinterviews / O-Töne“ „auf Anfrage“ | inkl. · Extra mit Preis | Wichtig |
| BD-10 | Gibt es reine Eventfotografie ohne Video? Zu welchem Preis? | Fotografen-Seite ohne buchbares Foto-Angebot (C-040) | Leistung „Eventfotografie“ ist in der Anfrage wählbar, Preis „individuelles Angebot“ | Foto-Pakete 2/4/8 Std. mit Preisen | Wichtig |
| BD-11 | Was genau umfasst „40 Fotos für 400 €“ (Bearbeitung, Lieferzeit, mehr Fotos)? | 40 Fotos + 400 € bestätigt, Details offen (C-041) | „40 bearbeitete Fotos, + 400 € netto, Lieferung spätestens am Tag nach dem Event“, nur zusammen mit einem Eventfilm-Paket | Preis für weitere Fotos | Später |
| BD-12 | Was kostet eine Konferenzaufzeichnung (komplette Vorträge, mehrere Säle)? | drei Preislogiken auf einer Seite: 890 / 1.990 € / „individuell“ (C-010) | **Eine** Aussage: Highlightfilm = Eventfilm-Pakete ab 890 € netto; komplette Aufzeichnung = individuelles Angebot. Livestream nur „auf Anfrage“. | Konferenz-Pakete mit Preis | **Blocker** (Widerspruch im Briefing genannt) |
| BD-13 | Lieferzeiten je Produktionsart (Konferenz, Imagefilm, Same-Day)? | 48 h wird auf alles übertragen (C-021) | 48 h nur für „ersten Videoschnitt“ bei Eventfilm-Paketen. Alles andere: „Lieferzeit laut Angebot“. | Feste Fristen je Leistung | Wichtig |
| BD-14 | Wann kommt der **fertige** Film nach den Korrekturen? | „In 48 Stunden zum Eventfilm“ verwechselt Erstschnitt und Endfassung (C-020) | Matrix „Finale Lieferung: auf Anfrage“; überall „Erster Videoschnitt innerhalb von 48 Std.“ | z. B. „innerhalb von 2 Werktagen nach Freigabe“ | Wichtig |
| BD-15 | Korrekturumfang (was zählt als Runde? Kompakt wirklich 0?) | „In jedem Paket … entfernen lassen“ vs. „Kompakt: keine Korrekturen“ (C-052) | 0 / 2 / 3 Runden, Fußnote: Personen, die nicht gezeigt werden wollen, werden immer entfernt | Definition einer Runde · Preis für Zusatzrunde | Später |
| BD-16 | Nutzungsrechte: Umfang (Paid Ads, TV, Weitergabe an Sponsoren/Agenturen)? | „inklusive“, Umfang unklar (C-053) | „inklusive: Social Media, Website, interne Kommunikation, Bewerbung der nächsten Veranstaltung“ (aus V1). Paid Media / TV / Dritte „klären wir im Angebot“. | schriftliche Lizenzbedingungen | **Blocker** (rechtlich) |
| BD-17 | Gibt es Rohmaterial, und zu welchem Preis? | nicht geregelt (C-058) | Matrix „Rohmaterial: auf Anfrage“ | inkl. · gegen Aufpreis · nein | Später |
| BD-18 | Preise der Zusatzleistungen (Stunde, Kamera, Untertitel, Hochformat, Drohne, Same-Day, Livestream)? | nur Fotos (400 €) hat einen Preis (C-008) | Alle Extras sind wählbar, aber nur Fotos fließen in die Summe. Die anderen tragen den Hinweis „Preis im Angebot“, damit der Kunde keinen falschen Endpreis sieht. Drohne wird nur angefragt, nicht versprochen. | Preisliste Extras | Wichtig |
| BD-19 | Ist Auf- und Abbau in der Drehzeit enthalten? | nicht geregelt (C-056) | Matrix „Aufbauzeit: auf Anfrage“ | inkl. · zusätzlich | Später |
| BD-20 | Stornobedingungen? | keine (C-033) | keine Aussage; die Anfrage ist unverbindlich, die Konditionen stehen im Angebot | Staffel nach Tagen vor Event | **Blocker**, falls BD-01 = verbindlich |
| BD-21 | Umbuchung / Terminverschiebung? | keine (C-033) | keine Aussage, wie BD-20 | kostenlos bis X Tage | Wichtig |
| BD-22 | Zahlungsbedingungen (Vorkasse? Anzahlung? Frist?) | „Rechnung zahlbar vor dem Event“ (C-031) | „Mit dem Angebot erhalten Sie alle Konditionen, auch die Zahlungsbedingungen“ | Vorkasse · 50 % Anzahlung · 14 Tage netto | **Blocker**, falls BD-01 = verbindlich |
| BD-23 | In welchen Sprachen werden Interviews/Untertitel angeboten? | „Englisch oder Spanisch“, strukturierte Daten de/en/es (C-061) | Strukturierte Daten nur `de`, `en`. Interviews „Deutsch oder Englisch“. Die spanische Website gilt als Service. | Spanisch bestätigen? | Wichtig |
| BD-24 | Antwortzeit auf Anfragen? | teils „innerhalb von 24 Std.“ / unbestimmt (C-034) | Keine konkrete Zusage: „Wir melden uns per E-Mail mit einem Angebot.“ | z. B. „innerhalb eines Werktags“ | Später |
| BD-25 | Datenschutz und Vertrag: Datenschutzerklärung an V2 anpassen (eigenes Cookie-Banner statt FreePrivacyPolicy, Web3Forms, kein GA ohne Einwilligung). Gibt es einen Auftragsverarbeitungsvertrag mit Web3Forms? Sollen AGB eingeführt werden? | Datenschutztext beschreibt das alte Consent-Tool | Rechtstexte **nicht verändert**, weil das Briefing es verbietet. Die nötigen Änderungen sind in `LAUNCH_CHECKLIST.md` aufgelistet. | Prüfung durch Anwalt/Datenschutz | **Blocker** |

## Weitere Punkte, die belegt werden müssen (keine BD-Nummer im Briefing)

| Nr. | Thema | Vorgehen in V2 |
|---|---|---|
| X-01 | Aussagen „10 Jahre Erfahrung“, „400+ Events“, „168+ …“ und die Kundenliste (Logos) | Unverändert aus V1 übernommen, weil es Aussagen des Inhabers sind. Vor dem Launch Nachweis/Freigabe der Logonutzung bestätigen. |
| X-02 | Bewertungen: Herkunft (Google/ProvenExpert?) und Originalsprache | V2 kennzeichnet englische Originalbewertungen. Die Quelle muss vor dem Launch bestätigt werden. |
| X-03 | Badge „Beliebtestes Paket“ / „Empfohlen“ | In V2 entfernt (nicht belegt, Briefing Abschnitt 10). Wieder einsetzen nur mit Buchungsdaten als Beleg. |
| X-04 | Datei-Upload im Anfrageformular (Briefing Abschnitt 4) | Mit statischer Website und Web3Forms Free nicht sicher umsetzbar. V2 bittet stattdessen: „Unterlagen gern per E-Mail nachsenden“. Entscheidung: kostenpflichtiger Formular-Dienst mit Upload? (wäre eine **Ausgabe**, deshalb Freigabe nötig) |
| X-05 | Analytics | GA4 (G-H5TB2QVDC5) wird in V2 nur nach Einwilligung und nur im Live-Modus geladen. Wer die Daten sieht und wie lange sie gespeichert werden, muss in die Datenschutzerklärung (BD-25). |

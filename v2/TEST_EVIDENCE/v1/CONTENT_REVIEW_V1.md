# CONTENT_REVIEW_V1 – Inhalts- und Logikprüfung aller Website-Texte (DE/EN/ES)

**Auftrag:** Briefing-Abschnitte 2, 6, 8, 20 – Inhalts-/Logik-Audit, nur lesend.
**Stand der Prüfung:** 20.12.2026, ca. 00:00–00:20 UTC.
**Geprüfte Quellen:** `v2/src/content.py`, `i18n.py`, `pages.py`, `pages_en.py`, `pages_es.py`, `pages_extra_loc.py`, `faq.py`, `build.py` (Textteile: `LOOK`, `UI_DE`, `HOME_EXTRA`, `BTS_*`, Formular-/Strukturdaten-Bausteine), `reviews.json`, `v2/static/js/site.js` (sichtbare Texte). Gegenprobe im gebauten HTML unter `docs/` (V1-Produktivstand).
**Regelquellen (vom Inhaber bestätigt):** `README.md` („Feste Regeln“, Stände 08.–18.12.2026), `OFFENE_PRUEFSTELLEN.md`, `UEBERGABE_07-12-2026_REFERENZEN.md` sowie die im Auftrag genannten bestätigten Fakten.

**Hinweise zur Methode**
- Die Inhaltsdateien in `v2/src/` (content, i18n, pages, pages_en, pages_es, pages_extra_loc, faq) sind zum Prüfzeitpunkt **byte-identisch** mit den V1-Dateien im Projektordner. Alle Befunde gelten damit auch für die produktive Seite (V1).
- `v2/src/build.py` wurde **während der Prüfung parallel verändert** (neue Datei `offer.py`, Zeilen verschoben). Für `build.py` wird deshalb der **Schlüsselname** (z. B. `LOOK["de"]["side_points"]`) angegeben, Zeilennummern nur „ca.“. Für alle anderen Dateien gelten die Zeilennummern zum Prüfzeitpunkt.
- „Ist“-Zitate sind wörtlich (gekürzt mit „…“). Vorschläge sind Formulierungsangebote; wo eine Inhaber-Entscheidung nötig ist (BD = ja), ist der Vorschlag **neutral/vorläufig** formuliert und nimmt die Entscheidung **nicht** vorweg. Platzhalter in eckigen Klammern `[…]` sind nach der Entscheidung zu füllen.
- Prioritäten: **P1** Geschäftslogik/Preise/Zusagen/Buchung/rechtsnahe Aussagen · **P2** UX/Inhalt/Funktion · **P3** Detail/Stil.
- Texte, die im Code stehen, aber nirgends ausgegeben werden (toter Text), sind in C-090 gesammelt und nicht einzeln gezählt.

---

## Zusammenfassung

| Priorität | Anzahl |
|---|---|
| **P1** | 30 |
| **P2** | 45 |
| **P3** | 31 |
| **Summe** | **106** (Befund-IDs C-001 … C-133, inkl. Sammelbefund C-090) |
| davon mit Inhaber-Entscheidung (BD = ja) | 41 |

**Berührte Business Decisions (BD):**
BD-01 (verbindlich/unverbindlich) · BD-02 (Adressen) · BD-03 (Festpreis-Gebiet) · BD-04 (Reisekosten) · BD-05 (Überstunden) · BD-06 (Kameraleute/Fotografen je Paket) · BD-07 (Filmlänge) · BD-08 (Videoformate) · BD-09 (Interviews/Statements) · BD-10 (Fotopakete) · BD-11 (Umfang 40 Fotos) · BD-12 (Konferenzpreise) · BD-13 (Lieferzeiten je Produktion) · BD-14 (Endlieferung) · BD-15 (Korrekturumfang) · BD-16 (Nutzungsrechte) · BD-17 (Rohmaterial) · BD-18 (Zusatzpreise) · BD-19 (Aufbauzeit) · BD-20 (Storno) · BD-21 (Umbuchung) · BD-22 (Zahlungsbedingungen) · BD-23 (Sprachen) · BD-24 (Antwortzeit) · BD-25 (Datenschutz/Vertrag) – **alle 25 sind berührt.**

**Die wichtigsten P1-Befunde (Kurzliste)**
1. **C-010** Konferenzseite nennt drei verschiedene Preislogiken gleichzeitig (Randspalte „Eventfilm ab 890 €“, Abschnitt „Ab 1.990 €“, FAQ 890/1.490/1.990 €, Mehrkamera „individuell“) – BD-12.
2. **C-020/C-021** 48-h-Zusage wird auf Konferenz-Komplettaufzeichnung, „Videograf“-Seite (inkl. Imagefilme/Interviews) und Same-Day übertragen; „Geliefert in 48 Stunden“/„In 48 Stunden zum Eventfilm“ verwechselt ersten Schnitt mit fertigem Film – BD-13/BD-14.
3. **C-030 ff.** Buchungsprozess: „verbindlich anfragen“ + „Rechnung zahlbar vor dem Event“ an 10+ Stellen, ohne Storno-/Umbuchungsregeln – BD-01/BD-20/BD-21/BD-22.
4. **C-040** Eventfotograf-Seite trägt Film-Randspalte („Eventfilm ab 890 € · Erster Schnitt in 48 Stunden“), Film-FAQ („Sie nehmen den Film ab“), „Referenzfilme“, „gedreht“ – und es gibt keinen buchbaren Foto-Einzelauftrag – BD-10/BD-11.
5. **C-060** „Wir sitzen in Frankfurt-Sachsenhausen“ (DE/EN/ES, 6 Seiten) widerspricht der Büroadresse Platz der Einheit 2 (60327) und verweist auf den Bezirk der Privatadresse – BD-02.
6. **C-061** Rhein-Main-Seite verspricht „Interviews auf Englisch oder Spanisch“; strukturierte Daten `knowsLanguage: de, en, es` – bestätigt sind nur DE/EN – BD-23.
7. **C-070** „Garantierte Ergebnisse in 48 Stunden“ (DE/EN/ES) und „10 Jahre, 400+ Events“ (Startseite, FAQ, Kennzahlen) – Jahreszahl ist laut `OFFENE_PRUEFSTELLEN.md` offen.
8. **C-050** Kosten-Ratgeber führt „Interviews“ und „Hochformat-Versionen“ als Zusatzleistung, während Pakete „Statements“ bzw. „finale Formate (auch Hochformat)“ als enthalten darstellen – BD-08/BD-09/BD-18.
9. **C-052** „In jedem Paket … Aufnahmen entfernen lassen / Sie nehmen den Film ab“ vs. Kompakt „keine Korrekturen“ – BD-15.
10. **C-080** Blog: Überschrift „Am Eventtag: kleines Team“ verletzt die feste Regel zur Teamgröße.

---

## Inhaltsverzeichnis
- A. Preise, MwSt., „ab“-Angaben (C-001 – C-009)
- B. Konferenz-Leistungen und -Preise (C-010 – C-015)
- C. 48-Stunden-Zusage, Lieferzeiten, Eventdauer vs. Drehzeit (C-020 – C-029)
- D. Buchung, Vertrag, Zahlung, Storno (C-030 – C-039)
- E. Leistungsseite Eventfotograf, Fotoumfang (C-040 – C-046)
- F. Leistungsumfang: Interviews, Formate, Korrekturen, Nutzungsrechte, Kameras, Filmlänge, Aufbau, Überstunden, Rohdaten (C-050 – C-059)
- G. Region, Adresse, Reisekosten, Sprachen – Videograf & Rhein-Main (C-060 – C-066)
- H. Imagefilm, Erstgespräch, Kontaktflächen (C-067 – C-069)
- I. Unbelegte Aussagen, Wettbewerb, Referenzen, Bewertungen (C-070 – C-079)
- J. Feste Regeln (Teamgröße, Fachwörter, Zeitangaben), Stil DE, Überschriften, Dopplungen (C-080 – C-090)
- K. Übersetzung EN (C-100 – C-109)
- L. Übersetzung ES (C-110 – C-118)
- M. Formulare, UI, fehlende Übersetzungen (C-120 – C-124)
- N. Impressum/Datenschutz, strukturierte Daten (C-130 – C-133)
- O. Konsistenzmatrix wiederholter Fakten

---

## A. Preise, MwSt., „ab“-Angaben

### C-001 · P1 · BD: nein
- **Ort:** `build.py` `LOOK[*]["from"]` (mobile Buchen-Leiste, jede Seite) und `UI_DE["cta"]["event"]` / `pages_en.py` Z. 47 / `pages_es.py` Z. 43 (CTA-Box aller Event-Seiten); `i18n.py` Z. 16/19/25 (`HOME_SEO`/`ES` desc); `pages.py` Z. 721 (Title Eventfilm), Z. 774/775 (Videograf), Z. 805 (Rhein-Main), Z. 637 (Kosten-Ratgeber desc)
- **Sprachen:** DE/EN/ES
- **Ist:** „Eventfilm ab 890 €“ · „Pakete ab 890 € (2 Std.) · erster Schnitt in 48 Stunden · Fotos auf Wunsch.“ · „feste Pakete ab 890 €“
- **Problem:** Preisangabe ohne Netto-Kennzeichnung. Die Randspalte hat `side_vat`, die mobile Leiste und die CTA-Box nicht. Bestätigt: alle Preise zzgl. MwSt. – an jeder sichtbaren Preisstelle (außer Meta-Title, wo Platz fehlt) muss „zzgl. MwSt.“ stehen.
- **Vorschlag:** DE „Eventfilm ab 890 € zzgl. MwSt.“ / „Pakete ab 890 € zzgl. MwSt. (2 Std.) · …“ · EN „Event video from €890 plus VAT“ · ES „Vídeo de evento desde 890 € más IVA“. In Meta-Descriptions „ab 890 € netto“ / „from €890 + VAT“ / „desde 890 € + IVA“.

### C-002 · P2 · BD: nein
- **Ort:** `i18n.py` Z. 67 (`ES.prices_note`), Z. 167 (`U.es.sum_vat`); `faq.py` Z. 24, Z. 161 — gegenüber `pages_es.py` Z. 105/130/161/438/483, `pages_extra_loc.py` Z. 51/56, `LOOK["es"]["side_vat"]`
- **Sprache:** ES
- **Ist:** „Todos los precios sin IVA.“ · „sin IVA“ — an anderen Stellen „más IVA“.
- **Problem:** Uneinheitlich; „sin IVA“ kann als „mehrwertsteuerfrei“ missverstanden werden.
- **Vorschlag ES (überall):** „Todos los precios más IVA.“ / Summenzeile „IVA no incluido“.

### C-003 · P2 · BD: nein
- **Ort:** `build.py` `booking()` Paketkarten (`{p['price']} €`), gebaut: `docs/en/booking/index.html`
- **Sprache:** EN
- **Ist:** „1,490 €“, „1,990 €“ neben „+ €400“ und Summenzeile „€1,890“ (site.js)
- **Problem:** Gemischtes Währungsformat auf derselben Seite.
- **Vorschlag EN:** einheitlich „€890“, „€1,490“, „€1,990“, „+ €400“.

### C-004 · P2 · BD: nein
- **Ort:** `content.py` Z. 83 (DE), Z. 138 (EN); `i18n.py` Z. 67 (ES)
- **Ist:** „Sie können 40 Fotos zu jedem Paket für 400 € extra hinzufügen.“
- **Problem:** Hier fehlt „bearbeitete“ (Buchung, FAQ, Ratgeber sagen „40 bearbeitete Fotos“). Kleinere Unschärfe zur Leistung.
- **Vorschlag:** DE „Zu jedem Paket können Sie 40 bearbeitete Fotos für 400 € dazubuchen. Alle Preise zzgl. MwSt.“ · EN „Add 40 edited photos to any package for €400. All prices plus VAT.“ · ES „Puede añadir 40 fotos editadas a cualquier paquete por 400 €. Todos los precios más IVA.“

### C-005 · P2 · BD: nein
- **Ort:** `build.py` `home()` und `booking()` – JSON-LD `Offer` (`"price": "890"` usw.), `BIZ.priceRange "€€"`
- **Problem:** Strukturierte Preise ohne Hinweis, dass es Nettopreise sind (keine `priceSpecification` mit `valueAddedTaxIncluded: false`). Google kann sie als Endpreis anzeigen.
- **Vorschlag:** `priceSpecification: {"@type":"UnitPriceSpecification","price":890,"priceCurrency":"EUR","valueAddedTaxIncluded":false}`; Angebotsname mit „(zzgl. MwSt.)“ ist nicht nötig.

### C-006 · P1 · BD: ja (BD-03, BD-12)
- **Ort:** `LOOK[*]["side_h"]`/`side_points` – erscheint auf **allen** Seiten mit `cta: event`: Konferenzseite, Eventfotograf, Fallbeispiele Medizin-Gipfel/Museum/Eventtag/Same-Day, Ratgeber Checkliste/Verwendungen/Kosten (gebaut geprüft: `docs/konferenz-video-frankfurt/`, `docs/eventfotograf-frankfurt/`, `docs/projekte/konferenz-aufzeichnung-medizin-gipfel/`)
- **Sprachen:** DE/EN/ES
- **Ist:** „Eventfilm ab 890 €“ · „Erster Schnitt in 48 Stunden“ · „Festpreis nach Eventdauer“ · „40 Fotos für 400 € dazu“
- **Problem:** Die Randspalte ist seitenunabhängig und behauptet Eventfilm-Festpreis und 48 h auch dort, wo individuelle Angebote gelten (Mehrkamera-Konferenz, Medizin-Gipfel) bzw. wo es gar nicht um Film geht (Fotografen-Seite).
- **Vorschlag:** Randspalte je Seitentyp. Eventfilm/Kosten/Same-Day: wie bisher (+ „zzgl. MwSt.“). Konferenz/Medizin-Gipfel: DE „Konferenz aufzeichnen · Highlight-Film: Pakete ab 890 € zzgl. MwSt. · Komplettaufzeichnung mit mehreren Kameras: individuelles Angebot“ (vorläufig bis BD-12) · EN „Conference video · Highlight video: packages from €890 plus VAT · Full multi-camera recording: individual quote“ · ES „Vídeo de congresos · Vídeo resumen: paquetes desde 890 € más IVA · Grabación completa multicámara: presupuesto individual“. Fotograf: siehe C-040.

### C-007 · P2 · BD: nein
- **Ort:** `pages.py` Z. 178
- **Ist:** „Alle Details und Beispielrechnungen auf der Preisseite (<a …>Ratgeber „Was kostet ein Eventfilm?“</a>).“
- **Problem:** Es gibt keine „Preisseite“; verlinkt ist ein Ratgeber. Irreführende Bezeichnung (EN/ES übersetzen korrekt als „guide“).
- **Vorschlag DE:** „Alle Details und Beispielrechnungen stehen im <a>Ratgeber „Was kostet ein Eventfilm?“</a>.“

### C-008 · P1 · BD: ja (BD-18)
- **Ort:** `pages.py` Z. 643/658 (DE FAQ Kosten-Ratgeber), `pages_en.py` Z. 482/498, `pages_es.py` entsprechend; `pages.py` Z. 649 (Preisfaktoren)
- **Ist:** „Gibt es versteckte Kosten? – Nein. … Zusatzleistungen wie weitere Drehstunden, Fotos oder eine zweite Kamera nennen wir vorab im Angebot“ · „Zusatzleistungen: Fotos, Interviews, Drohnenaufnahmen, Untertitel, Hochformat-Versionen für Social Media.“
- **Problem:** Zusatzleistungen werden genannt, aber außer Fotos (400 €) ohne Preis. „Keine versteckten Kosten“ ist nur haltbar, wenn Reisekosten (BD-04) und Überstunden (BD-05) ebenfalls geregelt sind. Drohne wird sonst nirgends angeboten.
- **Vorschlag (vorläufig):** DE „Nein. Was im Paket steckt, steht in der Tabelle oben. Alles darüber hinaus – zum Beispiel weitere Drehstunden, eine zweite Kamera oder Anfahrt außerhalb [BD-03-Gebiet] – nennen wir Ihnen vorab im Angebot. Sie zahlen nur, was vereinbart ist.“ · EN „No. Everything included is listed in the table above. Anything beyond that – such as extra filming hours, a second camera or travel outside [BD-03 area] – is stated in your quote in advance. You only pay what has been agreed.“ · ES „No. Lo que incluye cada paquete figura en la tabla. Todo lo adicional (horas extra de rodaje, una segunda cámara o desplazamientos fuera de [zona BD-03]) se lo indicamos antes en el presupuesto. Solo paga lo acordado.“ Drohne streichen, bis bestätigt.

### C-009 · P2 · BD: nein
- **Ort:** `pages.py` Z. 708 (`F_PREIS`), eingebunden auf Konferenz-, Videograf-, Rhein-Main-Seite; `pages_extra_loc.py` Z. 38/51
- **Ist:** „Was kostet ein Eventfilm bei Ihnen?“ (auch auf der Konferenzseite)
- **Problem:** Auf der Konferenzseite falsche Frage (dort geht es um Konferenzaufzeichnung); verstärkt C-010.
- **Vorschlag:** auf der Konferenzseite durch eigene Frage ersetzen (siehe C-010).

---

## B. Konferenz-Leistungen und -Preise (`/konferenz-video-frankfurt/`)

### C-010 · P1 · BD: ja (BD-12)
- **Ort:** `pages.py` Z. 193 (desc), Z. 208 (Pakete), Z. 727 (`EXTRA` FAQ inkl. `F_PREIS`), Randspalte (C-006), CTA-Box; `faq.py` Z. 99 (vortraege); `pages.py` Z. 589 (Checkliste); EN `pages_en.py` Z. 122/134, ES `pages_es.py` Z. 118/130
- **Sprachen:** DE/EN/ES
- **Ist:** Randspalte „Eventfilm ab 890 €“ · Abschnitt „Ab 1.990 € zzgl. MwSt. (Ganztag). Für eine Mehrkamera-Aufzeichnung mit Bildregie erstellen wir ein individuelles Angebot.“ · FAQ „2 Stunden 890 €, 4 Stunden 1.490 € und 8 Stunden 1.990 €“ · desc „Festpreise, erster Schnitt in 48 h.“ · Checkliste „Pakete ab 890 € (2 Stunden) bis 1.990 € (8 Stunden) … für eine ganztägige Konferenz passt das Ganztagspaket.“ · FAQ-Seite „Dafür erstellen wir ein individuelles Angebot.“
- **Problem:** Vier unvereinbare Preisaussagen auf/zu derselben Leistung (890 € / ab 1.990 € / individuell / „Festpreise“). Unklar, ob die im Intro beschriebene Standardleistung („bis zu drei Kameras, Folien vom Präsentationsrechner, Ton vom Saalpult“) im Ganztagspaket enthalten ist.
- **Vorschlag (vorläufig bis BD-12):** Eine einzige Preisaussage je Leistungsart:
  DE „**Highlight-Film einer Konferenz:** Pakete ab 890 € zzgl. MwSt. (2/4/8 Stunden). **Komplette Aufzeichnung aller Vorträge, mehrere Kameras, Bildregie, Folien direkt im Bild, Livestream:** individuelles Angebot.“
  EN „**Conference highlight video:** packages from €890 plus VAT (2/4/8 hours). **Full recording of all talks, multiple cameras, live vision mixing, slides in the picture, livestream:** individual quote.“
  ES „**Vídeo resumen del congreso:** paquetes desde 890 € más IVA (2/4/8 horas). **Grabación completa de todas las ponencias, varias cámaras, realización en directo, diapositivas en imagen, retransmisión en directo:** presupuesto individual.“
  desc DE: „Konferenzen in Frankfurt filmen: Highlight-Film zum Paketpreis, komplette Vortragsaufzeichnung mit mehreren Kameras auf Angebot.“ (EN/ES analog). FAQ `F_PREIS` auf dieser Seite ersetzen durch „Was kostet die Aufzeichnung unserer Konferenz?“ mit obigem Text.

### C-011 · P1 · BD: ja (BD-06, BD-12)
- **Ort:** `pages.py` Z. 194/200 (Teaser/Intro), Z. 202 („Mehrfach nutzbar“); EN Z. 126/128; ES Z. 122/124
- **Ist:** „Wir arbeiten mit bis zu drei Kameras, holen die Folien direkt vom Präsentationsrechner ins Bild und nehmen den Ton vom Saalpult.“ · „Mehrfach nutzbar: komplette Vorträge, Highlight-Film, Speaker-Clips aus einem Dreh.“
- **Problem:** Liest sich als Standardumfang, ist aber laut Preisabschnitt individuell. „Aus einem Dreh“ suggeriert, dass alle drei Ergebnisse in einem Preis enthalten sind. Anzahl Kameraleute nicht genannt.
- **Vorschlag DE:** „Je nach Ziel arbeiten wir mit einer Kamera für den Highlight-Film oder mit bis zu drei Kameras, Bildregie und Folien direkt vom Präsentationsrechner für die komplette Aufzeichnung.“ · „Mehrfach nutzbar: Aus einem Drehtag können komplette Vorträge, ein Highlight-Film und Speaker-Clips entstehen – was Sie brauchen, legen wir im Angebot fest.“ (EN/ES analog: „Depending on your goal, we work with one camera for a highlight video or with up to three cameras, live vision mixing and slides … for a full recording.“ / „Según el objetivo, trabajamos con una cámara para el vídeo resumen o con hasta tres cámaras, realización en directo y diapositivas … para la grabación completa.“)

### C-012 · P1 · BD: ja (BD-13)
- **Ort:** `pages.py` Z. 206 (Ablauf „4. Lieferung“), Z. 193 (desc), Z. 727 (`F_SCHNELL` auf Konferenzseite); EN Z. 122/132; ES Z. 118/128
- **Ist:** „Lieferung: erster Schnitt nach 48 Stunden, danach die finalen Formate.“ · „erster Schnitt in 48 h“
- **Problem:** Die bestätigte 48-h-Zusage gilt für die Event-Pakete. Hier wird sie pauschal auf Konferenzaufzeichnungen (auch komplette Mehrkamera-Aufzeichnung, mehrere Vorträge, ggf. mehrtägig) übertragen.
- **Vorschlag DE (vorläufig):** „Lieferung: Highlight-Film als erster Schnitt spätestens 48 Stunden nach dem Event; Lieferzeit der kompletten Vortragsaufzeichnungen [BD-13] laut Angebot.“ · EN „Delivery: highlight video as a first cut no later than 48 hours after the event; delivery time for the full talk recordings [BD-13] as stated in your quote.“ · ES „Entrega: primer montaje del vídeo resumen como máximo 48 horas después del evento; plazo de las grabaciones completas [BD-13] según presupuesto.“

### C-013 · P1 · BD: ja (BD-12)
- **Ort:** `build.py` Leistungsseiten mit `cta: event` – Knopf „Paket buchen“ vor erstem `<h3>`, CTA-Box „Paket buchen“; Konferenzseite und Medizin-Gipfel
- **Problem:** Für eine individuell kalkulierte Mehrkamera-Aufzeichnung wird ein Festpreis-Paket zur Buchung angeboten.
- **Vorschlag:** Auf der Konferenzseite Primärknopf DE „Angebot für Ihre Konferenz anfragen“ / EN „Request a conference quote“ / ES „Solicitar presupuesto para su congreso“; „Paket buchen“ nur als Zweitknopf mit Zusatz „für den Highlight-Film“.

### C-014 · P2 · BD: ja (BD-12)
- **Ort:** Konferenzseite gesamt (`pages.py` Z. 188–222, `MORE` Z. 847–855)
- **Problem:** Folgende Varianten werden nicht unterschieden bzw. fehlen: einzelne Vorträge (nur einzelne Programmpunkte filmen), parallele Bühnen/Räume, Mehrtägigkeit (nur im Kosten-Ratgeber), Livestream-Plattform/Verantwortung. Kunden können nicht einordnen, was sie anfragen.
- **Vorschlag:** kurze Übersicht „Was wir für Konferenzen anbieten“: Highlight-Film · komplette Aufzeichnung (ein Saal) · einzelne Vorträge · mehrere parallele Säle · mehrtägig · Livestream – jeweils mit „Paket“ oder „Angebot“ (nach BD-12).

### C-015 · P3 · BD: nein
- **Ort:** `pages.py` Z. 308 (Medizin-Gipfel), EN Z. 214, ES entsprechend
- **Ist:** „Weitere Konferenzfilme von uns“
- **Problem:** Steht vor dem einzigen Film; es gibt keinen „ersten“ Film zum Projekt („Weitere“ ohne Bezug).
- **Vorschlag:** DE „Konferenzfilme aus anderen Projekten“ · EN „Conference videos from other projects“ · ES „Vídeos de congresos de otros proyectos“.

---

## C. 48-Stunden-Zusage, Lieferzeiten, Eventdauer vs. Drehzeit

### C-020 · P1 · BD: ja (BD-14)
- **Ort / Ist:**
  - `content.py` Z. 46 `kicker` (Startseite, sichtbar): „In 48 Stunden zum Eventfilm!“ · EN Z. 101 „Your event film in 48 hours!“ · ES `i18n.py` Z. 30 „¡Su vídeo del evento en 48 horas!“
  - `LOOK[*]["why"][0]` Überschrift: „Geliefert in 48 Stunden“ · „Delivered within 48 hours“ · „Entrega en 48 horas“
  - `content.py` Z. 252 Blogtitel „Eventfilm in 48 Stunden: So läuft die Zusammenarbeit ab“; Z. 262 „Nach dem Event: Fotos am Tag danach, Film nach 48 Stunden“; Z. 267 „Videoschnitt nach 48 Stunden“
  - `pages_es.py` Z. 94 Title „montaje en 48 h“, Z. 118 „montaje en 48 h“
- **Problem:** Bestätigt ist nur der **erste Videoschnitt** spätestens 48 h nach dem Event. Diese Stellen versprechen den (fertigen) Film bzw. die gesamte Lieferung in 48 h. Endlieferung nach Korrekturen ist nirgends terminiert (BD-14).
- **Vorschlag:** DE kicker „Erster Schnitt in 48 Stunden.“ · why-Überschrift „Erster Schnitt in 48 Stunden“ · Blogtitel „Erster Eventfilm-Schnitt in 48 Stunden: So läuft die Zusammenarbeit ab“ · Blog-H2 „Nach dem Event: Fotos am Tag nach dem Event, erster Schnitt nach spätestens 48 Stunden“ · EN „First cut within 48 hours.“ · ES „Primer montaje en 48 horas.“ / Title „primer montaje en 48 h“.

### C-021 · P1 · BD: ja (BD-13)
- **Ort:** `pages.py` Z. 775 (desc Videograf) und Z. 782 (Intro); `pages_extra_loc.py` Z. 146 / `pages.py` Z. 864 (Interviewfilm)
- **Ist:** „Wir filmen Konferenzen, Firmenevents, Interviews und Imagefilme – zu festen Preisen, mit erstem Schnitt nach 48 Stunden …“ · „Interviewfilm: … glaubwürdig und schnell produziert.“ / EN „credible and quickly produced“ / ES „creíble y rápido de producir“
- **Problem:** Imagefilme/Interviews werden laut Imagefilm-Seite und FAQ **individuell** kalkuliert; Festpreis und 48 h sind dafür nicht bestätigt.
- **Vorschlag DE:** „Wir filmen Konferenzen und Firmenevents zu festen Paketpreisen mit erstem Schnitt spätestens 48 Stunden nach dem Event. Interviews und Imagefilme kalkulieren wir individuell.“ · Interviewfilm: „… glaubwürdig und mit überschaubarem Aufwand produziert.“ (EN „… credible and efficient to produce.“ / ES „… creíble y con un esfuerzo de producción razonable.“)

### C-022 · P1 · BD: ja (BD-13, BD-18)
- **Ort:** `pages.py` Z. 172 („Auf Wunsch sogar am selben Tag.“), Z. 181, Z. 709 (`F_SCHNELL`: „Wenn es eilt, ist auch ein Film am selben Tag möglich.“); `faq.py` Z. 121; `pages.py` Z. 534; EN/ES entsprechend (`pages_extra_loc.py` Z. 39/52)
- **Problem:** Same-Day-Film wird als Option zugesagt, ohne Preis, Voraussetzungen oder Paketbezug. Kunden könnten ihn als Teil des Festpreises verstehen.
- **Vorschlag DE (vorläufig):** „Brauchen Sie den Film noch am selben Tag? Das ist nach Absprache möglich; Aufwand und Preis nennen wir Ihnen vorab im Angebot. Sagen Sie es bitte schon bei der Anfrage.“ · EN „Need the video on the same day? That is possible by arrangement; we will state effort and price in your quote in advance. Please tell us when you get in touch.“ · ES „¿Necesita el vídeo el mismo día? Es posible previo acuerdo; le indicamos antes el esfuerzo y el precio en el presupuesto. Indíquelo ya en su consulta.“

### C-023 · P2 · BD: nein
- **Ort (Auswahl):** `content.py` Z. 57 „maximal 48 Stunden nach dem Event“, Z. 255 „nach höchstens 48 Stunden“, Z. 263 „innerhalb von 48 Stunden“; `pages.py` Z. 170 „innerhalb von 48 Stunden“, Z. 172 „Erster Schnitt nach 48 Stunden“, Z. 176 „3. Erster Schnitt nach 48 Stunden“, Z. 486 „in 48 Stunden“, Z. 893 „nach 48 Stunden“; `i18n.py` Z. 16 „in 48 Stunden“; ES „a las 48 horas“ (`pages_es.py` Z. 99/103/128) vs. „en 48 horas“ vs. „en un máximo de 48 horas“ vs. „en un plazo de 48 horas“
- **Problem:** Fünf Varianten. „Nach 48 Stunden“ / ES „a las 48 horas“ heißt wörtlich „erst nach Ablauf von 48 h“ – das Gegenteil von „spätestens“. Bezugspunkt (Buchung? Event?) fehlt oft.
- **Vorschlag (Standardformel überall):** DE „erster Videoschnitt spätestens 48 Stunden nach dem Event“ · EN „first video cut no later than 48 hours after the event“ · ES „primer montaje del vídeo como máximo 48 horas después del evento“. Kurzform (Kennzahl/Randspalte): „Erster Schnitt in max. 48 h“ / „First cut within 48 h“ / „Primer montaje en máx. 48 h“.

### C-024 · P1 · BD: ja (BD-05, BD-19)
- **Ort:** `content.py` Z. 60 („uns interessiert lediglich die Eventdauer“), Z. 72 („Entscheidend ist nur die Dauer Ihres Events.“), Pakete Z. 76/79/82 („2 Std. Dreh“ …); `LOOK[*]["side_points"]`/`why[1]` („Festpreis nach Eventdauer“); `faq.py` Z. 20 („entscheidend ist nur die Dauer Ihres Events: 2 Stunden Dreh für 890 €“); `pages.py` Z. 840 („Entscheidend ist nur, wie lange wir vor Ort sein sollen.“), Z. 646 („Drehzeit“); EN/ES analog
- **Problem:** Drei verschiedene Bezugsgrößen: Eventdauer, Drehzeit, Anwesenheit vor Ort. Ein 5-stündiges Event, bei dem 4 h gedreht werden, oder Aufbau vor Programmbeginn („Wir sind vor den Gästen da“) – zählt das? Überstunden sind nicht geregelt.
- **Vorschlag DE (vorläufig):** „Der Preis richtet sich nach der Drehzeit vor Ort: 2, 4 oder 8 Stunden. [BD-19: Auf- und Abbau sind (nicht) enthalten.] [BD-05: Dauert das Event länger, …]“ – „Festpreis nach Eventdauer“ ersetzen durch „Festpreis nach Drehzeit“ · EN „Fixed price by filming time“ / „The price depends on the filming time on site: 2, 4 or 8 hours.“ · ES „Precio fijo según el tiempo de rodaje“ / „El precio depende del tiempo de rodaje en el lugar: 2, 4 u 8 horas.“

### C-025 · P2 · BD: ja (BD-14)
- **Ort:** `pages.py` Z. 176 („dann die finalen Formate“), Z. 206 („danach die finalen Formate“), Z. 277 („finale Formate“); EN/ES analog
- **Problem:** Keine Angabe, wann nach der letzten Korrekturrunde final geliefert wird und in welcher Form (Download-Link, Dauer der Bereitstellung).
- **Vorschlag:** nach BD-14 ergänzen, z. B. DE „Die finalen Dateien erhalten Sie [BD-14: innerhalb von … nach Ihrer Freigabe] als Download-Link.“

### C-026 · P2 · BD: nein
- **Ort:** `faq.py` Z. 119–125 (lieferzeit) vs. `pages.py` Z. 500 (Eventtag)
- **Ist:** FAQ „Die Fotos bekommen Sie spätestens am Tag nach dem Event“ (ohne „falls gebucht“) — Eventtag-Seite „– falls gebucht –“
- **Problem:** Leser könnten annehmen, Fotos gehören immer dazu.
- **Vorschlag DE:** „Gebuchte Fotos bekommen Sie spätestens am Tag nach dem Event, den ersten Videoschnitt spätestens 48 Stunden nach dem Event.“ · EN „Booked photos arrive by the day after the event at the latest, the first video cut no later than 48 hours after the event.“ · ES „Las fotos contratadas llegan como muy tarde al día siguiente del evento; el primer montaje, como máximo 48 horas después.“

---

## D. Buchung, Vertrag, Zahlung, Storno

### C-030 · P1 · BD: ja (BD-01)
- **Ort / Ist:**
  - `i18n.py` Z. 103 `book_note` DE „Mit dem Absenden fragen Sie das Paket verbindlich an. Ein Auftrag kommt zustande, sobald wir den Termin per E-Mail bestätigen.“ · Z. 139 EN „By sending this form you make a binding booking request. The order is placed once we confirm the date by email.“ · Z. 175 ES „Al enviar el formulario realiza una solicitud de reserva vinculante. El encargo queda cerrado cuando confirmamos la fecha por correo electrónico.“
  - `i18n.py` Z. 102/138/174 `book_send`: „Buchung anfragen“ / „Request booking“ / „Solicitar reserva“
  - `i18n.py` Z. 90/126/162 `book_desc`: „Eventfilm in Frankfurt online buchen … – wir bestätigen per E-Mail.“
  - `i18n.py` Z. 91/127/163 `book_h1`: „Eventfilm-Paket buchen“ / „Book an event video package“ / „Reservar un paquete de vídeo“
- **Problem:** „Verbindlich anfragen“ ist widersprüchlich (Anfrage vs. bindende Willenserklärung); laut `OFFENE_PRUEFSTELLEN.md` (07.12.) vom Inhaber noch zu prüfen. Ohne Storno-/AGB-Verweis (C-033) rechtlich heikel. Vorgabe: bei unverbindlichem Prozess EN „Check availability“.
- **Vorschlag (für den Fall „unverbindlich“, BD-01 offen):** DE Knopf „Verfügbarkeit prüfen“, Hinweis „Ihre Anfrage ist unverbindlich. Wir prüfen den Termin und schicken Ihnen eine Bestätigung mit allen Konditionen. Erst wenn Sie diese annehmen, ist der Auftrag erteilt.“ · EN „Check availability“ / „Your request is non-binding. We check the date and send you a confirmation with all terms. The order is only placed once you accept it.“ · ES „Consultar disponibilidad“ / „Su solicitud no es vinculante. Comprobamos la fecha y le enviamos una confirmación con todas las condiciones. El encargo solo se formaliza cuando usted la acepta.“ Für den Fall „verbindlich“: Texte mit AGB/Storno-Link (BD-20) und Zahlungsbedingungen (BD-22) ergänzen.

### C-031 · P1 · BD: ja (BD-22, BD-01)
- **Ort / Ist:**
  - `i18n.py` Z. 92 `book_intro` „Wir prüfen den Termin und bestätigen Ihnen die Buchung per E-Mail. Zeitgleich kommt eine Rechnung, zahlbar vor dem Event.“ · Z. 128 EN · Z. 164 ES
  - `faq.py` Z. 27/29/31 (buchen, DE/EN/ES) – gleicher Wortlaut, als Top-FAQ auch auf der Startseite
  - `pages.py` Z. 705 `REGELN` „Klare Abrechnung: Mit der Buchungsbestätigung kommt die Rechnung, zahlbar vor dem Event.“ (Eventfilm, Konferenz, Videograf, Rhein-Main); `pages_extra_loc.py` Z. 13/17
  - `pages.py` Z. 712 `F_ZAHLUNG` „Mit der Buchungsbestätigung erhalten Sie die Rechnung. Sie ist vor dem Event zu zahlen.“; `pages_extra_loc.py` Z. 42/55
  - `pages.py` Z. 893 (Rhein-Main-Ablauf) „mit der Buchungsbestätigung kommt die Rechnung.“
- **Problem:** Zahlungsbedingung 100 % Vorkasse ist nicht als bestätigter Fakt gelistet; „vor dem Event“ ist unbestimmt (Frist?). Kollidiert ggf. mit Konferenz-/Individualangeboten.
- **Vorschlag (vorläufig, ohne Festlegung):** DE „Mit der Bestätigung erhalten Sie alle Konditionen, auch die Zahlungsbedingungen [BD-22].“ · EN „With the confirmation you receive all terms, including payment terms [BD-22].“ · ES „Con la confirmación recibe todas las condiciones, incluidas las de pago [BD-22].“

### C-032 · P1 · BD: ja (BD-01)
- **Ort / Ist (alle Buchungs-Formulierungen):** „Paket buchen“ (`content.py` Z. 44, `UI_DE.book_btn`, `UI_DE.cta.event`, Fußzeile `foot_links`); „Buchen“ (`i18n.py` Z. 79, Kopfzeile); „2 Std. buchen“/„4 Std. buchen“/„8 Std. buchen“ (`content.py` Z. 74/77/80); „Paket online buchen“ (`pages.py` Z. 810); Blog `content.py` Z. 233 „buchen können Sie direkt <a>online</a>“, Z. 257 „Ihr Paket buchen Sie direkt online“; `content.py` Z. 45/89 „Unkompliziert Eventfilme buchen.“ (Startseite H1 und Überschrift des **allgemeinen** Kontaktformulars); EN „Book a package“, „Book 2 hours“, „Book your event film.“; ES „Reservar un paquete“, „Reservar 2 horas“, „Reserve su vídeo del evento.“
- **Problem:** Diese Texte suggerieren eine sofortige Buchung, der Prozess ist aber eine Anfrage mit Terminprüfung. Das Kontaktformular (für alle Themen inkl. Livestream/Imagefilm) steht unter „Eventfilme buchen“.
- **Vorschlag (bei unverbindlichem Prozess):** Knöpfe DE „Paket anfragen“ / „2 Std. anfragen“, Kopfzeile „Anfragen“ · EN „Check availability“ / „Check availability – 2 hours“ · ES „Consultar disponibilidad“. Kontaktüberschrift DE „Schreiben Sie uns.“ · EN „Get in touch.“ · ES „Escríbanos.“ (H1 der Startseite kann bleiben, wenn BD-01 = verbindlich.)

### C-033 · P1 · BD: ja (BD-20, BD-21)
- **Ort:** gesamte Website (Buchungsseite, FAQ, `REGELN`)
- **Problem:** Keine Aussage zu Stornierung, Absage durch den Veranstalter, Terminverschiebung oder Ausfall (z. B. Krankheit). Bei „verbindlicher“ Buchung mit Vorkasse fehlt damit eine zentrale Vertragsinformation (siehe auch `OFFENE_PRUEFSTELLEN.md`: „Stornobedingungen sind nicht verlinkt“).
- **Vorschlag:** neue FAQ (Text nach BD-20/21): DE „Was passiert, wenn sich unser Termin verschiebt oder das Event abgesagt wird? – [BD-20/BD-21]“ · EN „What happens if our event is postponed or cancelled?“ · ES „¿Qué ocurre si el evento se aplaza o se cancela?“ + Link im Buchungshinweis.

### C-034 · P2 · BD: ja (BD-24)
- **Ort:** `i18n.py` Z. 104/140/176 (`ok_p`) „Wir melden uns schnell per E-Mail bei Ihnen.“; Z. 110/146/182 (`contact_intro`) „Sie erhalten schnell eine Antwort mit Festpreis.“; `content.py` Z. 92 (`f_done`, ungenutzt)
- **Problem:** „Schnell“ ist eine Zusage ohne Frist. Zudem verspricht `contact_intro` einen **Festpreis** für jede Kontaktanfrage – auch für Livestream, Mehrkamera-Konferenz und Imagefilm, für die es laut Website keinen Festpreis gibt bzw. ein individuelles Angebot.
- **Vorschlag DE:** „Schreiben Sie uns Datum und Art Ihres Events. Sie erhalten [BD-24: innerhalb von …] eine Antwort – bei Event-Paketen mit Festpreis, sonst mit einem individuellen Angebot.“ · EN „Tell us the date and type of your event. You will receive a reply [BD-24: within …] – with a fixed price for event packages, otherwise with an individual quote.“ · ES „Indíquenos la fecha y el tipo de evento. Recibirá una respuesta [BD-24: en …]: con precio fijo para los paquetes de evento y, en otros casos, con un presupuesto individual.“

### C-035 · P2 · BD: nein
- **Ort:** `i18n.py` Z. 97/133/169 (`types` im **Paket**-Buchungsformular)
- **Ist:** „Imagefilm / Recruiting“ / „Corporate / recruiting film“ / „Vídeo corporativo / de captación“
- **Problem:** Imagefilme werden individuell kalkuliert; im Paket-Buchungsformular mit Live-Summe entsteht der Eindruck, ein Imagefilm sei für 890–1.990 € buchbar.
- **Vorschlag:** Option entfernen und unter dem Feld Hinweis: DE „Imagefilm oder Recruitingvideo? Bitte über das <a>Kontaktformular</a> anfragen – diese Filme kalkulieren wir individuell.“ · EN „Corporate or recruiting video? Please use the contact form – we quote these individually.“ · ES „¿Vídeo corporativo o de captación? Escríbanos mediante el formulario de contacto: los presupuestamos de forma individual.“

### C-036 · P2 · BD: ja (BD-05)
- **Ort:** `build.py` `booking()` Felder „Datum des Events“, „Beginn (Uhrzeit)“
- **Problem:** Preis hängt laut Text an der (Event-)Dauer, das Formular fragt aber kein Ende/keine Dauer ab. Paketwahl und tatsächliche Dauer können auseinanderlaufen; Überstunden ungeregelt.
- **Vorschlag:** Feld DE „Ende (Uhrzeit)“ / EN „End time“ / ES „Hora de finalización“ (optional) + Hinweis nach BD-05.

### C-037 · P3 · BD: nein
- **Ort:** `i18n.py` Z. 87 `faq_intro`
- **Ist:** „… – mit kurzen, verbindlichen Antworten.“
- **Problem:** „verbindlich“ hat im Buchungskontext rechtliche Bedeutung; hier ungewollt doppeldeutig (EN „clear“).
- **Vorschlag DE:** „… – mit kurzen, klaren Antworten.“

---

## E. Leistungsseite Eventfotograf (`/eventfotograf-frankfurt/`), Fotoumfang

### C-040 · P1 · BD: ja (BD-10)
- **Ort:** Randspalte `LOOK[*]["side_*"]` (gebaut: „Eventfilm ab 890 €“ / „Erster Schnitt in 48 Stunden“ / „Festpreis nach Eventdauer“), CTA-Box `UI_DE["cta"]["event"]` („Pakete ab 890 € (2 Std.) · erster Schnitt in 48 Stunden · Fotos auf Wunsch.“), Knopf „Paket buchen“; `pages.py` Z. 245 „40 bearbeitete Fotos gibt es zu jedem Videopaket für 400 € zzgl. MwSt.“; `faq.py` Z. 157; `pages.py` Z. 713 (`F_FOTOS`)
- **Sprachen:** DE/EN/ES
- **Problem:** Die Seite heißt „Eventfotograf Frankfurt“, bietet aber **keine buchbare Fotoleistung ohne Video** an; Randspalte und CTA verkaufen einen Eventfilm und sagen „Fotos auf Wunsch“ – auf der Fotografen-Seite widersinnig. Es ist offen, ob reine Fotografie angeboten wird und zu welchem Preis (BD-10).
- **Vorschlag (vorläufig):** Randspalte DE „Eventfotos · 40 bearbeitete Fotos für 400 € zzgl. MwSt. zu jedem Videopaket · Lieferung spätestens am Tag nach dem Event · Nur Fotos? [BD-10: Angebot auf Anfrage]“ · EN „Event photos · 40 edited photos for €400 plus VAT with any video package · delivered by the day after the event · Photos only? [BD-10: quote on request]“ · ES „Fotos de eventos · 40 fotos editadas por 400 € más IVA con cualquier paquete de vídeo · entrega como muy tarde al día siguiente · ¿Solo fotos? [BD-10: presupuesto bajo petición]“. CTA-Satz ohne „erster Schnitt“ und ohne „Fotos auf Wunsch“.

### C-041 · P1 · BD: ja (BD-11)
- **Ort:** `pages.py` Z. 243 („Lieferung: Download-Galerie mit allen Bildern in Web- und Druckqualität.“), Z. 243 („Eventtag: Fotos über den ganzen Programmablauf.“), Z. 716 (`F_MENGE` „40 bearbeitete Fotos sind das Standardpaket. Brauchen Sie mehr, machen wir Ihnen ein gesondertes Angebot.“); EN Z. 163, ES Z. 159; `pages_extra_loc.py` Z. 46/59
- **Problem:** „Alle Bilder“ vs. „40 bearbeitete Fotos“: Ist 40 eine feste Zahl, ein Minimum oder eine Auswahl aus mehr? Werden unbearbeitete Bilder mitgeliefert? „Ganzer Programmablauf“ widerspricht 2-Stunden-Paket. „Standardpaket“ suggeriert ein eigenes Fotopaket.
- **Vorschlag (vorläufig):** DE „Lieferung: [BD-11: 40] bearbeitete Fotos in Web- und Druckqualität als Download-Galerie.“ · „Eventtag: Fotos während der gebuchten Zeit.“ · F_MENGE: „Zum Videopaket gehören [BD-11] bearbeitete Fotos. Brauchen Sie mehr, machen wir Ihnen ein gesondertes Angebot.“ · EN „Delivery: [BD-11: 40] edited photos in web and print quality as a download gallery.“ · ES „Entrega: [BD-11: 40] fotos editadas en calidad web e impresión en una galería de descarga.“

### C-042 · P2 · BD: nein
- **Ort:** Fotografen-Seite: `pages.py` Z. 246 `<h3>Referenzfilme</h3>`; `KUNDEN` Z. 694 „Für wen wir schon gedreht haben“; `F_ENTFERNEN` Z. 710 (in `EXTRA` Z. 733 eingebunden) „Können wir Aufnahmen entfernen lassen? – Ja, in jedem Paket. Sie nehmen den Film ab …“; Galerie (`content.py` Z. 24) Bildtext „Videoproduktion Recruitingfilm für Geiger“; EN/ES gleich (`pages_extra_loc.py` „entfernen“, „Reference films“, „Who we have filmed for“)
- **Problem:** Film-Formulierungen auf der Fotoseite.
- **Vorschlag:** h3 DE „Hinter den Kulissen“ / EN „Behind the scenes“ / ES „Entre bastidores“ · Kundenüberschrift DE „Für wen wir schon gearbeitet haben“ / EN „Who we have worked for“ / ES „Para quién hemos trabajado“ · FAQ DE „Können wir einzelne Fotos entfernen lassen? – Ja. Sie sehen die Auswahl vor der Veröffentlichung und können einzelne Bilder aussortieren lassen.“ (Zusage nach BD-15 prüfen) · Geiger-Motiv in der Foto-Galerie ersetzen oder Bildtext „Eventfotografie: Dreh für Geiger (Behind the Scenes)“.

### C-043 · P2 · BD: ja (BD-06)
- **Ort:** `pages.py` Z. 239 („Kombinierbar: Foto und Video aus einer Hand“), Z. 859 („… ein Team, das sich vor Ort nicht gegenseitig im Weg steht.“); EN/ES `pages_extra_loc.py` Z. 124/133
- **Problem:** Implizit: Foto und Video durch **zwei** Personen. Ob beim Foto-Zusatz eine zusätzliche Person kommt oder dieselbe Person beides macht, ist offen und für Qualität/Erwartung entscheidend.
- **Vorschlag:** nach BD-06 präzisieren; bis dahin DE „Foto und Video aus einer Hand, ein Ansprechpartner.“ ohne Aussage zur Personenzahl.

### C-044 · P2 · BD: nein
- **Ort:** `pages.py` Z. 249 (DE-Seite)
- **Ist:** „„Really great photographs, quick delivery and communication!“ – Karina S. (KI Park e.V.), Google-Bewertung“
- **Problem:** Englisches Zitat auf deutscher Seite ohne Kennzeichnung (ES markiert „traducida del inglés“, DE nicht).
- **Vorschlag DE:** Fußzeile „Karina S. (KI Park e.V.), Google-Bewertung (Original auf Englisch)“ oder Übersetzung „„Wirklich tolle Fotos, schnelle Lieferung und Kommunikation!“ – … (übersetzt aus dem Englischen)“.

### C-045 · P3 · BD: nein
- **Ort:** `pages.py` Z. 715 (`F_BLITZ`), `faq.py` Z. 92 (stoeren), `pages.py` Z. 861
- **Ist:** „Nur im äußersten Notfall in sehr dunklen Räumen“ · „im äußersten Notfall und in extrem dunklen Räumen“ · „setzen Blitz nur im Notfall ein“
- **Problem:** Drei Formulierungen derselben Regel.
- **Vorschlag DE (einheitlich):** „Blitz nur im Notfall in sehr dunklen Räumen – stört er, schalten wir ihn sofort aus.“

### C-046 · P2 · BD: ja (BD-16)
- **Ort:** `pages.py` Z. 236/253 („Dürfen wir die Fotos frei nutzen? – Ja, für Ihre eigene Kommunikation inklusive Presse und Social Media.“), EN Z. 155/173, ES Z. 151/169 — siehe C-053
- **Problem/Vorschlag:** siehe C-053 (Nutzungsrechte).

---

## F. Leistungsumfang

### C-050 · P1 · BD: ja (BD-09, BD-18)
- **Ort:** `pages.py` Z. 649 („Zusatzleistungen: Fotos, Interviews, Drohnenaufnahmen, Untertitel, Hochformat-Versionen …“) vs. `content.py` Z. 78 (Halbtag „ein paar Statements“), `pages.py` Z. 174 („Kurze Statements von Gästen, Rednern oder der Geschäftsführung“), Z. 204 („Interviews mit Rednern am Rand der Konferenz“), Z. 646 („Abendevent mit Statements“), Z. 788/841/844 („Zeit für Statements einplanen“); EN/ES analog
- **Problem:** Interviews sind einmal Paketinhalt, einmal kostenpflichtige Zusatzleistung. Unklar: Wie viele Kurzinterviews, wie lang, mit Funkmikrofon?
- **Vorschlag (vorläufig):** Im Kosten-Ratgeber DE „Zusatzleistungen: zum Beispiel weitere Drehstunden, eine zweite Kamera, Untertitel [BD-08/BD-09/BD-18].“ – Interviews erst wieder nennen, wenn BD-09 entschieden. Paketbeschreibung DE „… ein paar kurze Interviews mit Gästen …“ (siehe C-101 zur EN-Terminologie).

### C-051 · P1 · BD: ja (BD-08, BD-18)
- **Ort:** `pages.py` Z. 176 („4. Feinschliff: Korrekturrunden je nach Paket, dann die finalen Formate (auch Hochformat für Social Media).“), Z. 609/628 (FAQ „Bekommen wir auch Hochformat? – Ja, wenn wir es vorher wissen.“), `faq.py` Z. 128 („Hochformat … liefern wir gern, wenn wir es vorher wissen.“), `pages.py` Z. 844, Z. 868 vs. Z. 649 („Hochformat-Versionen für Social Media“ = Zusatzleistung)
- **Problem:** Hochformat ist zugleich inklusive und Zusatzleistung. Anzahl/Art der Formate (16:9, 9:16, 1:1, Untertitel) ist nirgends je Paket festgelegt.
- **Vorschlag (vorläufig):** DE „4. Feinschliff: Korrekturrunden je nach Paket, dann die vereinbarten Formate.“ · FAQ: „Hochformat ist möglich, wenn wir es vorher wissen – ob im Paket enthalten oder als Zusatz, steht in Ihrem Angebot [BD-08].“ · EN „… then the agreed formats.“ / „Vertical video is possible if we know in advance – whether it is included or an extra is stated in your quote [BD-08].“ · ES „… y después los formatos acordados.“ / „El formato vertical es posible si lo sabemos de antemano; si está incluido o es un extra figura en su presupuesto [BD-08].“

### C-052 · P1 · BD: ja (BD-15)
- **Ort:** `pages.py` Z. 703 (`REGELN`: „Sie haben das letzte Wort: Sie nehmen den Film ab und können in jedem Paket einzelne Aufnahmen entfernen lassen.“), Z. 710 (`F_ENTFERNEN` „Ja, in jedem Paket. … nichts, was Sie nicht freigegeben haben, wird veröffentlicht.“), Z. 739 (Imagefilm „Wer sieht den Film …“); `faq.py` Z. 77 („… in jedem Paket, auch im 2-Stunden-Paket. Nichts, was Sie nicht abgenommen haben, gelangt an die Öffentlichkeit.“), Z. 135; `pages_extra_loc.py` Z. 11/15/40/48/53/61 — vs. Kompakt „Keine Korrekturen“ (`content.py` Z. 76)
- **Problem:** „Letztes Wort/Abnahme/Entfernen in jedem Paket“ widerspricht „0 Korrekturrunden“ im Kompakt-Paket, solange nicht definiert ist, was eine Korrekturrunde ist und was „Aufnahmen entfernen“ (keine Runde?) umfasst. README (18.12.) bestätigt, dass der Inhaber über die Restaussagen informiert ist – Entscheidung offen.
- **Vorschlag (vorläufig, präzise statt pauschal):** DE „Personen, die nicht gezeigt werden möchten, nehmen wir in jedem Paket heraus. Weitere Änderungswünsche sind im Halbtags- und Ganztagspaket in zwei bzw. drei Korrekturrunden enthalten, im Kompakt-Paket nicht [BD-15].“ · EN „In every package we remove people who do not want to be shown. Further changes are covered by two or three revision rounds in the half-day and full-day packages, not in the compact package [BD-15].“ · ES „En todos los paquetes eliminamos a las personas que no quieran aparecer. Los demás cambios están incluidos en dos o tres rondas de correcciones en los paquetes de medio día y día completo, no en el compacto [BD-15].“ Das Versprechen „Nichts … wird veröffentlicht“ streichen (Veröffentlichung liegt beim Kunden).

### C-053 · P1 · BD: ja (BD-16)
- **Ort:** `content.py` Z. 61 („Auch hinsichtlich der Nutzungsrechte gibt es nichts zu bereden – nutzen Sie es, wie Sie wollen. Gern geschehen!“), Z. 265; `LOOK[*]["why"][1]`; `faq.py` Z. 150 („Social Media, Website, interne Kommunikation oder die Bewerbung der nächsten Veranstaltung sind ohne Aufpreis abgedeckt.“); `pages.py` Z. 236 (Fotos: „für Ihre eigene Kommunikation inklusive Presse und Social Media“); Z. 619/898 (Sponsoren-Report, „Belegbilder für Sponsoren“), Z. 848 (Mediathek/Sponsoren)
- **Problem:** Drei unterschiedliche Reichweiten: unbeschränkt („wie Sie wollen“) – aufgezählte Zwecke – „eigene Kommunikation“. Weitergabe an Sponsoren/Redner/Presse (Dritte), Werbung/Anzeigen, Dauer, Exklusivität und Namensnennung sind ungeklärt. Bestätigt ist nur „Nutzungsrechte inklusive“.
- **Vorschlag (vorläufig, ohne Festlegung des Umfangs):** DE „Die Nutzungsrechte sind im Preis enthalten. Den genauen Umfang – zum Beispiel für Sponsoren, Presse oder Anzeigen – nennen wir in der Bestätigung [BD-16].“ · EN „Usage rights are included in the price. The exact scope – e.g. for sponsors, press or advertising – is set out in the confirmation [BD-16].“ · ES „Los derechos de uso están incluidos en el precio. El alcance exacto (por ejemplo, para patrocinadores, prensa o anuncios) figura en la confirmación [BD-16].“ „Gern geschehen!“ streichen (siehe C-087).

### C-054 · P2 · BD: ja (BD-06)
- **Ort:** `faq.py` Z. 85 (team), `content.py` Z. 58; `pages.py` Z. 643/658 („eine zweite Kamera“ als Zusatz); Z. 199/217 („Für einen Highlight-Film reicht oft eine.“); `HOME_EXTRA` `team_p` („ein eingespieltes Team für Kamera, Ton, Licht, Bildregie und Schnitt“)
- **Problem:** Wie viele Kameraleute/Kameras sind im Paket enthalten? Die Startseite deutet ein mehrköpfiges Team an, der Kosten-Ratgeber nennt die zweite Kamera als Zusatz. Regel „Teamgröße nach Projekt“ ist eingehalten, aber die Paketleistung ist unbestimmt.
- **Vorschlag:** Teamgröße offen lassen (Regel), aber in den Paketen nach BD-06 festhalten: DE „[BD-06: 1 Kamera] inklusive, weitere Kameras auf Anfrage.“

### C-055 · P2 · BD: ja (BD-07)
- **Ort:** `faq.py` Z. 128 („zwischen 60 Sekunden und gut zwei Minuten“); `pages.py` Z. 613 („60 Sekunden bis gut 2 Minuten“); Z. 850 („fasst die Konferenz in zwei bis drei Minuten zusammen“); `content.py` Z. 75 („Kurzer Event-Clip“); EN/ES analog
- **Problem:** Widersprüchliche Länge (bis gut 2 min vs. 2–3 min); je Paket keine Angabe.
- **Vorschlag:** einheitlich nach BD-07, bis dahin DE „meist ein bis drei Minuten, je nach Event“ / EN „usually one to three minutes, depending on the event“ / ES „normalmente de uno a tres minutos, según el evento“.

### C-056 · P2 · BD: ja (BD-19)
- **Ort:** `pages.py` Z. 176 („Wir sind vor den Gästen da“), Z. 206 („Aufbau vor Programmbeginn“), Z. 493, Z. 582 („Am Vortag / Morgen: Aufbau, Testbild, Tonprobe“)
- **Problem:** Ob Auf-/Abbau in die 2/4/8 Stunden zählt, ist offen (siehe C-024).
- **Vorschlag:** nach BD-19 einen Satz ergänzen, z. B. DE „Aufbauzeit [ist/ist nicht] in der gebuchten Drehzeit enthalten.“

### C-057 · P2 · BD: ja (BD-05)
- **Ort:** `faq.py` Z. 47–52 (mehrtaegig), `pages.py` Z. 643/658/660
- **Ist:** „Unser Event dauert mehrere Tage oder länger als 8 Stunden. … individuelles Angebot.“ · „weitere Drehstunden“
- **Problem:** Was passiert, wenn ein 2- oder 4-Stunden-Event am Tag selbst länger dauert? Keine Aussage zu Überstunden.
- **Vorschlag:** neue FAQ nach BD-05: DE „Was passiert, wenn unser Event länger dauert als gebucht?“ / EN „What if our event runs longer than booked?“ / ES „¿Qué ocurre si el evento dura más de lo contratado?“

### C-058 · P2 · BD: ja (BD-17)
- **Ort:** gesamte Website (laut `OFFENE_PRUEFSTELLEN.md` bewusst weggelassen: „Rohdaten“)
- **Problem:** Häufige Kundenfrage (Rohmaterial/Archiv/Aufbewahrung) ohne Antwort; Konferenz-Komplettaufzeichnung legt Rohmaterial nahe.
- **Vorschlag:** FAQ nach BD-17: DE „Bekommen wir auch das Rohmaterial?“ / EN „Do we also get the raw footage?“ / ES „¿Recibimos también el material en bruto?“

### C-059 · P2 · BD: ja (BD-18, BD-10)
- **Ort:** `pages.py` Z. 273 (Imagefilm: „Mehr als ein Film: Aus einem Drehtag entstehen der Hauptfilm sowie kurze Clips und Fotos für Social Media und Stellenanzeigen.“), EN Z. 186, ES Z. 182
- **Problem:** Klingt nach Leistungsumfang inklusive Clips und Fotos.
- **Vorschlag DE:** „Mehr als ein Film: Aus einem Drehtag können neben dem Hauptfilm auch kurze Clips und Fotos entstehen – was Sie brauchen, legen wir im Angebot fest.“ · EN „More than one video: besides the main video, one shooting day can also produce short clips and photos – we define what you need in the quote.“ · ES „Más que un vídeo: además del vídeo principal, un día de rodaje puede dar clips cortos y fotos; lo que necesite lo fijamos en el presupuesto.“

---

## G. Region, Adresse, Reisekosten, Sprachen (`/videograf-frankfurt/`, `/eventfilm-rhein-main/`)

### C-060 · P1 · BD: ja (BD-02)
- **Ort:** `pages.py` Z. 698 (`REGION` auf Eventfilm, Konferenz, Fotograf, Imagefilm, Videograf) „Wir sitzen in Frankfurt-Sachsenhausen …“; Z. 812 (Rhein-Main) „Von unserem Standort in Frankfurt-Sachsenhausen …“; `pages_extra_loc.py` Z. 21 „We are based in Frankfurt-Sachsenhausen“, Z. 24 „Tenemos nuestra base en Fráncfort-Sachsenhausen“
- **Problem:** Feste Regel: überall Büroadresse Platz der Einheit 2, 60327 Frankfurt (Stadtteil Gallus, nicht Sachsenhausen). Sachsenhausen ist der Stadtteil der **Privatadresse** (Seehofstr. 35, 60594), die nur in Impressum/Datenschutz stehen darf. Widerspruch zu Fußzeile und JSON-LD.
- **Vorschlag DE:** „Unser Büro liegt am Platz der Einheit in Frankfurt, wir drehen in der ganzen Stadt – …“ / Rhein-Main: „Von Frankfurt aus sind wir schnell im ganzen Rhein-Main-Gebiet …“ · EN „Our office is at Platz der Einheit in Frankfurt, and we film all over the city – …“ · ES „Nuestra oficina está en la Platz der Einheit de Fráncfort y rodamos en toda la ciudad: …“ (endgültig nach BD-02).

### C-061 · P1 · BD: ja (BD-23)
- **Ort:** `pages.py` Z. 895 (Rhein-Main „… und auf Wunsch Interviews auf Englisch oder Spanisch für internationale Gäste.“); `build.py` `BIZ["knowsLanguage"] = ["de", "en", "es"]` (JSON-LD jeder Seite)
- **Problem:** Bestätigte Arbeitssprachen: Deutsch und Englisch (README 18.12.: „nicht mehr Spanisch“). Spanisch-Zusage und strukturierte Daten widersprechen.
- **Vorschlag DE:** „… und auf Wunsch Interviews auf Englisch für internationale Gäste.“ · JSON-LD `knowsLanguage: ["de", "en"]`.

### C-062 · P1 · BD: ja (BD-23)
- **Ort:** `pages.py` Z. 854 („Wir arbeiten auf Deutsch und Englisch und führen Interviews mit Rednern direkt in ihrer Sprache.“), `pages_extra_loc.py` Z. 104/113; `pages.py` Z. 711 (`F_SPRACHE` „auch Interviews mit internationalen Gästen und Rednern“), Z. 706 (`REGELN` „Zwei Sprachen“)
- **Problem:** „In ihrer Sprache“ verspricht jede Sprache. Unklar zudem: Sprache von Untertiteln, Bauchbinden, Kommunikation – und dass die Website auf Spanisch existiert, die Zusammenarbeit aber nicht (ES-Besucher werden nicht informiert).
- **Vorschlag DE:** „… und führen Interviews mit Rednern auf Deutsch oder Englisch.“ · EN „… and interview speakers in German or English.“ · ES „… y entrevistamos a los ponentes en alemán o inglés.“ Zusätzlich auf ES-Seiten (z. B. `F["es"]["sprache"]`): „Trabajamos en alemán e inglés; esta web está disponible en español para su comodidad.“ (Untertitel-Sprachen nach BD-23.)

### C-063 · P1 · BD: ja (BD-03, BD-04)
- **Ort:** `faq.py` Z. 55 („Unsere Pakete sind für Events in Frankfurt und im Rhein-Main-Gebiet kalkuliert. Für Einsätze außerhalb der Region erhalten Sie vorab ein Angebot …“) vs. `pages.py` Z. 819 (Rhein-Main: „Für Events außerhalb Frankfurts erhalten Sie vorab ein Festpreis-Angebot.“) vs. Z. 812 („… mit denselben festen Paketen …“) vs. Z. 714 (`F_REGION` „Ja, im ganzen Rhein-Main-Gebiet …“) vs. Z. 815 („Auch darüber hinaus … Mannheim“)
- **Problem:** Gilt der Paketpreis in ganz Rhein-Main (FAQ, Intro) oder nur in Frankfurt (Abschnitt „Pakete“: außerhalb Frankfurts Angebot)? Reisekosten nirgends geregelt; „Rhein-Main“ ist nicht abgegrenzt (Taunus? Aschaffenburg?).
- **Vorschlag (vorläufig, eine Aussage überall):** DE „Die Paketpreise gelten für [BD-03: Gebiet]. Für Events außerhalb nennen wir Ihnen [BD-04: Anfahrtskosten] vorab im Angebot.“ · EN „Package prices apply within [BD-03: area]. For events outside it, we state [BD-04: travel costs] in your quote in advance.“ · ES „Los precios de los paquetes se aplican en [BD-03: zona]. Para eventos fuera de ella, le indicamos antes [BD-04: los gastos de desplazamiento] en el presupuesto.“

### C-064 · P2 · BD: nein
- **Ort:** `pages.py` Z. 784 (Videograf)
- **Ist:** „Ein einzelner Videograf ist flexibel und günstig, eine große Filmproduktion bringt Planung und Sicherheit. Mayorov Media verbindet beides …“
- **Problem:** Pauschale Aussage über Mitbewerber (impliziert: Einzel-Videografen ohne Planung/Sicherheit). Zudem „ein eingespieltes Team“ vs. Regel „Teamgröße nach Projekt“ – unkritisch, aber zusammen mit „Videograf“ (Singular) widersprüchlich.
- **Vorschlag DE:** „Videograf oder Filmproduktion? Bei uns müssen Sie sich nicht entscheiden: Wir stellen das Team passend zu Ihrem Projekt zusammen und arbeiten mit festen Paketpreisen statt langer Angebotsschleifen. Sie haben einen Ansprechpartner von der Anfrage bis zur Lieferung.“

### C-065 · P2 · BD: nein
- **Ort:** Videograf- und Rhein-Main-Seite (`de_only: True`), `README.md` „Weiterhin nur auf Deutsch (gewollt)“
- **Problem:** Gewollt, aber: Auf EN/ES-Seiten verlinkt `REGION` nicht auf eine Rhein-Main-Seite – in Ordnung; allerdings erwähnt der DE-Text „Mehr dazu: Eventfilm im Rhein-Main-Gebiet“ nur auf DE. Kein Fehler, nur Hinweis: Rhein-Main-Regeln (C-063) müssen auch in EN/ES-FAQ `region` identisch stehen.
- **Vorschlag:** nach Entscheidung C-063 alle drei Sprachen synchronisieren.

### C-066 · P3 · BD: nein
- **Ort:** `pages.py` Z. 895
- **Ist:** „Viele Eventlocations im Rhein-Main-Gebiet sind von Frankfurt aus meist in weniger als einer Stunde erreichbar.“
- **Problem:** Doppelte Einschränkung („Viele … meist“).
- **Vorschlag DE:** „Die meisten Eventlocations im Rhein-Main-Gebiet erreichen wir von Frankfurt aus in weniger als einer Stunde.“

---

## H. Imagefilm, Erstgespräch, Kontaktflächen

### C-067 · P2 · BD: nein
- **Ort:** `UI_DE["cta"]["firma"]` („Erstgespräch vereinbaren“ → `#kontakt` der Startseite), Randspalte `side_h_firma` („Ihr Projekt besprechen“); `pages_en.py` Z. 51 „Arrange a first call“; `pages_es.py` Z. 47 „Concertar una primera llamada“; Seiten mit `cta: firma` (Imagefilm, Klinik, Geiger, Mainufer, Interview-Ratgeber)
- **Problem:** „Erstgespräch vereinbaren“ verspricht eine Terminbuchung, führt aber nur zum allgemeinen Kontaktformular auf der Startseite (Seitenwechsel). Gleichzeitig Randspalte + CTA-Box + Telefonknopf = doppelte/dreifache Kontaktflächen mit unterschiedlichen Beschriftungen.
- **Vorschlag:** eine Bezeichnung: DE „Projekt anfragen“ / EN „Tell us about your project“ / ES „Cuéntenos su proyecto“; in Randspalte und CTA-Box identisch; Ziel möglichst Kontaktformular auf derselben Seite oder vorausgewähltes Thema „Imagefilm / Recruitingvideo“.

### C-068 · P2 · BD: nein
- **Ort:** `pages.py` Z. 549/563–564 (Interview-Ratgeber FAQ: „Beim Halbtags- und Ganztagspaket sind zwei bzw. drei Korrekturrunden enthalten, beim Kompakt-Paket keine.“), EN Z. 408/423, ES entsprechend; `content.py` Z. 213 (Blog Interview-Licht: „Die Pakete mit festen Preisen finden Sie auf der Startseite.“)
- **Problem:** Event-Paketlogik wird auf Interview-/Imagefilme übertragen, die laut Imagefilm-Seite individuell kalkuliert werden.
- **Vorschlag DE:** „Ja. Sie erhalten einen ersten Schnitt und können Änderungen wünschen. Wie viele Korrekturrunden enthalten sind, steht in Ihrem Angebot.“ · EN „Yes. You receive a first cut and can request changes. The number of revision rounds included is stated in your quote.“ · ES „Sí. Recibe un primer montaje y puede pedir cambios. El número de rondas de correcciones incluidas figura en su presupuesto.“ Blog-Satz: „Imagefilme kalkulieren wir individuell – <a>schreiben Sie uns</a>.“

### C-069 · P3 · BD: nein
- **Ort:** `pages.py` Z. 698–701 (`REGION` auf Imagefilm-Seite)
- **Ist:** „… drehen in der ganzen Stadt – im Kongresssaal, in der Firmenzentrale, in Eventlocations wie dem Spark oder der Gaia Lounge …“
- **Problem:** Event-orientierter Text auf der Imagefilm-Seite; „Eventfilm im Rhein-Main-Gebiet“-Link ebenfalls.
- **Vorschlag:** für Imagefilm eigene Variante: DE „Wir drehen bei Ihnen im Unternehmen – in Frankfurt, im Rhein-Main-Gebiet und nach Absprache auch darüber hinaus.“

---

## I. Unbelegte Aussagen, Wettbewerb, Referenzen, Bewertungen

### C-070 · P1 · BD: nein (Inhaber-Nachweis nötig)
- **Ort:** `content.py` Z. 48 (`T.de.lead`, ausgegeben auf `/eventfilm-frankfurt/#arbeitsweise`): „Garantierte Ergebnisse in 48 Stunden. … Auch an Ihrer Location haben wir schon mal gedreht!“; EN Z. 103 „Guaranteed results within 48 hours. … Chances are we have already filmed at your venue!“; ES `i18n.py` Z. 32 „Resultados garantizados en 48 horas. … ¡Es muy probable que ya hayamos grabado en su recinto!“ (im gebauten HTML aller drei Eventfilm-Seiten verifiziert)
- **Problem:** „Garantiert“ ist eine Garantiezusage (rechtlich bindend) und verwechselt erste Schnittfassung mit „Ergebnissen“. „Auch an Ihrer Location …“ ist eine unbelegbare Pauschalbehauptung.
- **Vorschlag:** DE „Erster Videoschnitt spätestens 48 Stunden nach dem Event, Fotos spätestens am Tag danach. Einfach in der Kommunikation, effizient in der Umsetzung, Foto- und Videopakete zu festen Preisen mit transparenten Leistungen. Viele Eventlocations in Frankfurt und Rhein-Main kennen wir bereits aus früheren Produktionen.“ · EN „First video cut no later than 48 hours after the event, photos by the next day. Easy to work with, efficient on site, photo and video packages at fixed prices with clear deliverables. We already know many event venues in Frankfurt and the Rhine-Main area from previous productions.“ · ES „Primer montaje como máximo 48 horas después del evento y fotos al día siguiente. Comunicación sencilla, trabajo eficiente y paquetes de foto y vídeo con precio fijo y prestaciones claras. Ya conocemos muchos espacios para eventos de Fráncfort y la región Rin-Meno de producciones anteriores.“ (Hinweis zur Zeitangabe-Regel: „spätestens am Tag nach dem Event“.)

### C-071 · P1 · BD: nein (Inhaber-Nachweis nötig)
- **Ort:** `HOME_EXTRA[*]["stats"]` („10 Jahre Erfahrung“, „400+ Events begleitet“); `content.py` Z. 51/106, `i18n.py` Z. 35 (`track_big`); `faq.py` Z. 179/181/183 („Zehn Jahre und mehr als 400 Events.“)
- **Problem:** Nicht in den bestätigten Fakten; `OFFENE_PRUEFSTELLEN.md` führt „Autorenkasten: seit wie vielen Jahren“ ausdrücklich als offen. Werbliche Zahlenangaben müssen belegbar sein (Irreführung).
- **Vorschlag:** bis zur Bestätigung durch belegte Fakten ersetzen, z. B. DE Kennzahlen „48 h bis zum ersten Schnitt · 5,0 ★ bei Google · TV-Beitrag für den hr“; FAQ: „Wir begleiten seit [Jahr, nach Bestätigung] Konferenzen und Firmenevents …“.

### C-072 · P1 · BD: nein (Inhaber-Nachweis nötig)
- **Ort:** `content.py` Z. 52 (`track_p`), EN Z. 107, ES `i18n.py` Z. 36; `faq.py` Z. 179–183
- **Ist:** „Offiziell gelisteter Dienstleister der Messe Frankfurt. Zu unseren Kunden zählen Commerzbank, Fresenius, Lufthansa, Webex, Worldbank, GIZ. Trailer für Ausstellungen des Museums für Kommunikation laufen im Kino. Wir sind Zulieferer für TV.“
- **Problem:** (a) „Offiziell gelistet“ ist nicht belegt und berührt die Markentrennung zu ExpoMedia (README: „Mayorov Media bleibt getrennt von ExpoMedia“) – bitte Inhaber bestätigen, dass die Listung auf Mayorov Media lautet. (b) „laufen im Kino“ ist in `UEBERGABE_…` nicht belegt (dort: Filmschnitt/Trailer für die Ausstellung). (c) „Worldbank“ steht nur hier, nicht im Logo-Band und nicht in der FAQ-Kundenliste. (d) „Zulieferer für TV“ ist breiter als der Beleg (Co-Autor einer hr-Folge).
- **Vorschlag DE (nur Belegtes):** „Zu unseren Kunden zählen Commerzbank, Fresenius, Lufthansa, Webex und GIZ. Für das Museum für Kommunikation Frankfurt haben wir Ausstellungstrailer geschnitten, für den Hessischen Rundfunk an der Doku-Reihe „Mittendrin – Flughafen Frankfurt“ mitgearbeitet.“ (Messe-Frankfurt-Satz und Worldbank erst nach Bestätigung.) EN/ES analog.

### C-073 · P2 · BD: nein (Inhaber-Bestätigung)
- **Ort:** `content.py` Z. 59 („Wir kennen fast jede Eventlocation der Region“), `LOOK[*]["why"][2]` („In fast jeder Eventlocation der Region haben wir bereits produziert.“), `pages.py` Z. 172, `faq.py` Z. 70, `content.py` Z. 259 (Blog); EN/ES analog
- **Problem:** Unbelegte Superlativ-Aussage, mehrfach wiederholt (auf der Eventfilm-Seite zweimal). Folgeversprechen „keine Vorab-Besichtigung“ ist ok, sofern bestätigt.
- **Vorschlag DE:** „Viele Eventlocations in Frankfurt und Rhein-Main kennen wir aus früheren Produktionen. Eine Vorab-Besichtigung ist deshalb meist nicht nötig.“ · EN „We know many event venues in Frankfurt and the Rhine-Main area from previous productions, so a site visit is usually not necessary.“ · ES „Conocemos muchos espacios para eventos de Fráncfort y la región Rin-Meno de producciones anteriores, por lo que normalmente no hace falta una visita previa.“

### C-074 · P2 · BD: nein
- **Ort:** `faq.py` Z. 41/43/45 (kurzfristig)
- **Ist:** „Ist der Termin noch frei, kommen wir.“ · „If the date is still free, we will be there.“ · „Si la fecha sigue libre, vamos.“
- **Problem:** Unbedingte Zusage (auch bei Nacht/anderem Ort/Projektart).
- **Vorschlag DE:** „Fragen Sie auch kurzfristig an – ist der Termin noch frei, machen wir es möglich, wenn es irgend geht.“ · EN „Do get in touch at short notice – if the date is still free, we will do our best to make it work.“ · ES „Consúltenos también con poca antelación: si la fecha sigue libre, haremos lo posible.“

### C-075 · P2 · BD: nein
- **Ort:** `content.py` Z. 66 („kostenlose Werbung und Branding für Ihr Unternehmen“), `pages.py` Z. 848 („kostenlose Reichweite für Ihre Konferenz“), EN/ES analog
- **Problem:** Werbliche Übertreibung („kostenlos“), die neben bezahlter Leistung schief wirkt.
- **Vorschlag DE:** „zusätzliche Reichweite für Ihr Unternehmen“ / EN „extra reach for your company“ / ES „alcance adicional para su empresa“.

### C-076 · P2 · BD: nein
- **Ort:** `build.py` `REV_PICK` (DE-Startseite zeigt Bewertung #7 „Amy Williams“ auf Englisch), `REV_PICK_EN` (ES-Startseite zeigt drei englische Bewertungen: #7, #21, #13)
- **Problem:** Bewertungen in anderer Sprache ohne Kennzeichnung (EN-Unterseiten kennzeichnen „translated from German“, ES-Unterseiten „traducida del …“ – die Startseiten nicht).
- **Vorschlag:** unter englischen Bewertungen DE „(Original auf Englisch)“ / ES „(original en inglés)“.

### C-077 · P3 · BD: nein
- **Ort:** `content.py` Z. 84 („5,0 aus 15 Bewertungen bei Google“) vs. `reviews.json` (26 Einträge, darunter Firmen wie „Ortner Reinraumtechnik GmbH“, „Gruppo FT Investment Spa“, IMEX-Stand)
- **Problem:** Hinweis, kein Textfehler: Die gezeigten Bewertungen stammen nicht nachweislich aus dem verlinkten 15er-Profil (laut `UEBERGABE_…` vermutlich ExpoMedia-Profil; Inhaber hat am 08.12. „bleibt wie es ist“ entschieden). Bei Beanstandung droht der Vorwurf, fremde Bewertungen als eigene darzustellen.
- **Vorschlag:** Quelle je Bewertung kennzeichnen oder nur Bewertungen des verlinkten Profils zeigen (Inhaber-Entscheidung, kein BD-Punkt).

### C-078 · P3 · BD: nein
- **Ort:** `faq.py` Z. 181/183 (erfahrung EN/ES)
- **Problem:** EN/ES lassen den DEACK-Satz der DE-Fassung weg („… und Dozent für Bewegtbild an der Deutschen Akademie für Change & Kommunikation“). Fehlende Übersetzung.
- **Vorschlag EN:** „… He also teaches moving image at the German Academy for Change & Communication (DEACK).“ · ES „… Además, es docente de imagen en movimiento en la Academia Alemana de Cambio y Comunicación (DEACK).“

### C-079 · P3 · BD: nein
- **Ort:** `faq.py` EN/ES aller Antworten mit DE-Link (kosten Z. 20, einwilligung Z. 77, team Z. 85, stoeren Z. 92, vortraege Z. 99, sensibel Z. 113, lieferzeit Z. 121, fotos Z. 157, imagefilm Z. 165)
- **Problem:** EN/ES-Antworten haben keine Links auf die (vorhandenen) übersetzten Seiten – schwächere Führung und Inkonsistenz.
- **Vorschlag:** Links mit `{{P:…}}`-Logik auch in EN/ES ergänzen.

---

## J. Feste Regeln, Stil DE, Überschriften, Dopplungen

### C-080 · P1 · BD: nein
- **Ort:** `content.py` Z. 260 (Blog „Eventfilm in 48 Stunden …“)
- **Ist:** „<h2>3. Am Eventtag: kleines Team, kompaktes Equipment</h2>“
- **Problem:** Verstößt gegen die feste Regel (README 17.12.2026): „nirgends mehr „kleines Team““. Der Absatz darunter ist bereits korrigiert, die Überschrift nicht.
- **Vorschlag DE:** „3. Am Eventtag: das passende Team, kompaktes Equipment“.

### C-081 · P2 · BD: nein
- **Ort:** `content.py` Z. 262 („4. Nach dem Event: Fotos am Tag danach, Film nach 48 Stunden“)
- **Problem:** Verstößt gegen Regel „nie ‚am Tag danach‘ ohne Bezug“ (README 18.12.) und gegen C-020/C-023.
- **Vorschlag DE:** „4. Nach dem Event: Fotos am Tag nach dem Event, erster Schnitt nach spätestens 48 Stunden“.

### C-082 · P3 · BD: nein
- **Ort:** `content.py` Z. 220 („mit langer Brennweite“), Z. 227 („eher kurze Brennweite“); `pages.py` Z. 584 („Fester Platz für die Totale“)
- **Problem:** Regel „keine Fachwörter, die Kunden nicht kennen („Totale“, „lange Brennweite“ sind ersetzt)“ – hier noch vorhanden.
- **Vorschlag DE:** „mit dem Zoom nah an den Redner heran“ · „eher weitwinklig“ → besser „mit weitem Bildausschnitt“ · „Fester Platz für die Kamera, die den ganzen Saal zeigt“.

### C-083 · P3 · BD: nein
- **Ort:** DE-Überschriften/Titel mit Englisch: `content.py` Z. 50 „Unser Track Record“; `pages.py` Z. 508 Title „Same-Day-Edit: …“, Z. 369 kicker „Recruiting & Employer Branding“, Z. 612/614 H2 „Highlight-Film“, „Speaker-Clips“; `BTS_CLIP["de"]` „Behind the Scenes: …“; FILME-Titel „Behind the Scenes: …“, „How we work: …“, „Eventfilm-Showreel“; Blog-Titel Z. 235 „How we work: Vier Handgriffe …“; Hashtags `TAGS` „#BehindTheScenes“, „#SameDayEdit“, „#EmployerBranding“
- **Problem:** Sprachmix in Überschriften deutscher Seiten.
- **Vorschlag DE:** „Unsere Erfahrung“ · „Schnitt am selben Tag: Eventfilm noch am Eventtag“ · „Recruiting & Arbeitgebermarke“ · „Hinter den Kulissen: …“ · „So arbeiten wir: Vier Handgriffe aus unserer Postproduktion“ · „Highlight-Film“/„Speaker-Clips“ können als eingeführte Begriffe bleiben, bei erster Nennung erklären („Kurzclips der Redner“).

### C-084 · P3 · BD: nein
- **Ort:** `content.py` Z. 66–67 (value_points, ausgegeben auf der Eventfilm-Seite): „die coolen Momente“, „Social-Media-Algorithmus-Boost“, „auf Social Media zu pushen“; Z. 66 Satz ohne Prädikat („Mit Fotos und Videos die coolen Momente … festhalten und sie später mit anderen teilen.“)
- **Problem:** Umgangssprachliche Anglizismen, unvollständiger Satz – passt nicht zu „Gutes Handwerk“-Tonalität.
- **Vorschlag DE:** „Mit Fotos und Videos halten Sie die besten Momente Ihrer Veranstaltung fest und können sie später teilen.“ · „Mehr Sichtbarkeit in sozialen Netzwerken: Fotos und Videos eignen sich ideal, um Ihre Veranstaltung bekannt zu machen.“ (Kernaussage-Markierung `<strong>` beibehalten, README-Regel 18.12.)

### C-085 · P3 · BD: nein
- **Ort:** `pages.py` Z. 206 („Checkliste in <a>Ratgeber „…“</a>“), Z. 356 („zeigt die Skizze in <a>Ratgeber „…“</a>“), Z. 497 („Ein Beispiel ist <a>Fallbeispiel „Eventfilm am selben Tag“</a>“), Z. 585 („zeigt die Skizze in <a>Fallbeispiel „…“</a>“), Z. 845/789 („steht im <a>Ratgeber …</a>“ – korrekt)
- **Problem:** Fehlender Artikel/Präposition („im Ratgeber“, „im Fallbeispiel“; „Ein Beispiel ist das Fallbeispiel …“).
- **Vorschlag DE:** „Checkliste im Ratgeber „…““ · „zeigt die Skizze im Ratgeber „…““ · „Ein Beispiel ist das Fallbeispiel „…““ · „zeigt die Skizze im Fallbeispiel „…““.

### C-086 · P2 · BD: nein
- **Ort:** `/eventfilm-frankfurt/` (gebaut): Paketpreise stehen in „Pakete“ (Z. 178), „Welches Paket passt zu Ihrem Event?“ (Z. 841), FAQ `F_PREIS`, Randspalte, CTA-Box, Abschnitt `#arbeitsweise` („Festpreis/Eventdauer“) – sechsmal; „kennen fast jede Eventlocation“ zweimal; 48 h siebenmal; dieselbe Bewertung „Vladimir D.“ auf Eventfilm-, Konferenz- und Videograf-Seite
- **Problem:** Wiederholungen verlängern die Seite und verstärken jede Inkonsistenz.
- **Vorschlag:** Preise einmal ausführlich (Paketabschnitt) + Randspalte; FAQ-Antwort auf Verweis kürzen („Siehe Pakete oben.“); Zitate je Seite unterschiedlich.

### C-087 · P3 · BD: nein
- **Ort:** `content.py` Z. 61 („Gern geschehen!“), EN Z. 116 („You're welcome!“), ES `i18n.py` Z. 45 („¡No hay de qué!“)
- **Problem:** Antwort ohne vorangehenden Dank – wirkt im EN/ES unnatürlich, im DE flapsig.
- **Vorschlag:** ersatzlos streichen (siehe C-053).

### C-088 · P3 · BD: nein
- **Ort:** `pages.py` Z. 172 („Aus Frankfurt: Wir haben kurze Wege …“), Z. 812 („Kein Problem: …“)
- **Problem:** Unbedenklich; nur Hinweis, dass „kurze Wege“ ohne Reisekostenregel (C-063) als „keine Anfahrtskosten“ gelesen werden kann.
- **Vorschlag:** nach BD-04 ggf. „kurze Wege in Frankfurt“.

### C-089 · P3 · BD: nein
- **Ort:** `pages.py` Z. 788 (Videograf: „4 Stunden – 1.490 €: typisches Abendevent mit Statements, 4K, zwei Korrekturrunden“) vs. Z. 788 „2 Stunden – 890 €: kurzer Event-Clip“
- **Problem:** Bei 2 Std. fehlen Full HD und „keine Korrekturen“ – Leistungen der drei Pakete nicht parallel genannt (README-Regel „Leistungen zeilengenau“ gilt für Karten, sinngemäß auch hier).
- **Vorschlag DE:** „2 Stunden – 890 €: kurzer Event-Clip, Full HD, ohne Korrekturrunde“.

### C-090 · P3 · BD: nein (Sammelbefund toter Text)
- **Ort:** im Code vorhanden, aber nicht ausgegeben (geprüft über die Verwendungen in `build.py`): `content.py` `T.de/en` `title`, `desc`, `sub` (durch `HOME_SEO` überschrieben, u. a. „Die smarte Event-Videoproduktion … Ergebnisse in 48 Stunden“, EN „Delivered in 48 Hours“, „10 years, 400+ events“), `service_intro`, `closing_1` („in 48 Stunden geliefert“), `closing_q`, `closing_points`, `closing_2`, `f_done`, `nav_*`; `i18n.py` `ES` `closing_*`, `service_intro`, `sub`
- **Problem:** Enthält mehrere der oben beanstandeten Aussagen; Gefahr, dass sie bei Umbauten wieder sichtbar werden.
- **Vorschlag:** entfernen oder an die korrigierten Formulierungen anpassen.

---

## K. Übersetzung EN

### C-100 · P2 · BD: nein (Terminologie „Event film“ → „Event video“)
- **Ort (Auswahl, sichtbar):** `content.py` Z. 8–14 (`VIDEOS[*].en` „Event film: …“), Z. 100 H1 „Event films in Frankfurt, booked without the hassle.“, Z. 101 kicker, Z. 117 `films_h` „Event films“, Z. 144 `contact_h` „Book your event film.“; `LOOK.en` `side_h` „Event film from €890“, `from`, `watch` „Watch an event film“; `faq.py` Z. 21 „How much does an event film in Frankfurt cost?“; `pages_extra_loc.py` Z. 38 „How much does an event film cost?“, Z. 77 „Tips for a good event film“, Z. 124 „planning an event film anyway“; `i18n.py` Z. 126 `book_desc` „Book your event film“, Z. 136 topics „Event film“; `pages_en.py` Z. 101 „want a film afterwards“, Überschriften „Reference films“, „The film from this project“, „More of our conference films“
- **Vorschlag EN:** „Event video“ bzw. „Event highlight video“: H1 „Event videos in Frankfurt – booked without the hassle.“ · „Event videos“ · „Book your event video.“ · „Event video from €890 plus VAT“ · „Watch an event video“ · „How much does an event video in Frankfurt cost?“ · „Tips for a good event video“ · „Reference videos“ · „The video from this project“ · Kacheltitel „Event video: Gauditours summer party“ usw.

### C-101 · P2 · BD: nein (Terminologie „Statements“)
- **Ort:** `content.py` Z. 133 („a few statements“); `pages_en.py` Z. 105 („Short statements from guests, speakers or management“), Z. 137 („speaker statements“), Z. 461 („speaker statements“), Z. 486 („Evening event with statements and networking“); `pages_extra_loc.py` Z. 75 („a few statements“), Z. 78 („Plan time for statements“)
- **Vorschlag EN:** „a few short interviews“ · „Short interviews with guests, speakers or management“ · „speaker sound bites“ · „Evening event with short interviews and networking“ · „Plan time for short interviews“.

### C-102 · P1 · BD: ja (BD-01) (Terminologie „Request booking“)
- **Ort:** `i18n.py` Z. 138 `book_send` „Request booking“, Z. 139 `book_note` „binding booking request“; `content.py` Z. 99 „Book a package“, Z. 129/132/135 „Book 2 hours“ …; `i18n.py` Z. 115 „Book“
- **Vorschlag EN (bei unverbindlichem Prozess):** „Check availability“ (Knopf), „Check availability – 2 hours“, Kopfzeile „Check availability“; Hinweis siehe C-030.

### C-103 · P2 · BD: nein (Terminologie „key facts“)
- **Ort:** `i18n.py` Z. 128 („enter the key facts“)
- **Vorschlag EN:** „Three steps to your request: choose a package, add photos or not, enter your event details.“

### C-104 · P2 · BD: nein (Slogan)
- **Ort:** `content.py` Z. 104 `lead2` (Startseite-Band, Fußzeile **jeder** EN-Seite): „Solid craftsmanship instead of artistic attitude.“
- **Problem:** Wörtliche Übersetzung, im Englischen negativ/unklar. Vorgabe: „Reliable, professional video production“.
- **Vorschlag EN:** „Reliable, professional video production.“ (DE-Slogan bleibt, vom Inhaber bestätigt.)

### C-105 · P2 · BD: nein (Paketnamen)
- **Ort:** `content.py` Z. 129/132/135 („Compact package“, „Half-day package“, „Full-day package“); `pages_en.py` Z. 486 Tabelle („Compact / Half day / Full day“)
- **Vorschlag EN:** „Compact (2 hours)“, „Half-day coverage (4 hours)“, „Full-day event coverage (8 hours)“ – einheitlich in Karten, Buchung, Tabelle und FAQ.

### C-106 · P3 · BD: nein
- **Ort:** `faq.py` Z. 42 („How late can I get in touch?“)
- **Problem:** Missverständlich (Uhrzeit?).
- **Vorschlag EN:** „How short-notice can we book?“

### C-107 · P3 · BD: nein
- **Ort:** `pages_en.py` Z. 51 (`cta.firma`), `LOOK.en.side_h_firma`
- **Ist:** „Arrange a first call“ / „Discuss your project“ – siehe C-067
- **Vorschlag EN:** „Tell us about your project“ (beide Stellen gleich).

### C-108 · P3 · BD: nein
- **Ort:** `content.py` Z. 110 (`service_intro`, ungenutzt), Z. 127 („Fixed packages for event videography. All that matters is how long your event runs.“), `LOOK.en.side_points` („Fixed price by event length“)
- **Problem:** Siehe C-024 (Bezugsgröße); zudem „videography“ vs. „video“ uneinheitlich.
- **Vorschlag EN:** „Fixed event video packages, priced by filming time.“ / „Fixed price by filming time“.

### C-109 · P3 · BD: nein
- **Ort:** `pages_en.py` Z. 98/122 („First Cut in 48 h“, „first cut in 48 h“), `i18n.py` Z. 19 („first video cut within 48 hours“)
- **Problem:** Variantenvielfalt (siehe C-023).
- **Vorschlag EN:** Standardformel „first cut within 48 hours of the event“ (Meta) / „no later than 48 hours after the event“ (Fließtext).

---

## L. Übersetzung ES

### C-110 · P2 · BD: nein (Terminologie „declaraciones“)
- **Ort:** `i18n.py` Z. 62 („algunas declaraciones“); `pages_es.py` Z. 101 („Declaraciones breves de invitados …“), Z. 133 („declaraciones de ponentes“), Z. 457, Z. 482 („Evento de tarde con declaraciones“); `pages_extra_loc.py` Z. 85, Z. 88 („Reserve tiempo para declaraciones“)
- **Problem:** „Declaraciones“ klingt nach offizieller/juristischer Erklärung.
- **Vorschlag ES:** „algunas entrevistas breves“ · „Entrevistas breves con invitados, ponentes o la dirección“ · „frases destacadas de los ponentes“ · „Reserve tiempo para entrevistas breves“.

### C-111 · P2 · BD: ja (BD-01)
- **Ort:** `i18n.py` Z. 174 („Solicitar reserva“), Z. 175 („solicitud de reserva vinculante“), Z. 58/61/64 („Reservar 2 horas“ …), Z. 28 („Reservar un paquete“), Z. 151 („Reservar“), Z. 73 („Reserve su vídeo del evento.“)
- **Vorschlag ES (bei unverbindlichem Prozess):** „Consultar disponibilidad“; Hinweis siehe C-030.

### C-112 · P2 · BD: nein
- **Ort:** `i18n.py` Z. 33 `lead2` (Fußzeile jeder ES-Seite): „Buen oficio en lugar de aires de artista.“
- **Vorschlag ES:** „Producción de vídeo fiable y profesional.“

### C-113 · P3 · BD: nein
- **Ort:** `i18n.py` Z. 164 („indique los datos básicos“)
- **Vorschlag ES:** „indique los datos del evento“.

### C-114 · P3 · BD: nein
- **Ort:** `pages_es.py` Z. 97 („aniversarios y eventos nocturnos“) vs. `i18n.py` Z. 62 („evento de tarde“)
- **Problem:** „nocturnos“ klingt nach Nachtleben; uneinheitlich.
- **Vorschlag ES:** „aniversarios y eventos de tarde-noche“ (überall gleich).

### C-115 · P3 · BD: nein
- **Ort:** `pages_es.py` Z. 99/103/128 („primer montaje a las 48 horas“)
- **Problem:** „a las 48 horas“ = „nach Ablauf von 48 Stunden“ (siehe C-023).
- **Vorschlag ES:** „primer montaje como máximo 48 horas después del evento“.

### C-116 · P3 · BD: nein
- **Ort:** `pages_es.py` Z. 155 („Ordenadas: … · Discretos: … · Combinable: …“)
- **Problem:** Uneinheitliche Kongruenz in einer Aufzählung.
- **Vorschlag ES:** „Ordenadas: …“ · „Discreción: …“ · „Combinables: …“ (oder alle als Substantive: „Orden“, „Discreción“, „Combinación“).

### C-117 · P3 · BD: nein
- **Ort:** `pages_extra_loc.py` Z. 15 („Lo que vale para todos los paquetes“); `faq.py` Z. 45 („Si la fecha sigue libre, vamos.“); `i18n.py` Z. 72 („¿Listo para …?“, ungenutzt)
- **Vorschlag ES:** „Lo que se aplica a todos los paquetes“ · „Si la fecha sigue libre, haremos lo posible por estar allí.“

### C-118 · P3 · BD: nein
- **Ort:** `pages_es.py` Z. 80/298–316/502 („Película científica“, „Película industrial“) neben sonst „vídeo“
- **Problem:** Uneinheitliche Gattungsbezeichnung.
- **Vorschlag ES:** „Vídeo científico“, „Vídeo industrial“.

---

## M. Formulare, UI, fehlende Übersetzungen

### C-120 · P2 · BD: nein
- **Ort:** `build.py` `honeypot()` – auf allen EN/ES-Seiten mit Formular (gebaut verifiziert: `docs/en/index.html`, `docs/es/index.html`)
- **Ist:** „<label>Bitte leer lassen<input … name="website" …></label>“
- **Problem:** Deutscher Text in EN/ES (für Screenreader zwar `aria-hidden`, aber bei deaktiviertem CSS sichtbar).
- **Vorschlag:** sprachabhängig: EN „Please leave empty“ · ES „Deje este campo vacío“.

### C-121 · P3 · BD: nein
- **Ort:** `site.js` Mailprogramm-Fallback (nur ohne Formular-Dienst; in V2-Testmodus relevant): Betreff `data-subject` „Buchungsanfrage über mayorovmedia.com – Paket Halbtag (4 Std.) – 1.490 €“, Feldnamen „Name/Firma/Datum/Ort/Art des Events/Fotos: Ja – 40 Fotos (+ 400 €)“
- **Problem:** EN/ES-Nutzer sehen im eigenen Mailprogramm deutschen Betreff und deutsche Feldnamen.
- **Vorschlag:** Betreff/Feldnamen je Sprache (EN „Booking request via mayorovmedia.com – Half-day (4 h) – €1,490“).

### C-122 · P3 · BD: nein
- **Ort:** `i18n.py` Z. 107/143/179 (`err_links`) vs. `site.js` (bis zu 2 Links erlaubt)
- **Ist:** „Bitte senden Sie die Nachricht ohne Links.“
- **Problem:** Meldung erscheint erst ab drei Links; Text sagt „ohne Links“.
- **Vorschlag DE:** „Bitte senden Sie höchstens zwei Links. Unterlagen können Sie uns danach per E-Mail schicken.“ · EN „Please include no more than two links. …“ · ES „Incluya como máximo dos enlaces. …“

### C-123 · P3 · BD: nein
- **Ort:** `content.py` Z. 98 („Legal notice (DE)“, „Privacy (DE)“), `i18n.py` Z. 27
- **Problem:** In Ordnung (Kennzeichnung vorhanden) – nur Hinweis: ES-Fußzeile „Aviso legal (DE)“ führt auf `/impressum/` ohne Sprachhinweis im Zieltext; akzeptabel.
- **Vorschlag:** keine Änderung nötig.

### C-124 · P2 · BD: nein
- **Ort:** `i18n.py` Z. 94/130/166 (`photos_label` „40 bearbeitete Fotos dazubuchen“), `photos_hint` („Lieferung spätestens am Tag nach dem Event.“)
- **Problem:** Gut; aber die Buchungsseite enthält keinen Hinweis auf Paketinhalte, die sonst als „Zusatz“ gelten (C-050/C-051) und keinen Link auf Storno/Bedingungen (C-033).
- **Vorschlag:** nach BD-Entscheidungen Kurzliste „Nicht enthalten / auf Anfrage“ unter der Summe.

---

## N. Impressum/Datenschutz, strukturierte Daten

### C-130 · P2 · BD: ja (BD-25)
- **Ort:** `content.py` Z. 175 (Datenschutz 3. Hosting: „Schriften und Bilder liegen auf demselben Server; es werden dafür keine Verbindungen zu Dritten aufgebaut.“), Z. 177 (4. Cookies); `build.py` `CONSENT` lädt `https://www.freeprivacypolicy.com/public/cookie-consent/4.2.0/cookie-consent.js` bei jedem Seitenaufruf
- **Problem:** Das Einwilligungs-Werkzeug wird von einem Drittserver geladen (IP-Übertragung vor jeder Einwilligung); die Datenschutzerklärung nennt den Anbieter, aber nicht diese Übertragung/Rechtsgrundlage/Drittland. Rechtliche Prüfung erforderlich.
- **Vorschlag DE (Formulierungsvorschlag zur Prüfung durch Rechtsberatung):** „Das Werkzeug wird beim Seitenaufruf vom Server des Anbieters (FreePrivacyPolicy.com, [Sitz]) geladen; dabei wird Ihre IP-Adresse an den Anbieter übertragen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. c DSGVO i. V. m. § 25 TDDDG bzw. Art. 6 Abs. 1 lit. f DSGVO.“

### C-131 · P3 · BD: ja (BD-25)
- **Ort:** `content.py` Z. 182 („Videos auf dieser Website stammen von Vimeo …“)
- **Problem:** Es gibt zusätzlich selbst gehostete Videos (Behind-the-Scenes-Clip, Vorschau-Clips, Kopfvideo) – die Aussage ist unvollständig (keine Datenübertragung, aber sachlich ungenau).
- **Vorschlag DE:** „Die meisten Videos auf dieser Website stammen von Vimeo … Einige kurze Clips liegen auf unserem eigenen Webserver; dafür wird keine Verbindung zu Dritten aufgebaut.“

### C-132 · P2 · BD: nein
- **Ort:** `build.py` Leistungsseiten JSON-LD `Service.description = p["desc"]`, `FAQPage` aus `p["faq"]`
- **Problem:** Alle oben beanstandeten Aussagen in Meta-Descriptions und Seiten-FAQ (Konferenz „Festpreise, erster Schnitt in 48 h“, Rhein-Main/Region, Same-Day, Entfernen „in jedem Paket“) werden 1:1 als strukturierte Daten an Google übergeben – Korrekturen müssen dort mitwirken (automatisch, sofern Texte geändert werden; kein separater Pflegeort).
- **Vorschlag:** nach Textkorrektur Rich-Results-Test je Leistungsseite (DE/EN/ES).

### C-133 · P3 · BD: ja (BD-02)
- **Ort:** `content.py` Z. 158–171 (Impressum/Datenschutz mit Seehofstr. 35) – **regelkonform**; Fußzeile und JSON-LD mit Platz der Einheit 2 – **regelkonform**
- **Problem:** Kein Fehler. Hinweis: Fußzeile nennt die Büroadresse ohne Zusatz „kein Postempfang“; wer dorthin Post schickt, erreicht niemanden. Ob ein Hinweis gewünscht ist, entscheidet der Inhaber (BD-02).
- **Vorschlag DE (optional):** „Büro (kein Postempfang): Platz der Einheit 2, 60327 Frankfurt am Main“.

---

## O. Konsistenzmatrix wiederholter Fakten

| Fakt (bestätigt) | Startseite | Leistungsseiten | FAQ | Ratgeber/Blog | Buchung/Formulare | Randspalte/CTA/Fußzeile | Befund |
|---|---|---|---|---|---|---|---|
| Kompakt 890 € / 2 h / Full HD / 0 Korr. | ✔ | ✔ (Videograf ohne „Full HD/0 Korr.“) | ✔ | ✔ | ✔ | „ab 890 €“ ohne MwSt. (Leiste/CTA) | C-001, C-089 |
| Halbtag 1.490 € / 4 h / 4K / 2 Korr. | ✔ | ✔ | ✔ | ✔ | ✔ | – | ok |
| Ganztag 1.990 € / 8 h / 4K / 3 Korr. | ✔ | Konferenz „Ab 1.990 €“ ≠ Randspalte 890 € | ✔ | Checkliste: „ab 890 €“ | ✔ | Randspalte Konferenz „ab 890 €“ | C-010, C-006 |
| +40 bearbeitete Fotos 400 € | „40 Fotos“ (ohne „bearbeitet“) | ✔; Fotoseite „alle Bilder“ | ✔ | ✔ | ✔ | Fotoseite: „Fotos auf Wunsch“ | C-004, C-040, C-041 |
| Preise zzgl. MwSt. | ✔ | ✔ | ✔ (ES „sin IVA“) | ✔ | ✔ (ES „sin IVA“) | Leiste/CTA ohne | C-001, C-002 |
| Fotos spätestens am Tag nach dem Event | ✔ | ✔ | ✔ (ohne „falls gebucht“) | Blog „am Tag danach“ | ✔ | – | C-026, C-081 |
| Erster Schnitt max. 48 h nach Event (Event-Pakete) | kicker „zum Eventfilm“, why „Geliefert“ | auf Konferenz/Videograf übertragen | ✔ | Blog „Film nach 48 h“ | – | ✔ (aber auch auf Foto-/Konferenzseite) | C-020–C-023 |
| Nutzungsrechte inklusive | „wie Sie wollen“ | Fotos „eigene Kommunikation“ | aufgezählte Zwecke | „ohne Einschränkungen“ (Blog) | – | – | C-053 |
| Arbeitssprachen DE/EN | – | Rhein-Main „Englisch oder Spanisch“; „in ihrer Sprache“ | ✔ | – | – | JSON-LD de/en/es | C-061, C-062 |
| Teamgröße nach Projekt | ✔ | ✔ | ✔ | Blog-H2 „kleines Team“ | – | – | C-080 |
| Büro Platz der Einheit 2 | – | „Frankfurt-Sachsenhausen“ | – | – | – | Fußzeile ✔ / JSON-LD ✔ | C-060 |
| Privatadresse nur Impressum/Datenschutz | – | – | – | – | – | ✔ | C-133 (ok) |
| Zahlungsbedingung | – | „Rechnung, zahlbar vor dem Event“ | ✔ (gleich) | – | ✔ (gleich) | – | C-031 (nicht bestätigt) |
| Verbindlichkeit Buchung | „buchen“ | „Paket buchen“ | „bestätigen die Buchung“ | „buchen online“ | „verbindlich anfragen“ | „Buchen“ | C-030, C-032 |

---

*Ende des Berichts. Keine Datei außer diesem Bericht wurde verändert.*

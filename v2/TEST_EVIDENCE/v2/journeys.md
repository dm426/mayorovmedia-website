# Customer Journeys – v2

http://127.0.0.1:8102 · 2026-12-20T12:40:23.322Z · Chromium · Übermittlungen im Testmodus abgefangen (kein Versand)

Ergebnis: {"Pass":15,"Partial":1}

| ID | Profil | Einstieg | Ziel | Interaktionen | Status | Prüfpunkte | Notizen |
|---|---|---|---|---|---|---|---|
| J-01 | Zweistündiger Eventfilm | / | Kompaktpaket anfragen | 18 (9 Klicks, 9 Eingaben) | Pass | ✓ startStep2; ✓ preis890; ✓ brutto; ✓ bestaetigt; ✓ paketInMail | Start in Schritt 2; Danke – Ihre Anfrage ist bei uns eingegangen. |
| J-02 | Ganztägiges Event | / | Ganztag (8 Std.) anfragen | 17 (8 Klicks, 9 Eingaben) | Pass | ✓ hinweisLaenger; ✓ preis1990; ✓ bestaetigt | Dauerhinweis: „Dauer des Events: 11 Std. Ihr Event dauert länger als die 8 Std. Drehzeit des Pakets. Ob wir die ganze Zeit oder ausgewählte Programmpunkte filmen, klären wir mit Ihnen; Mehrstunden auf Anfrage.“ |
| J-03 | Nur Fotograf | /eventfotograf-frankfurt/ | Reine Eventfotografie anfragen | 17 (8 Klicks, 9 Eingaben) | Pass | ✓ vorauswahlFoto; ✓ keinVideopaket; ✓ preisAufAnfrage; ✓ bestaetigt; ✓ umfangInMail |  |
| J-04 | Foto + Video | /leistungen/ | Halbtag inkl. 40 Fotos | 18 (11 Klicks, 7 Eingaben) | Pass | ✓ netto1890; ✓ brutto; ✓ bestaetigt |  |
| J-05 | Konferenz mit parallelen Bühnen | /konferenz-video-frankfurt/ | Komplettaufzeichnung 3 Bühnen anfragen | 23 (12 Klicks, 11 Eingaben) | Pass | ✓ eventartVorbelegt; ✓ keinErfundenerPreis; ✓ buehnenInMail; ✓ bestaetigt |  |
| J-06 | Mehrtägiges Event | /preise/ | Ganztag an 3 Tagen anfragen | 17 (9 Klicks, 8 Eingaben) | Pass | ✓ keinEintagesPreis; ✓ mehrtaegigInMail; ✓ bestaetigt |  |
| J-07 | Unbekannte Location | /buchen/ | Anfrage ohne feste Location | 17 (11 Klicks, 6 Eingaben) | Pass | ✓ keinOrtPflicht; ✓ mailHinweis; ✓ bestaetigt |  |
| J-08 | Englischsprachiger Kunde | /en/ | Half day request in English | 18 (11 Klicks, 7 Eingaben) | Pass | ✓ englisch; ✓ preisformat; ✓ mailDeutschFuerTeam; ✓ sprache | Thank you – we have received your request. |
| J-09 | Spanischsprachiger Kunde | /es/ | Solicitud día completo en español | 19 (12 Klicks, 7 Eingaben) | Pass | ✓ spanisch; ✓ preis; ✓ sprache | Gracias: hemos recibido su solicitud. |
| J-10 | Außerhalb Einsatzgebiet | /buchen/?leistung=eventfilm&paket=4h | Event in Hamburg | 14 (7 Klicks, 7 Eingaben) | Pass | ✓ reisekostenHinweis; ✓ offenInSumme; ✓ offenInMail; ✓ bestaetigt | Außerhalb von Frankfurt/Rhein-Main kalkulieren wir Fahrt- und ggf. Reisekosten individuell im Angebot. |
| J-11 | Individuelles Imagefilmprojekt | /imagefilm-frankfurt/ | Imagefilm ohne festen Termin anfragen | 17 (8 Klicks, 9 Eingaben) | Pass | ✓ vorauswahl; ✓ datumOptional; ✓ keinPreis; ✓ bestaetigt |  |
| J-12 | Interne Budgetfreigabe | /preise/ | Preis netto/brutto für Freigabe weitergeben | 4 (4 Klicks, 0 Eingaben) | Pass | ✓ nettoUndBrutto; ✓ alleKombinationen; ✓ teilenLink; ✓ linkStelltAuswahlHer | http://127.0.0.1:8102/buchen/?leistung=eventfilm&paket=4h&fotos=1 |
| J-13 | Nur Smartphone (iPhone 13, Emulation) | / | Kompakt per Handy anfragen | 16 (9 Klicks, 7 Eingaben) | Pass | ✓ keinOverflow; ✓ bestaetigt |  |
| J-14 | Nur Tastatur | /buchen/ | Komplette Anfrage ohne Maus | 89 (0 Klicks, 7 Eingaben, 82 Tasten) | Pass | ✓ gesendet; ✓ paket4h; ✓ fokusAufBestaetigung |  |
| J-15 | Screenreader (strukturell) | /buchen/ | Ansagen/Namen/Fehler zugänglich | 3 (3 Klicks, 0 Eingaben) | Partial | ✓ fehlerZusammenfassungFokussiert; ✓ fehlerLinks; ✓ schrittUeberschriftFokussiert; ✓ fortschrittAriaCurrent; ✓ gruppenLegende; ✓ alleBedienelementeBenannt | Schrittansage: „Schritt 2 von 6: Umfang“; Fehlerbox role=alert, aria-live vorhanden=true; unbenannt: keine. Ein Test mit echtem Screenreader (NVDA/VoiceOver) wurde NICHT durchgeführt. |
| J-16 | Langsame / instabile Verbindung | /buchen/?leistung=eventfilm&paket=2h | Anfrage trotz Verbindungsabbruch | 15 (8 Klicks, 7 Eingaben) | Pass | ✓ fehlermeldung; ✓ datenErhalten; ✓ erneutSendbar; ✓ zweiterVersuchOk | Ladezeit gedrosselt 6.6 s; Meldung: „Die Anfrage konnte nicht gesendet werden (Verbindung). Ihre Angaben bleiben erhalten – bitte versuchen Sie es erneut oder rufen Sie uns an.“ |


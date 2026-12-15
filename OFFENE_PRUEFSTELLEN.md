# Offene Prüfstellen (Stand 07.12.2026)

Die Seiten in `pages.py` stammen aus dem Entwurf „Use-Case-Content v6". Daniel hat am 07.12.2026
entschieden: alles einbauen, gelb markierte Stellen weglassen. So wurde das umgesetzt:

## Feste Regeln beim Einbau
- Jede gelbe „Prüfen"-Notiz ist entfernt. Hing an der Notiz eine unbestätigte Angabe, ist auch die Angabe weg.
- Fragen-und-Antworten, deren Antwort nur angenommen war, fehlen ganz.
- Kästen für Kundenzitate fehlen, solange kein echtes Zitat vorliegt.
- Paketname bleibt „Low-Budget" wie auf der Startseite (nicht „Kompakt").
- Keine Zusage zu Reisekosten, Aufpreisen, Rohdaten, Livestream-Preisen oder Lieferzeiten, die nicht schon auf der Startseite steht.
- ExpoMedia-Projekte und fremde Fotos (GRI Paris) bleiben draußen.

## Weggelassen – wird ergänzt, sobald Daniel antwortet
- Medizin-Gipfel: Datum und Ort, Anzahl der Vorträge, Livestream ja/nein.
- Klinik-Dreh: Name und Ort der Klinik, Datum, Auftraggeber, Zweck des Films.
- Geiger: genauer Firmenname, Drehdatum, Hinweis auf den 175-Jahre-Film, FPV-Drohne.
- Mainufer: Drehmonat.
- Museum: Datum des Eröffnungsabends. (Teaser 777942527 gilt laut Daniel als Film zum Fallbeispiel – eingebaut.)
- Eventtag: Teamgröße je Paket; die zwei Filme „How a Show is made".
- IME 2023: Location, Uhrzeit der Lieferung, Titelbild mit Event-Branding.
- Leistungsseiten: Fragen zu Filmlänge, Drehgenehmigung, Kurzfristigkeit, Rohdaten, Livestream, Anzahl Fotos, Sponsoren-Nutzung, Drehdauer, Einwilligungs-Vorlage, englische Fassung.
- Ratgeber: Aufbauzeit, Dauer eines Interview-Drehs, Preis je Zusatzstunde, „Was nicht enthalten ist".
- Autorenkasten: seit wie vielen Jahren, Foto.

## Stehen online, sind aber noch nicht von Daniel bestätigt
- Die Abschnitte „Unsere Lösung" in den Fallbeispielen 1 bis 5 sind aus den Fotos abgeleitet.
- Zuordnung der Fotos zum Geiger-Recruiting-Dreh 2024.
- Nennung von Kunden und Filmen (Geiger, Museum für Kommunikation, IME, fbb biomed, Referenzfilme der Leistungsseiten).
- Freigaben für Fotos mit erkennbaren Personen (Klinik, OP, Geiger, Mainufer).

## Neu am 07.12.2026 (abends)
- **Bewertungen auf der Startseite (`reviews.json`):** Viele stammen offenbar von Messe-Kunden (formnext, ACHEMA) und damit vom ExpoMedia-Profil. Daniel entscheidet: so lassen oder nur die 12 Mayorov-Media-Bewertungen zeigen?
- **Web3Forms:** Konto ist angefragt, Daniel muss den Link aus der Mail bestätigen und den Access Key liefern. Bis dahin öffnen die Formulare das Mailprogramm.
- **Datenschutzerklärung:** Der Abschnitt zum Formular-Dienst nennt Web3Forms ohne Firmenanschrift (auf deren Seite nicht abrufbar). Vor dem Start mit Daniels Datenschutz-Generator oder Rechtsberatung abgleichen.
- **FAQ:** Antworten zu Region/Anfahrt, Kurzfristigkeit, Livestream und Sprachen sind vorsichtig formuliert und enthalten keine Preise. Daniel bitte einmal gegenlesen (`faq.py`).
- **Buchungsformular:** Formulierung „verbindliche Anfrage, Auftrag kommt mit unserer Bestätigung zustande" bitte prüfen; Stornobedingungen sind nicht verlinkt.
- **Spanisch:** Übersetzung von Claude, nicht von einer Muttersprachlerin gegengelesen.

## Stand 08.12.2026
- Web3Forms-Key eingebaut, Formulare senden direkt. Datenschutztext nennt jetzt den Betreiber (Web3Creative, Kerala/Indien), Speicherung, Drittland und DPA. Noch offen für Daniel: im Web3Forms-Konto die Aufbewahrungsdauer der Einsendungen so kurz wie möglich stellen.
- Referenz-Links von Daniel geliefert und eingetragen (Capcora LinkedIn, DEACK Dozentenseite, Jens Braune Partnerseite).
- Bewertungen: Daniel will auch aktuelle Messekunden zeigen – bleibt wie es ist.
- FAQ und Buchungstext: Daniel korrigiert selbst (Text am 08.12. im Chat übergeben).

## Stand 08.12.2026 (abends)
- **Englisch/Spanisch:** Alle Leistungsseiten, Fallbeispiele und Ratgeber sind von Claude übersetzt, nicht muttersprachlich gegengelesen. Kundenstimmen sind übersetzt und als „übersetzt" gekennzeichnet. Drei Schaubilder (Kameraplan, Interview-Aufbau, sechs Verwendungen, Ablauf) haben weiter deutsche Beschriftung.
- **Fußball-Beispiel:** Titel „Pokalfinale im Carl-Benz-Stadion, Mannheim" stammt aus dem Vimeo-Titel und dem Vorschaubild. Auftraggeber, Datum und Umfang fehlen – für ein eigenes Fallbeispiel braucht es Daniels Angaben.
- **„So entsteht eine Show":** Beschreibung („Show-Produktion") ist aus Titel und Vorschaubild abgeleitet; Kunde und Anlass bitte von Daniel bestätigen lassen.
- **Kennzahl „5,0 ★ bei Google"** stützt sich auf das Mayorov-Media-Profil (12 Bewertungen, Stand 07.12.2026).
- **Heller Entwurf** wartet auf Daniels Freigabe.

## Stand 08.12.2026 (20:30)
- Erledigt: Fotos mit erkennbaren Personen (Klinik, OP, Geiger, Mainufer) sind von Daniel freigegeben. Helles Design freigegeben.
- **Ceratizit-Film (Vimeo 562393646, „[INDUSTRIEFILM] Ceratizit MakingOff Show"):** soll das erste Behind-the-Scenes-Video ersetzen (Startseite „So arbeiten wir" und Eventtag-Seite, Vimeo 790785844). Geht noch nicht: Vimeo sperrt das Einbetten dieses Films (Privatsphäre-Einstellung). Daniel muss bei Vimeo „Einbetten: überall" oder die Domain mayorovmedia.com erlauben, dann tauschen.
- **To-do Woche ab 14.12.2026:** Kopfvideo der Startseite neu – 20–30 Sekunden aus den Show-Clips, die das Team am Set zeigen; Datei kommt von Daniel.
- Auf dem Vimeo-Kanal gibt es vier kurze Clips „[HOW WE WORK]" (Light 'em up!, Focus Fix, Transitions, Logo clean up; quadratisches Format). Noch nicht eingebaut – Daniel fragen.
- **How-we-work-Clips (08.12.2026 eingebaut):** Startseite „So arbeiten wir" und Blogbeitrag `/blog/how-we-work-postproduktion/`. Die deutschen Zusatztitel und die vier Kurzbeschreibungen im Blog sind aus Titel und Vorschaubild abgeleitet (Claude kann die Clips nicht ansehen) – Daniel bitte gegenlesen. Blogbeitrag nur deutsch.
- **Ceratizit-Film:** erledigt am 08.12.2026 – Einbetten bei Vimeo auf „Überall" gestellt, Film ersetzt das erste Behind-the-Scenes-Video (Startseite und Eventtag-Seite).

## Stand 15.12.2026
- Erledigt: To-do „neues Kopfvideo" (Material von Daniel am 15.12.2026).
- **Bitte bestätigen:** Der Behind-the-Scenes-Clip ist als „ESCRS-Kongress in Frankfurt" betitelt – abgeleitet aus dem Dateinamen und dem Bildinhalt. Im Kopfvideo und im Clip sind kurz zwei Außenstehende zu sehen (Interviewpartner auf dem Sofa, Besucher neben dem Kameramann).
- Das Kopfvideo ist am Rechner jetzt 4,4 MB groß (vorher 1,9 MB), dafür 1280×720 statt 854×480. Es lädt erst nach dem Seitenaufbau.

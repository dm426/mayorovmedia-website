# Zusatzprüfungen – v2

http://127.0.0.1:8102 · 2026-12-20T12:40:51.821Z · Chromium (Emulation)

| ID | Status | Prüfung | Soll | Ist |
|---|---|---|---|---|
| E-01 | Pass | Individuelle Einstellungen speichern | Einstellungen zunächst zugeklappt, aufklappbar, nur Statistik aktiviert, gespeichert; im Testmodus kein echtes Analytics | vorher zugeklappt=true; nach Klick sichtbar=true; gespeichert={"stats":true}; Analytics würde laden=true; Drittanbieter-Requests=0 |
| E-02 | Pass | Widerruf über „Cookie-Einstellungen“ | Link öffnet Banner mit aktuellem Stand; „Nur notwendige“ widerruft; danach keine Messung mit Einwilligung | Banner wieder offen; Statistik vorher angehakt=true; danach stats=false; nächstes Ereignis consent=false; Drittanbieter-Requests=0 |
| E-03 | Pass | Erneuter Besuch / andere Sprache | Kein erneutes Banner, gespeicherte Entscheidung gilt | Banner beim zweiten Seitenaufruf=false, im neuen Tab (EN)=false; stats=false |
| E-04 | Pass | Querformat Handy/Tablet | Kein horizontales Scrollen; Anfrage-Schritt bedienbar | phone-landscape /: scroll 844/844; phone-landscape /buchen/: scroll 844/844, Schritt 2 erreicht=true; phone-landscape /preise/: scroll 844/844; phone-landscape /projekte/: scroll 844/844; phone-landscape /en/booking/: scroll 844/844, Schritt 2 erreicht=true; tablet-landscape /: scroll 1024/1024; tablet-landscape /buchen/: scroll 1024/1024, Schritt 2 erreicht=true; tablet-landscape /preise/: scroll 1024/1024; tablet-landscape /projekte/: scroll 1024/1024; tablet-landscape /en/booking/: scroll 1024/1024, Schritt 2 erreicht=true |
| E-05 | Pass | Spamschutz der Anfrage | Honeypot/zu viele Links/Mengenbegrenzung: kein Versand (Links und Begrenzung mit Hinweis); normale Anfrage geht durch | Honeypot ausgefüllt: gesendet=0; 3 Links in der Nachricht: gesendet=0, Hinweis „Bitte senden Sie die Nachricht ohne Links. Unterlagen können Sie uns danach per E-Mail schicken.“; 5. Anfrage in einer Stunde: gesendet=0, Hinweis „Sie haben gerade mehrere Anfragen gesendet. Bitte rufen Sie uns an oder schreiben Sie eine E-Mail.“; Gegenprobe normal: gesendet=1, Bestätigung=true |

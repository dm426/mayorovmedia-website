# Umstellung von Carrd auf die neue Website (geplant: 08.12.2026)

Reihenfolge einhalten. Schritt 1 und 2 macht Claude, Schritt 3 braucht Daniels Wix-Zugang.

## 0. Vorher erledigen
- Web3Forms: Konto bestätigen, Formular anlegen, Access Key in die Datei `web3forms_key.txt` schreiben, `python3 build.py`, hochladen. Ohne Key öffnen die Formulare das Mailprogramm des Besuchers.
- Formular einmal echt testen (Kontakt und Buchung), Mail muss bei dm@mayorovmedia.com ankommen.

## 1. Website auf die Domain vorbereiten
- Bauen mit `CUSTOM_DOMAIN=1 python3 build.py` – das legt `docs/CNAME` mit `mayorovmedia.com` an. Hochladen.
- In GitHub: Repository → Settings → Pages → Custom domain `mayorovmedia.com` eintragen, speichern.
Ab diesem Moment leitet die Vorschau-Adresse dm426.github.io/mayorovmedia-website auf mayorovmedia.com um.

## 2. DNS bei Wix umstellen (Domain mayorovmedia.com)
Alte Einträge, die auf Carrd zeigen, ersetzen durch:
| Typ | Name | Wert |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | dm426.github.io |
Die MX-Einträge (E-Mail, Google Workspace) NICHT anfassen – sonst kommen keine Mails mehr an.

## 3. Prüfen
- Nach wenigen Minuten bis einigen Stunden zeigt mayorovmedia.com die neue Seite.
- In GitHub Pages „Enforce HTTPS" einschalten, sobald das Zertifikat ausgestellt ist (kann bis zu einer Stunde dauern).
- Startseite, Buchung, FAQ, ein Fallbeispiel und beide Formulare unter der echten Domain testen.
- Danach die Schritte aus SEO.md („Nach der Domain-Umstellung").
- Carrd erst kündigen, wenn alles läuft.

## Umstellung am 08.12.2026 (von Daniel freigegeben: „Domain umstellen")
- Stand vorher: A-Eintrag `@` → 172.66.0.70 (Carrd), `www` CNAME → mayorovmedia.com, Nameserver Wix, MX Google (bleibt unverändert).
- `docs/CNAME` wird jetzt bei jedem Bau geschrieben (kein Schalter mehr nötig).
- Bei Wix: den A-Eintrag 172.66.0.70 durch die vier GitHub-Adressen ersetzen (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153), `www` CNAME auf `dm426.github.io` stellen. MX nicht anfassen.
- Danach bei GitHub Pages „Enforce HTTPS" einschalten, sobald das Zertifikat ausgestellt ist.
- **08.12.2026, 20:25 erledigt:** Bei Wix der A-Eintrag auf 185.199.108.153 geändert und 109/110/111 ergänzt. `www` zeigt weiter per CNAME auf mayorovmedia.com (reicht aus, nicht geändert). MX, TXT und die übrigen CNAME-Einträge unberührt. GitHub Pages hat die Domain übernommen (Prüfung läuft). Offen: „Enforce HTTPS" einschalten, sobald das Zertifikat da ist; Sitemap bei Google einreichen.
- **08.12.2026, 21:50 erledigt:** Zertifikat ausgestellt, „Enforce HTTPS" ist an. Dafür musste die Domain bei GitHub Pages einmal entfernt und neu gespeichert werden (das Zertifikat hing; GitHub legt dabei zwei Commits „Delete CNAME"/„Create CNAME" an – vor dem nächsten Push `git pull`). https://mayorovmedia.com liefert die neue Seite, http leitet auf https um. Offen: Google Search Console – in Chrome ist nur das ExpoMedia-Konto angemeldet, das keinen Zugriff auf mayorovmedia.com hat; Daniel muss das passende Google-Konto wählen.
- **08.12.2026, 22:00:** `www` bei Wix doch auf `dm426.github.io` umgestellt (vorher CNAME auf mayorovmedia.com): GitHub stellt das Zertifikat für die www-Adresse nur so aus, sonst zeigt https://www.mayorovmedia.com eine Sicherheitswarnung. Wirkt nach bis zu 1 Stunde; danach https://www.mayorovmedia.com prüfen (muss auf https://mayorovmedia.com weiterleiten).
- **08.12.2026, 22:35:** Kontaktformular unter https://mayorovmedia.com real getestet (Erfolgsmeldung). Google Search Console: Domain-Property mayorovmedia.com im Konto dm@mayorovmedia.com angelegt (automatisch bestätigt über den vorhandenen DNS-Eintrag), Sitemap https://mayorovmedia.com/sitemap.xml eingereicht, 65 Seiten erkannt. Die alte Sitemap-Zeile (www, 2023, „konnte nicht abgerufen werden") stammt von der Carrd-Seite.
- **www-Zertifikat:** Domain bei GitHub Pages um 22:25 nochmals entfernt/neu gespeichert, damit das Zertifikat auch www abdeckt. Stand 22:35: „TLS certificate is being provisioned" mit „Certificate Request Error … will retry automatically". „Enforce HTTPS" ist solange aus. Nicht erneut entfernen/speichern, sondern warten; Prüfungen um 23:15, 00:30 und 06:30 geplant.
- **09.12.2026, 01:20 erledigt:** www-Zertifikat ist ausgestellt (GitHub Pages: „DNS check successful“, keine Zertifikatsmeldung mehr). „Enforce HTTPS“ eingeschaltet. Geprüft: https://mayorovmedia.com 200, https://www.mayorovmedia.com leitet ohne Warnung auf https://mayorovmedia.com, http://www.mayorovmedia.com landet im Browser auf https://mayorovmedia.com. Damit ist die Domain-Umstellung abgeschlossen; www.mayorovmedia.com kann in Signaturen und Mailings verwendet werden.
- **09.12.2026, 06:30 – Umstellung abgeschlossen:** Zertifikat deckt jetzt auch www ab. https://mayorovmedia.com 200; https://www, http:// und http://www leiten alle auf https://mayorovmedia.com um (https wird erzwungen). MX unverändert. Nichts mehr offen.

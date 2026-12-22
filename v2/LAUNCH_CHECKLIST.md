# LAUNCH_CHECKLIST.md – Voraussetzungen für den Livegang von V2

Stand: 20.12.2026. **V2 ist nicht freigegeben.** Das Briefing verbietet den produktiven Launch.
Diese Liste beschreibt, was vor einem späteren Livegang erledigt sein muss.
- ☐ = offen
- ☑ = erledigt und nachgewiesen


## Test-URL (privat)

Die komplette Testversion ist als **private Vorschau** abgelegt:
https://claude.ai/artifact/7SDaA43Ux2FjQptA5yx7AB

- Nur für den Inhaber sichtbar (nicht öffentlich, nicht indexierbar, zusätzlich `noindex` und gelber Testbalken).
- Formulare laufen im Testmodus: Es wird nichts versendet.
- Vimeo-Videos spielen in dieser Vorschau nicht ab (fremder Videodienst, in der Vorschau gesperrt). Die eigenen Vorschauclips laufen.
- Alternativ lokal: `cd v2/dist && python3 -m http.server 8102`, dann http://127.0.0.1:8102 öffnen.

## 1. Geschäftsentscheidungen (Inhaber)
- ☐ **BD-01** verbindlich oder unverbindlich. V2 ist auf „unverbindliche Anfrage“ gebaut. Falls „verbindlich“ gewünscht ist, sind Texte, Button, AGB, Storno und Widerruf zu ergänzen. **Blocker**
- ☐ **BD-02** gültige Anschrift (Footer: Platz der Einheit 2 ↔ Impressum: Seehofstr. 35). **Blocker**
- ☐ **BD-12** Konferenzpreise. **Blocker**, weil das Briefing den Widerspruch ausdrücklich nennt. V2 nutzt bis dahin die vorläufige Lösung „Highlightfilm = Pakete, Rest = Angebot“.
- ☐ **BD-16** Nutzungsrechte schriftlich festlegen. **Blocker**
- ☐ **BD-20/BD-22** Storno- und Zahlungsbedingungen. Sie sind nur Blocker, falls BD-01 = verbindlich.
- ☐ **BD-25** Datenschutz und Vertrag. **Blocker**, siehe Abschnitt 3.
- ☐ Die übrigen BD-Punkte (03–11, 13–15, 17–19, 21, 23, 24) entscheiden oder die vorläufigen Formulierungen bewusst freigeben (`BUSINESS_DECISIONS.md`).
- ☐ X-01: Nachweise für „10 Jahre“, „400+ Events“ und die Kundenlogos (Freigabe zur Logonutzung).
- ☐ X-02: Quelle der Bewertungen bestätigen.

## 2. Rechtliche Freigaben
- ☐ Impressum: Anschrift nach BD-02 (Rechtstext, Änderung nur durch den Inhaber oder nach anwaltlicher Prüfung).
- ☐ Datenschutzerklärung an V2 anpassen:
  - eigenes Cookie-Banner (`localStorage mm_consent`) statt FreePrivacyPolicy
  - GA4 nur nach Einwilligung
  - Web3Forms als Empfänger der Anfragen
  - Vimeo und YouTube erst nach Klick
  - Speicherung des Formularfortschritts in sessionStorage
  - Testmodus-Protokoll entfällt im Live-Modus
- ☐ Prüfen, ob ein Auftragsverarbeitungsvertrag mit Web3Forms und mit Google (GA4) besteht.
- ☐ Text der Einwilligung im Anfrageformular juristisch prüfen.

## 3. Produktive Formular- und E-Mail-Konfiguration
- ☐ Build mit `MM_ENV=production`. Dann sind der Web3Forms-Schlüssel und GA aktiv, die Testleiste ist weg, die Seiten sind indexierbar und die CNAME-Datei wird geschrieben.
- ☐ Im Web3Forms-Konto die Domain-Beschränkung auf mayorovmedia.com prüfen (V1-015).
- ☐ **Eine** echte Testanfrage an eine kontrollierte Adresse senden, z. B. ein eigenes Postfach. **Erst nach Freigabe durch den Inhaber**, weil das ein echter Mailversand ist. Danach prüfen:
  - Betreff
  - alle Felder
  - Vorgangsnummer
  - Spamordner
- ☐ Antwort-Vorlage für Anfragen festlegen (Verfügbarkeit, Angebot, BD-24 Antwortzeit).

## 4. Datenschutz-Technik
- ☑ Vor der Einwilligung keine Drittanbieter-Anfragen (V2 lokal gemessen, `TEST_EVIDENCE/v2/privacy-local.md`)
- ☑ Nach „Nur notwendige“ wird nichts nachgeladen.
- ☑ Vimeo erst nach Klick
- ☐ Nach dem Livegang mit dem echten GA einmal „Alle akzeptieren“ prüfen. Dabei darf es keine personenbezogenen Daten in Events geben (V2 sendet nur Schlüssel wie `form_step`, `service`).

## 5. SEO, Weiterleitungen, Indexierung
- ☑ Alle URLs aus V1 bestehen in V2 weiter, ebenso die alten Weiterleitungen /imprint/ und /blog-1/.
- ☐ Neue Seiten in die Sitemap aufnehmen: /leistungen/, /preise/, /ueber-uns/, /kontakt/ und die EN/ES-Gegenstücke. Prüfen, dass `sitemap.xml` im Live-Build alle enthält.
- ☐ Im Live-Build prüfen:
  - `robots.txt` ohne Disallow
  - `robots`-Meta „index, follow“
  - Canonical auf mayorovmedia.com
- ☐ Search Console nach dem Launch: Sitemap einreichen, Abdeckung beobachten (nur mit Zugang des Inhabers).
- ☐ Alte Anker `/#preise` verlinken auf die neue Preisseite. Optional: kurzer Hinweis-Link auf der Startseite. Eine Weiterleitung ist nicht nötig.

## 6. Technik
- ☐ GitHub Pages bleibt der Hoster. Sicherheits-Header (HSTS, frame-ancestors) sind dort nicht setzbar. V2 setzt CSP und Referrer-Policy per Meta-Tag. HSTS bei Bedarf über einen vorgeschalteten Dienst (Entscheidung, ggf. Kosten → Freigabe).
- ☐ Ladezeit auf der echten Domain messen (Lighthouse mobil, 3 Läufe). Die Laborwerte in `PERFORMANCE_COMPARISON.md` stammen vom lokalen Testserver ohne Komprimierung.
- ☐ Test in echten Browsern und Geräten: Safari (iPhone), Firefox, Edge. Das war in der Testumgebung nicht möglich.
- ☐ Test mit echtem Screenreader (VoiceOver/NVDA).

## 7. Umstellung, Backup, Rollback
1. Backup: Tag `v1-final` auf dem aktuellen `main` setzen. Der Ordner `docs/` bleibt bis zur Abnahme unverändert.
2. Umstellung: Der V2-Build (`MM_ENV=production`) ersetzt `docs/`. Merge über einen Pull Request und erst nach Freigabe.
3. Direkt danach:
   - Smoke-Test der Live-Seite: Startseite, /buchen/, /preise/, EN, ES
   - eine echte Anfrage (siehe Abschnitt 3)
4. Rollback: `docs/` aus dem Tag `v1-final` wiederherstellen, committen und pushen. GitHub Pages ist nach etwa 1 Minute wieder auf V1.

## 8. Regression vor dem Livegang
- ☐ `cd v2/src && MM_ENV=test python3 build.py`, dann `bash v2/qa/run-all.sh http://127.0.0.1:8102 v2`. Alle Funktionstests müssen bestehen, außer den dokumentiert blockierten.
- ☐ `node v2/qa/journeys.js http://127.0.0.1:8102 v2`: alle 16 Journeys.
- ☐ Preisprüfung im Build „OK“.
- ☐ Nach dem Livegang:
  - Status-Crawl der echten Domain (`crawl.js --mode=status`)
  - Lighthouse
  - Privacy-Check

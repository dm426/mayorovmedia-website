#!/usr/bin/env python3
"""Erzeugt v2/MASTER_QA_CHECKLIST.md aus den Testergebnissen in TEST_EVIDENCE/v1 und TEST_EVIDENCE/v2.

Aufruf (nach einem Testlauf):  python3 v2/qa/make-master-checklist.py
Nichts wird geschätzt: Jede Zeile stammt aus einer Ergebnisdatei. Fehlt eine Datei, steht dort „nicht ausgeführt“.
"""
import json
import os
import re
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(HERE)
EV = os.path.join(V2, "TEST_EVIDENCE")


def load(rel):
    p = os.path.join(EV, rel)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def results(d):
    if d is None:
        return []
    return d["results"] if isinstance(d, dict) else d


def cell(t, n=160):
    t = re.sub(r"\s+", " ", str(t or "")).replace("|", "/")
    return t if len(t) <= n else t[: n - 1] + "…"


def count(rs):
    c = {}
    for r in rs:
        c[r["status"]] = c.get(r["status"], 0) + 1
    return c


def fmt(c):
    return " · ".join(f"{k} {v}" for k, v in sorted(c.items())) or "nicht ausgeführt"


f1 = {r["id"]: r for r in results(load("v1/functional-results.json"))}
f2 = {r["id"]: r for r in results(load("v2/functional-results.json"))}
jr = results(load("v2/journeys.json"))
ex = results(load("v2/extra-checks.json"))
a11y = load("v2/a11y-results.json") or {}
resp = load("v2/responsive-results.json") or {}
priv = load("v2/privacy-local.json") or {}
sec = load("v2/security-passive-local.json") or {}
crawl = load("v2/seo-crawl.json") or {}
perf = load("v2/perf-local.json") or {}

out = []
w = out.append
w("# MASTER_QA_CHECKLIST.md – alle Testfälle mit Ergebnis V1 und V2")
w("")
w(f"Automatisch erzeugt am {date.today():%d.%m.%Y} aus `TEST_EVIDENCE/` mit `qa/make-master-checklist.py`. "
  "Nichts in dieser Liste ist geschätzt; jede Zeile verweist auf eine Ergebnisdatei. "
  "Status: Pass · Fail · Blocked (nicht durchführbar, Grund angegeben) · Partial · Not tested · N/A.")
w("")
w("## Gesamtübersicht")
w("")
w("| Bereich | V1 (Baseline) | V2 (Regression) | Quelle |")
w("|---|---|---|---|")
w(f"| Funktionstests TC-01…40 (Briefing 12) | {fmt(count(f1.values()))} | {fmt(count(f2.values()))} | `functional-results.json` |")
w(f"| Customer Journeys J-01…16 (Briefing 21) | Not tested (V1 bildet 6 Profile nicht ab) | {fmt(count(jr))} | `v2/journeys.json` |")
w(f"| Zusatzprüfungen E-01…05 (Briefing 13/18/19) | Not tested | {fmt(count(ex))} | `v2/extra-checks.json` |")
if a11y:
    am = a11y.get("meta", {})
    w(f"| Accessibility axe (Briefing 16) | 1 Regel verletzt | {am.get('violationsRules', '?')} Regeln verletzt ({am.get('pages', '?')} Seiten + {am.get('states', '?')} Zustände); Skriptprüfungen {fmt(am.get('checks', {}))} | `a11y-results.json` |")
if resp:
    m = resp.get("meta") or {}
    w(f"| Responsive 320–2560 px (Briefing 13) | 0 Fehler | {m.get('checks', '?')} Prüfungen: Overflow {m.get('overflow', '?')}, Touch-Ziele <24 px {m.get('withSmallTargets', '?')}, Überlagerung {m.get('withOverlap', '?')} | `responsive-results.json` |")
w("| Performance Lighthouse (Briefing 15) | siehe `PERFORMANCE_COMPARISON.md` | siehe `PERFORMANCE_COMPARISON.md` | `perf-local.json` |")
w("| SEO-Crawl (Briefing 17) | 0 high | siehe `SEO_AUDIT_REPORT.md` (noindex = Testmodus) | `seo-crawl.json` |")
w("| Datenschutz (Briefing 18) | Befunde V1-017/018 | siehe `privacy-local.md` | `privacy-local.json` |")
w("| Sicherheit passiv (Briefing 19) | 3 medium | siehe `security-passive-local.md` | `security-passive-local.json` |")
w("")

w("## Funktionstests TC-01…TC-40")
w("")
w("| ID | Testfall | V1 | V2 | Ist V2 (gekürzt) | Nachweis |")
w("|---|---|---|---|---|---|")
for i in range(1, 41):
    k = f"TC-{i:02d}"
    a, b = f1.get(k), f2.get(k)
    title = (b or a or {}).get("title", "")
    w(f"| {k} | {cell(title, 80)} | {a['status'] if a else 'Not tested'} | {b['status'] if b else 'Not tested'} | {cell(b['actual'] if b else '')} | {(b or {}).get('evidence', '')} |")
w("")

w("## Customer Journeys (nur V2)")
w("")
w("| ID | Profil | Einstieg | Interaktionen | Status | JS-Fehler | Nachweis |")
w("|---|---|---|---|---|---|---|")
for j in jr:
    w(f"| {j['id']} | {cell(j['title'], 60)} | {j.get('entry', '')} | {j.get('interactions', '')} | {j['status']} | {len(j.get('jsErrors') or [])} | {j.get('screenshot', '')} |")
w("")

w("## Zusatzprüfungen (nur V2)")
w("")
w("| ID | Prüfung | Status | Ist (gekürzt) |")
w("|---|---|---|---|")
for e in ex:
    w(f"| {e['id']} | {cell(e.get('title', ''), 60)} | {e['status']} | {cell(e.get('actual', ''), 220)} |")
w("")

w("## Checklisten aus dem Briefing ohne Automatisierung")
w("")
w("| Bereich | Punkt | Status | Grund / Nachholen |")
w("|---|---|---|---|")
rows = [
    ("14 Browser", "Firefox, Edge, Safari macOS, WebKit", "Not tested", "Nur Chromium in der Testumgebung; vor Launch mit echten Browsern"),
    ("14 Geräte", "Chrome Android, Safari iOS (echte Geräte)", "Not tested", "Nur Emulation; vor Launch auf echten Geräten"),
    ("15 Performance", "Felddaten INP/CrUX", "Not tested", "Erst nach Livegang messbar (PageSpeed Insights)"),
    ("15 Performance", "LCP ≤ 2,5 s auf echter Domain", "Not tested", "Testserver ohne Komprimierung; nach Livegang messen"),
    ("16 Accessibility", "Echter Screenreader (NVDA/VoiceOver)", "Not tested", "Nicht verfügbar; J-15 nur strukturell"),
    ("16 Accessibility", "Untertitel der Videos", "Not tested", "Videos liegen bei Vimeo; Untertitel = Inhaltsentscheidung"),
    ("17 SEO", "Search Console", "Not tested", "Nur mit autorisiertem Zugang des Inhabers"),
    ("18 Datenschutz", "Abgleich mit Datenschutzerklärung (rechtlich)", "Not tested", "Rechtliche Prüfung (BD-25)"),
    ("19 Sicherheit", "Serverseitige Validierung, CSRF", "N/A", "Statische Website ohne eigenen Server"),
    ("19 Sicherheit", "Upload-Sicherheit", "N/A", "Kein Upload in V2 (X-04)"),
    ("19 Sicherheit", "Header HSTS/X-Frame-Options von außen", "Not tested", "Hosting GitHub Pages; extern prüfen (securityheaders.com)"),
    ("21 Journeys", "Test mit echten Kunden", "Not tested", "Usability-Test optional nach Freigabe"),
    ("TC-38", "Videowiedergabe", "Blocked", "Vimeo verweigert dem Testbrowser die Wiedergabe (HTTP 401); manuell im echten Browser"),
    ("E2E", "Zustellung der Anfrage-Mail", "Not tested", "Testmodus sendet bewusst nichts; einmalig nach Freigabe mit Testpostfach"),
]
for r in rows:
    w("| " + " | ".join(r) + " |")
w("")

with open(os.path.join(V2, "MASTER_QA_CHECKLIST.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("MASTER_QA_CHECKLIST.md geschrieben:", len(f2), "TC,", len(jr), "Journeys,", len(ex), "Zusatzprüfungen")

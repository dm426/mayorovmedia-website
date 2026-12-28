"""Zentrale Datenquelle für Angebot, Preise und Paketmerkmale (V2).

Jede Seite, das Anfrageformular, die Preisübersicht, die strukturierten Daten und die
Konsistenzprüfung beim Bauen lesen NUR von hier. Preise nirgends sonst als Zahl eintragen:
in Texten die Platzhalter {{PRICE:2h}}, {{PRICE:4h}}, {{PRICE:8h}}, {{PRICE:photos}},
{{PRICE:from}} verwenden.

Bestätigt (README „Feste Regeln“, Startseite V1, Briefing-Tabelle):
  Kompakt 2 Std. 890 € · Halbtag 4 Std. 1.490 € · Ganztag 8 Std. 1.990 € · Foto-Zusatz 40 Fotos 400 €
  alle Preise netto, zzgl. 19 % MwSt.
Alles mit value=None ist NICHT bestätigt und erscheint als „Auf Anfrage“ (siehe BUSINESS_DECISIONS.md).
"""

VAT = 0.19

PACKAGES = [  # Reihenfolge = Anzeige
    {"key": "2h", "hours": 2, "net": 890, "res": "Full HD", "revisions": 0,
     "name": {"de": "Kompakt", "en": "Compact", "es": "Compacto"}},
    {"key": "4h", "hours": 4, "net": 1490, "res": "4K", "revisions": 2,
     "name": {"de": "Halbtag", "en": "Half day", "es": "Medio día"}},
    {"key": "8h", "hours": 8, "net": 1990, "res": "4K", "revisions": 3,
     "name": {"de": "Ganztag", "en": "Full day", "es": "Día completo"}},
]
PKG = {p["key"]: p for p in PACKAGES}
PHOTOS = {"key": "photos", "count": 40, "net": 400}
FROM = min(p["net"] for p in PACKAGES)

# Dienstleistungen des Anfrageprozesses (nur tatsächlich angebotene Leistungen, V1-Seiten)
# priced=True: Festpreis aus PACKAGES; sonst individuelle Anfrage ohne Preis.
SERVICES = [
    {"key": "eventfilm", "priced": True, "photos_included": False},
    {"key": "fotografie", "priced": False},
    {"key": "fotovideo", "priced": True, "photos_included": True},
    {"key": "konferenz", "priced": False},
    {"key": "imagefilm", "priced": False},
    {"key": "individuell", "priced": False},
    {"key": "unsicher", "priced": False},
]

# Zusatzleistungen, die auf V1 als Angebot genannt sind. Preis nur beim Foto-Zusatz bestätigt.
# "for": bei welchen Dienstleistungen die Option sinnvoll ist.
EXTRAS = [
    {"key": "photos", "net": PHOTOS["net"], "for": ["eventfilm"]},
    {"key": "hours", "net": None, "for": ["eventfilm", "fotovideo", "fotografie", "konferenz"]},
    {"key": "camera", "net": None, "for": ["eventfilm", "fotovideo", "konferenz", "imagefilm"]},
    {"key": "interviews", "net": None, "for": ["eventfilm", "fotovideo", "konferenz", "imagefilm"]},
    {"key": "subtitles", "net": None, "for": ["eventfilm", "fotovideo", "konferenz", "imagefilm"]},
    {"key": "vertical", "net": None, "for": ["eventfilm", "fotovideo", "konferenz", "imagefilm"]},
    {"key": "drone", "net": None, "for": ["eventfilm", "fotovideo", "imagefilm"]},
    {"key": "sameday", "net": None, "for": ["eventfilm", "fotovideo", "konferenz"]},
    {"key": "livestream", "net": None, "for": ["konferenz"]},
]


def de_num(n):
    return f"{n:,}".replace(",", ".")


def money(n, lang, cents=False):
    """890 → '890 €' (de/es) bzw. '€890' (en). cents=True mit zwei Nachkommastellen."""
    if cents:
        s = f"{n:,.2f}"
        s = s if lang == "en" else s.replace(",", "X").replace(".", ",").replace("X", ".")
    else:
        s = f"{int(round(n)):,}"
        s = s if lang == "en" else s.replace(",", ".")
    return "€" + s if lang == "en" else s + " €"


def gross(net):
    return round(net * (1 + VAT) + 1e-9, 2)


def allowed_amounts():
    """Alle Euro-Beträge, die irgendwo auf der Seite stehen dürfen (für die Konsistenzprüfung)."""
    nets = {p["net"] for p in PACKAGES} | {PHOTOS["net"]} | {p["net"] + PHOTOS["net"] for p in PACKAGES}
    return nets | {gross(n) for n in nets}


def js_config():
    return {"vat": VAT, "packages": [{"key": p["key"], "hours": p["hours"], "net": p["net"]} for p in PACKAGES],
            "photos": PHOTOS["net"], "services": SERVICES, "extras": EXTRAS}


def fill_prices(s, lang):
    for p in PACKAGES:
        s = s.replace("{{PRICE:%s}}" % p["key"], money(p["net"], lang))
        s = s.replace("{{PRICE:%s+p}}" % p["key"], money(p["net"] + PHOTOS["net"], lang))
        s = s.replace("{{GROSS:%s}}" % p["key"], money(gross(p["net"]), lang, True))
    s = s.replace("{{GROSS:photos}}", money(gross(PHOTOS["net"]), lang, True))
    return s.replace("{{PRICE:photos}}", money(PHOTOS["net"], lang)).replace("{{PRICE:from}}", money(FROM, lang))

#!/usr/bin/env bash
# QA-Gesamtlauf.  Aufruf:  bash run-all.sh <BASE_URL> <LABEL> [LIVE_URL]
#   BASE_URL  lokale/Test-Instanz für Funktions-, Crawl-, Responsive-, A11y-Tests (z. B. http://127.0.0.1:8101)
#   LABEL     v1 | v2   (wählt adapters/<LABEL>.js und Ausgabeordner ../TEST_EVIDENCE/<LABEL>/)
#   LIVE_URL  optional: öffentlich erreichbare URL für Lighthouse/Privacy/Security/Status-Crawl (nur lesende GETs)
# Umgebungsvariablen: EVIDENCE_DIR (Ausgabe), DOCROOT (Dateisystem-Pfad der ausgelieferten Site, für Crawl/Security),
#   DIST_DIR (V2: Prüfung „kein CNAME“ in TC-40), PERF_BASE (Lighthouse-Ziel, Standard: LIVE_URL oder BASE_URL), SKIP="perf privacy"
set -u
cd "$(dirname "$0")"
BASE_URL="${1:-${BASE_URL:-http://127.0.0.1:8101}}"
LABEL="${2:-${LABEL:-v1}}"
LIVE_URL="${3:-${LIVE_URL:-}}"
OUT="${EVIDENCE_DIR:-$(cd .. && pwd)/TEST_EVIDENCE/$LABEL}"
SKIP="${SKIP:-}"
mkdir -p "$OUT"
[ -d node_modules/axe-core ] && [ -d node_modules/lighthouse ] && [ -d node_modules/node-html-parser ] || npm install --no-audit --no-fund
if ! curl -s -o /dev/null "$BASE_URL/"; then echo "BASE_URL $BASE_URL nicht erreichbar (z. B. python3 -m http.server 8101 --directory <docroot>)"; exit 1; fi
run() { local name="$1"; shift; if [[ " $SKIP " == *" $name "* ]]; then echo "== $name übersprungen"; return; fi
  echo "== $name: $*"; local t0=$(date +%s); node "$@" > "$OUT/log-$name.txt" 2>&1; local rc=$?
  echo "   exit=$rc ($(( $(date +%s) - t0 ))s) → $OUT/log-$name.txt"; }
DR=(); [ -n "${DOCROOT:-}" ] && DR=(--docroot="$DOCROOT")
run functional    functional.js "$BASE_URL" "$LABEL" "$OUT"
run crawl         crawl.js "$BASE_URL" "$LABEL" "$OUT" "${DR[@]}"
run responsive    responsive.js "$BASE_URL" "$LABEL" "$OUT"
run a11y          a11y.js "$BASE_URL" "$LABEL" "$OUT"
if [ "$LABEL" != "v1" ]; then   # nur V2: Journeys (Briefing 21) und Zusatzprüfungen (Einwilligung/Widerruf, Querformat)
  run journeys    journeys.js "$BASE_URL" "$LABEL" "$OUT"
  run extra       extra-checks.js "$BASE_URL" "$LABEL" "$OUT"
fi
PB="${PERF_BASE:-${LIVE_URL:-$BASE_URL}}"
run perf          perf.js "$PB" "$LABEL" "$OUT"
if [ -n "$LIVE_URL" ]; then
  run crawl-live  crawl.js "$LIVE_URL" "$LABEL" "$OUT" --mode=status --delay=200
  run privacy     privacy.js "$LIVE_URL" "$LABEL" "$OUT"
  run security    security-passive.js "$LIVE_URL" "$LABEL" "$OUT" "${DR[@]}"
else
  run privacy     privacy.js "$BASE_URL" "$LABEL" "$OUT"
  run security    security-passive.js "$BASE_URL" "$LABEL" "$OUT" "${DR[@]}"
fi
echo "Fertig. Ergebnisse: $OUT"

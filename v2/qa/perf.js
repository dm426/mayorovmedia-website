#!/usr/bin/env node
// Lighthouse-LABORMESSUNG (keine Felddaten/CrUX). INP ist eine Feldmetrik → TBT dient als Labor-Proxy.
// Aufruf: node perf.js <BASE_URL> <LABEL> [EVIDENCE_DIR] [--pages=file.json] [--runs=2] [--forms=mobile,desktop] [--suffix=-live]
// Läuft gegen beliebige Basis-URL (live oder lokal). Lokale Werte sind NICHT mit GitHub-Pages-Hosting vergleichbar (TTFB, Kompression, CDN).
'use strict';
const path = require('path');
const fs = require('fs');
const { spawnSync } = require('child_process');
const C = require('./lib/common');
const PAGES = require('./config/pages');

const { base, label, out, flags } = C.parseArgs();
const pages = C.loadPages(flags, PAGES.perf);
const RUNS = +(flags.runs || 2);
const FORMS = String(flags.forms || 'mobile,desktop').split(',');
const SUFFIX = flags.suffix !== undefined ? flags.suffix : (C.isLocal(base) ? '-local' : '-live');
const LH = path.join(__dirname, 'node_modules', '.bin', 'lighthouse');
const LHVER = require('lighthouse/package.json').version;
const chrome = C.chromePath();
const rawDir = path.join(out, 'lighthouse' + SUFFIX);
fs.mkdirSync(rawDir, { recursive: true });
const slug = (p) => (p.replace(/^\/|\/$/g, '').replace(/[^a-z0-9]+/gi, '_') || 'home');
const median = (a) => { const s = a.filter((x) => x !== null && x !== undefined && !Number.isNaN(x)).sort((x, y) => x - y); if (!s.length) return null; const m = Math.floor(s.length / 2); return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };

function runLH(url, form, i) {
  const outFile = path.join(rawDir, `${slug(new URL(url).pathname)}_${form}_${i}.json`);
  const chromeFlags = ['--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage'];
  if (!C.isLocal(url) && C.proxyOpt()) chromeFlags.push('--proxy-server=' + C.proxyOpt().server);
  // Tracker im Labor blockieren? Nein – Erstbesuch ohne Einwilligung lädt ohnehin kein GA. Formular-API wird nicht aufgerufen.
  const argv = [url, '--output=json', `--output-path=${outFile}.full`, '--quiet', '--only-categories=performance,accessibility,best-practices,seo', `--chrome-flags=${chromeFlags.join(' ')}`, '--max-wait-for-load=60000'];
  if (form === 'desktop') argv.push('--preset=desktop');
  const t0 = Date.now();
  const r = spawnSync(LH, argv, { env: { ...process.env, CHROME_PATH: chrome }, encoding: 'utf8', timeout: 240000 });
  if (r.status !== 0 || !fs.existsSync(outFile + '.full')) return { error: (r.stderr || r.error || 'exit ' + r.status).toString().slice(-300) };
  const j = JSON.parse(fs.readFileSync(outFile + '.full', 'utf8'));
  fs.unlinkSync(outFile + '.full');
  const a = j.audits, cat = j.categories;
  const n = (k) => (a[k] && typeof a[k].numericValue === 'number' ? a[k].numericValue : null);
  const m = {
    perf: cat.performance && cat.performance.score !== null ? Math.round(cat.performance.score * 100) : null,
    a11y: cat.accessibility ? Math.round(cat.accessibility.score * 100) : null,
    bp: cat['best-practices'] ? Math.round(cat['best-practices'].score * 100) : null,
    seo: cat.seo ? Math.round(cat.seo.score * 100) : null,
    LCP: n('largest-contentful-paint'), CLS: n('cumulative-layout-shift'), TBT: n('total-blocking-time'), FCP: n('first-contentful-paint'), SI: n('speed-index'),
    TTFB: n('server-response-time'), bytes: n('total-byte-weight'), requests: a['network-requests'] && a['network-requests'].details ? a['network-requests'].details.items.length : null,
    lcpElement: (() => { const d = a['largest-contentful-paint-element'] && a['largest-contentful-paint-element'].details; if (!d) return null; const find = (o) => { if (!o || typeof o !== 'object') return null; if (o.type === 'node' && (o.snippet || o.selector)) return `${o.selector || ''} ${o.snippet || ''}`.slice(0, 220); for (const v of Object.values(o)) { const r = find(v); if (r) return r; } return null; }; return find(d); })(),
    failedAudits: Object.values(a).filter((x) => x.score !== null && x.score < 0.9 && x.scoreDisplayMode !== 'informative' && x.scoreDisplayMode !== 'notApplicable' && x.scoreDisplayMode !== 'manual').map((x) => x.id),
    lhVersion: j.lighthouseVersion, userAgent: j.environment && j.environment.hostUserAgent, warnings: j.runWarnings, secs: Math.round((Date.now() - t0) / 1000),
  };
  C.writeJSON(outFile, { url, form, run: i, ...m });
  return m;
}

(async () => {
  const rows = [];
  for (const p of pages) {
    for (const form of FORMS) {
      const runs = [];
      for (let i = 1; i <= RUNS; i++) {
        const r = runLH(base + p, form, i);
        runs.push(r);
        console.log(`${p} ${form} #${i}: ${r.error ? 'ERROR ' + r.error : `perf ${r.perf} LCP ${Math.round(r.LCP)} CLS ${r.CLS && r.CLS.toFixed(3)} TBT ${Math.round(r.TBT)} TTFB ${Math.round(r.TTFB)} req ${r.requests} ${Math.round(r.bytes / 1024)}KB`}`);
        if (!C.isLocal(base)) await C.sleep(1500);
      }
      const ok = runs.filter((r) => !r.error);
      const med = {}; for (const k of ['perf', 'a11y', 'bp', 'seo', 'LCP', 'CLS', 'TBT', 'FCP', 'SI', 'TTFB', 'bytes', 'requests']) med[k] = median(ok.map((r) => r[k]));
      rows.push({ page: p, form, runs: ok.length, errors: runs.filter((r) => r.error).map((r) => r.error), ...med, failedAudits: [...new Set(ok.flatMap((r) => r.failedAudits))], lcpElement: ok[0] && ok[0].lcpElement });
    }
  }
  const meta = { suite: 'perf', type: 'LAB (Lighthouse, simuliertes Throttling)', base, label, date: new Date().toISOString(), lighthouse: LHVER, chrome, runs: RUNS, forms: FORMS, note: 'Labordaten, keine Felddaten. INP nicht messbar (Feldmetrik) → TBT als Labor-Proxy. Netzwerkpfad über Egress-Proxy der Testumgebung: TTFB/LCP gegenüber echten Nutzern tendenziell erhöht. Median aus ' + RUNS + ' Läufen.' };
  C.writeJSON(path.join(out, `perf${SUFFIX}.json`), { meta, rows });
  const f = (v, d = 0) => (v === null || v === undefined ? '–' : (+v).toFixed(d));
  const md = `# Performance (LABOR) – ${label}\n\n${base} · ${meta.date} · Lighthouse ${LHVER} · ${meta.note}\n\n` + C.mdTable(rows, [
    { key: 'page', title: 'Seite' }, { key: 'form', title: 'Profil' }, { key: 'perf', title: 'Perf' }, { key: 'LCP', title: 'LCP ms', fmt: (r) => f(r.LCP) }, { key: 'CLS', fmt: (r) => f(r.CLS, 3) }, { key: 'TBT', title: 'TBT ms', fmt: (r) => f(r.TBT) }, { key: 'FCP', title: 'FCP ms', fmt: (r) => f(r.FCP) }, { key: 'TTFB', title: 'TTFB ms', fmt: (r) => f(r.TTFB) }, { key: 'bytes', title: 'KB', fmt: (r) => f(r.bytes / 1024) }, { key: 'requests', title: 'Req' }, { key: 'a11y', title: 'A11y' }, { key: 'bp', title: 'BP' }, { key: 'seo', title: 'SEO' }, { key: 'runs', title: 'Läufe' }]) +
    '\n## Audits < 0,9 (Vereinigung über Läufe)\n\n' + rows.map((r) => `- ${r.page} ${r.form}: ${r.failedAudits.join(', ') || '–'}${r.errors.length ? ' · FEHLER: ' + r.errors.join(' | ') : ''}`).join('\n') + '\n';
  fs.writeFileSync(path.join(out, `perf${SUFFIX}.md`), md);
  console.log('done');
})();

#!/usr/bin/env node
// Passive Sicherheitsprüfung (nur GET, keine Angriffe): Header, TLS, Mixed Content, öffentliche Schlüssel im Quelltext,
// externe Skripte ohne SRI, target=_blank ohne rel=noopener, sensible Dateien im Docroot (lokal, optional --docroot).
// Aufruf: node security-passive.js <BASE_URL> <LABEL> [EVIDENCE_DIR] [--pages=file.json] [--docroot=../../docs]
'use strict';
const path = require('path');
const fs = require('fs');
const C = require('./lib/common');
const PAGES = require('./config/pages');
const { parse } = require('node-html-parser');

const { base, label, out, flags } = C.parseArgs({ base: 'https://mayorovmedia.com' });
const pages = C.loadPages(flags, PAGES.security);
const SUFFIX = C.isLocal(base) ? '-local' : '';
const HDR = ['strict-transport-security', 'content-security-policy', 'x-frame-options', 'referrer-policy', 'permissions-policy', 'x-content-type-options', 'cross-origin-opener-policy', 'server', 'x-powered-by'];
const KEY_PATTERNS = [
  { name: 'web3forms access key (JSON "key")', re: /"key"\s*:\s*"([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})"/i },
  { name: 'web3forms access_key Feld', re: /name=["']access_key["'][^>]*value=["']([^"']+)/i },
  { name: 'Google API key', re: /AIza[0-9A-Za-z_-]{35}/ },
  { name: 'Stripe live key', re: /sk_live_[0-9a-zA-Z]{20,}/ },
  { name: 'Private key block', re: /-----BEGIN [A-Z ]*PRIVATE KEY-----/ },
  { name: 'GA Measurement ID (öffentlich, erwartbar)', re: /G-[A-Z0-9]{8,12}/ },
];
const mask = (s) => (s.length > 10 ? s.slice(0, 4) + '…' + s.slice(-4) : '…');

(async () => {
  const api = await C.playwright.request.newContext({ proxy: C.isLocal(base) ? undefined : C.proxyOpt() });
  const rows = []; const findings = [];
  const add = (sev, title, detail) => findings.push({ sev, title, detail });
  for (const p of pages) {
    await C.sleep(C.isLocal(base) ? 0 : 300);
    const r = await api.get(base + p, { maxRedirects: 0 });
    const h = r.headers(); const body = await r.text();
    const doc = parse(body);
    const hdr = Object.fromEntries(HDR.map((k) => [k, h[k] || null]));
    const metaCsp = doc.querySelector('meta[http-equiv="Content-Security-Policy"]');
    const metaRef = doc.querySelector('meta[name="referrer"]');
    const extScripts = doc.querySelectorAll('script[src]').map((s) => ({ src: s.getAttribute('src'), integrity: s.getAttribute('integrity') })).filter((s) => /^https?:\/\//.test(s.src) && !s.src.startsWith(base));
    const plainScriptTags = doc.querySelectorAll('script[type="text/plain"][src]').map((s) => s.getAttribute('src'));
    const blank = doc.querySelectorAll('a[target="_blank"]').filter((a) => !/noopener|noreferrer/.test(a.getAttribute('rel') || '')).map((a) => a.getAttribute('href'));
    const mixed = [...body.matchAll(/(src|href|action)=["'](http:\/\/[^"']+)/g)].map((m) => m[2]);
    const keys = KEY_PATTERNS.map((k) => { const m = k.re.exec(body); return m ? { name: k.name, value: mask(m[1] || m[0]) } : null; }).filter(Boolean);
    const forms = doc.querySelectorAll('form').map((f) => ({ action: f.getAttribute('action'), method: f.getAttribute('method') }));
    rows.push({ page: p, status: r.status(), headers: hdr, metaCsp: metaCsp ? metaCsp.getAttribute('content') : null, metaReferrer: metaRef ? metaRef.getAttribute('content') : null, extScripts, plainScriptTags, blankNoopener: blank, mixed, keys, forms });
  }
  // TLS-Details (Browser)
  let tls = null;
  if (!C.isLocal(base)) {
    const b = await C.launch(); const pg = await b.newPage(); const resp = await pg.goto(base + '/', { waitUntil: 'domcontentloaded' });
    const sd = await resp.securityDetails(); tls = sd ? { protocol: sd.protocol, issuer: sd.issuer, subject: sd.subjectName, validTo: sd.validTo ? new Date(sd.validTo * 1000).toISOString().slice(0, 10) : null } : null;
    await b.close();
    const httpR = await api.get(base.replace('https://', 'http://') + '/', { maxRedirects: 0 }).catch(() => null);
    if (httpR) rows.httpRedirect = `${httpR.status()} → ${httpR.headers().location || '-'}`;
  }
  // Auswertung
  const first = rows[0] || { headers: {} };
  const missing = HDR.slice(0, 7).filter((k) => !rows.every((r) => r.headers[k]));
  for (const k of missing) {
    const sev = { 'content-security-policy': 'medium', 'strict-transport-security': 'medium', 'x-frame-options': 'low', 'referrer-policy': 'low', 'permissions-policy': 'low', 'x-content-type-options': 'low', 'cross-origin-opener-policy': 'info' }[k];
    const meta = k === 'content-security-policy' && rows.some((r) => r.metaCsp) ? ' (teilweise per <meta> gesetzt)' : (k === 'referrer-policy' && rows.some((r) => r.metaReferrer) ? ` (per <meta name=referrer>: ${rows.find((r) => r.metaReferrer).metaReferrer})` : '');
    add(sev, `Header fehlt: ${k}`, `auf ${rows.filter((r) => !r.headers[k]).length}/${rows.length} geprüften Seiten${meta}${k === 'x-frame-options' ? ' – Clickjacking-Schutz nur via CSP frame-ancestors möglich (nicht per <meta>); GitHub Pages erlaubt keine eigenen Header' : ''}`);
  }
  if (first.headers['strict-transport-security']) add('info', 'HSTS', first.headers['strict-transport-security']);
  const keyHits = [...new Set(rows.flatMap((r) => r.keys.filter((k) => !/GA Measurement/.test(k.name)).map((k) => `${k.name}: ${k.value}`)))];
  for (const k of keyHits) add('medium', 'Öffentlich einsehbarer Formular-Schlüssel im Quelltext', `${k} (auf ${rows.filter((r) => r.keys.some((x) => `${x.name}: ${x.value}` === k)).length} Seiten) – erlaubt Dritten, Anfragen im Namen der Site an das Postfach zu senden (Spam-Risiko); bei web3forms technisch so vorgesehen, Domain-Beschränkung im web3forms-Konto prüfen. NICHT verwendet.`);
  const noSri = [...new Set(rows.flatMap((r) => r.extScripts.filter((s) => !s.integrity).map((s) => s.src)))];
  for (const s of noSri) add('low', 'Externes Skript ohne SRI', s);
  const blank = [...new Set(rows.flatMap((r) => r.blankNoopener))];
  if (blank.length) add('low', 'target=_blank ohne rel=noopener', blank.join(', ')); else add('info', 'target=_blank', 'alle mit rel=noopener oder keine vorhanden');
  const mixed = [...new Set(rows.flatMap((r) => r.mixed))];
  add(mixed.length ? 'high' : 'info', 'Mixed Content (http://-Ressourcen)', mixed.join(', ') || 'keine');
  if (tls) add('info', 'TLS', /proxy|interception/i.test(tls.issuer) ? `NICHT AUSSAGEKRÄFTIG: TLS wird in der Testumgebung von einem Egress-Proxy neu terminiert (Aussteller „${tls.issuer}“). Zertifikat/Protokoll des Origins extern prüfen (z. B. SSL Labs).` : `${tls.protocol}, Aussteller ${tls.issuer}, gültig bis ${tls.validTo}`);
  if (!C.isLocal(base) && process.env.HTTPS_PROXY) add('info', 'Messweg', 'Header über den Egress-Proxy der Testumgebung beobachtet. Ein Entfernen von Headern durch den Proxy ist nicht ausgeschlossen → fehlende Header (insb. HSTS) extern gegenprüfen (z. B. securityheaders.com / curl außerhalb).');
  // Docroot: sensible Dateien
  if (flags.docroot) {
    const root = path.resolve(flags.docroot); const hits = [];
    const walk = (d) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const fp = path.join(d, e.name); if (e.isDirectory()) { if (e.name === '.git') hits.push(fp); else walk(fp); } else if (/(\.env|\.key|\.pem|key\.txt|secret|credentials|\.py|\.bak|\.sql|\.zip|\.docx)$/i.test(e.name)) hits.push(path.relative(root, fp)); } };
    walk(root);
    add(hits.length ? 'medium' : 'info', 'Sensible Dateien im veröffentlichten Docroot', hits.join(', ') || `keine (${root})`);
  }
  const meta = { suite: 'security-passive', base, label, date: new Date().toISOString(), note: 'Nur passive GETs; keine Angriffe, kein Scannen von Pfaden.', tls, httpRedirect: rows.httpRedirect || null };
  C.writeJSON(path.join(out, `security-passive${SUFFIX}.json`), { meta, findings, rows });
  const order = { high: 0, medium: 1, low: 2, info: 3 };
  findings.sort((a, b) => order[a.sev] - order[b.sev]);
  const md = `# Passive Sicherheitsprüfung – ${label}\n\n${base} · ${meta.date} · ${meta.note}\n\n## Befunde\n\n` + C.mdTable(findings, [{ key: 'sev', title: 'Schwere' }, { key: 'title', title: 'Befund' }, { key: 'detail', title: 'Detail' }]) +
    '\n## Header je Seite\n\n' + C.mdTable(rows, [{ key: 'page' }, { key: 'status' }, ...HDR.map((k) => ({ key: k, title: k, fmt: (r) => r.headers[k] ? String(r.headers[k]).slice(0, 60) : '–' }))]);
  fs.writeFileSync(path.join(out, `security-passive${SUFFIX}.md`), md);
  console.log(md);
  await api.dispose();
})();

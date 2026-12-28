#!/usr/bin/env node
// SEO-/Link-Crawler. Aufruf:
//   node crawl.js <BASE_URL> <LABEL> [EVIDENCE_DIR] [--mode=full|status] [--delay=ms] [--max=500] [--canonical-origin=https://mayorovmedia.com] [--suffix=-live]
// full:   Status, Redirects, Links/Anker, Title/Description, H1, Canonical, hreflang, lang, robots, OG, JSON-LD, alt, Orphans, Sitemap
// status: nur Status/Redirect-Ketten (für die Live-Site: sequenziell, Standard 200 ms Pause)
'use strict';
const path = require('path');
const fs = require('fs');
const C = require('./lib/common');
const { parse } = require('node-html-parser');

const { base, label, out, flags } = C.parseArgs();
const MODE = flags.mode || 'full';
const DELAY = flags.delay !== undefined ? +flags.delay : (C.isLocal(base) ? 0 : 200);
const MAX = +(flags.max || 600);
const CANON = (flags['canonical-origin'] || 'https://mayorovmedia.com').replace(/\/$/, '');
const SUFFIX = flags.suffix || (C.isLocal(base) ? '' : '-live');

const toLocal = (u) => u.startsWith(CANON) ? base + u.slice(CANON.length) : u;
const pathOf = (u) => { try { const x = new URL(u); return x.pathname + x.search; } catch (e) { return u; } };
const internal = (u) => u.startsWith(base) || u.startsWith(CANON);

(async () => {
  const api = await C.playwright.request.newContext({ proxy: C.isLocal(base) ? undefined : C.proxyOpt(), ignoreHTTPSErrors: false, extraHTTPHeaders: { 'User-Agent': 'Mozilla/5.0 (QA-Crawler; read-only)' } });
  const fetchOne = async (url) => {
    const chain = []; let cur = url;
    for (let i = 0; i < 8; i++) {
      if (DELAY) await C.sleep(DELAY);
      let r;
      try { r = await api.get(cur, { maxRedirects: 0, timeout: 20000 }); } catch (e) { return { url, status: 0, error: String(e).slice(0, 120), chain }; }
      const st = r.status();
      if (st >= 300 && st < 400 && r.headers().location) { const nxt = new URL(r.headers().location, cur).href; chain.push({ from: cur, status: st, to: nxt }); cur = nxt; continue; }
      const ct = r.headers()['content-type'] || '';
      return { url, final: cur, status: st, chain, ct, body: /html/.test(ct) ? await r.text() : null, headers: r.headers() };
    }
    return { url, status: 'redirect-loop', chain };
  };

  // Sitemap
  const sm = await fetchOne(base + '/sitemap.xml');
  const smText = sm.status === 200 ? (sm.body || await (await api.get(base + '/sitemap.xml')).text()) : '';
  const sitemapUrls = [...smText.matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/g)].map((m) => m[1]);
  const robots = await fetchOne(base + '/robots.txt');

  const queue = [base + '/', ...sitemapUrls.map(toLocal)];
  const seen = new Set(); const pages = {}; const linkGraph = {}; const assets = new Set(); const anchorsWanted = [];
  while (queue.length && Object.keys(pages).length < MAX) {
    const u = queue.shift().split('#')[0];
    if (seen.has(u)) continue; seen.add(u);
    const r = await fetchOne(u);
    const p = { url: pathOf(u), status: r.status, chain: r.chain.map((c) => `${pathOf(c.from)} ${c.status}→ ${c.to.startsWith(base) ? pathOf(c.to) : c.to}`), ct: r.ct, error: r.error };
    pages[u] = p;
    if (!r.body) continue;
    const doc = parse(r.body, { comment: false });
    const links = doc.querySelectorAll('a[href]').map((a) => a.getAttribute('href'));
    linkGraph[u] = [];
    for (const h of links) {
      if (/^(mailto|tel|javascript):/i.test(h)) continue;
      let abs; try { abs = new URL(h, r.final || u).href; } catch (e) { continue; }
      if (!internal(abs)) continue;
      abs = toLocal(abs);
      const [noHash, hash] = abs.split('#');
      linkGraph[u].push(noHash);
      if (hash) anchorsWanted.push({ from: p.url, target: noHash, hash });
      if (!seen.has(noHash)) queue.push(noHash);
    }
    if (MODE !== 'full') continue;
    doc.querySelectorAll('img[src], script[src], link[href]').forEach((e) => {
      const rel = (e.getAttribute('rel') || '').toLowerCase();
      if (e.tagName === 'LINK' && !/stylesheet|icon|preload|manifest/.test(rel)) return;
      const s = e.getAttribute('src') || e.getAttribute('href'); try { const a = new URL(s, u).href; if (a.startsWith(base)) assets.add(a); } catch (er) {}
    });
    const meta = (n, attr = 'name') => { const m = doc.querySelector(`meta[${attr}="${n}"]`); return m ? m.getAttribute('content') : null; };
    const ld = doc.querySelectorAll('script[type="application/ld+json"]').map((s) => { try { const j = JSON.parse(s.text); return { ok: true, types: JSON.stringify(j).match(/"@type":\s*"([^"]+)"/g)?.map((x) => x.split('"')[3]) || [] }; } catch (e) { return { ok: false, err: String(e).slice(0, 80) }; } });
    Object.assign(p, {
      lang: doc.querySelector('html')?.getAttribute('lang') || null,
      title: doc.querySelector('title')?.text.trim() || null,
      description: meta('description'),
      h1: doc.querySelectorAll('h1').length,
      canonical: doc.querySelector('link[rel="canonical"]')?.getAttribute('href') || null,
      robots: meta('robots'),
      hreflang: doc.querySelectorAll('link[rel="alternate"][hreflang]').map((l) => ({ lang: l.getAttribute('hreflang'), href: l.getAttribute('href') })),
      og: { title: meta('og:title', 'property'), description: meta('og:description', 'property'), image: meta('og:image', 'property'), url: meta('og:url', 'property'), type: meta('og:type', 'property') },
      jsonld: ld,
      imgNoAlt: doc.querySelectorAll('img').filter((i) => i.getAttribute('alt') === undefined || i.getAttribute('alt') === null).map((i) => i.getAttribute('src')),
      imgEmptyAlt: doc.querySelectorAll('img').filter((i) => i.getAttribute('alt') === '').length,
      ids: doc.querySelectorAll('[id]').map((e) => e.getAttribute('id')).concat(doc.querySelectorAll('a[name]').map((e) => e.getAttribute('name'))),
      mixed: (r.body.match(/(src|href)="http:\/\/[^"]+"/g) || []).slice(0, 5),
    });
  }

  const issues = [];
  const add = (sev, type, url, detail) => issues.push({ sev, type, url, detail });
  const P = Object.values(pages);
  for (const p of P) {
    if (p.status !== 200) add('high', 'Status ≠ 200', p.url, `${p.status}${p.error ? ' ' + p.error : ''}`);
    if (p.chain.length > 1) add('medium', 'Redirect-Kette', p.url, p.chain.join(' | '));
    else if (p.chain.length === 1) add('info', 'Redirect', p.url, p.chain[0]);
  }
  // Defekte interne Links
  const linkedFrom = {};
  for (const [from, tos] of Object.entries(linkGraph)) for (const t of tos) (linkedFrom[t] = linkedFrom[t] || new Set()).add(pathOf(from));
  for (const [t, froms] of Object.entries(linkedFrom)) { const p = pages[t]; if (p && p.status !== 200 && !(p.chain.length && p.status === 200)) add('high', 'Defekter interner Link', p.url, `Status ${p.status}, verlinkt von ${[...froms].slice(0, 5).join(', ')}`); }

  if (MODE === 'full') {
    // Parameter-Varianten (?paket=…) mit Canonical auf die parameterlose URL gelten als Duplikat-frei
    P.forEach((p) => { if (p.url.includes('?') && p.canonical && pathOf(p.canonical) === p.url.split('?')[0]) p.variant = true; });
    const html = P.filter((p) => p.status === 200 && /html/.test(p.ct || '') && !p.variant);
    const variants = P.filter((p) => p.variant).map((p) => p.url);
    if (variants.length) add('info', 'Parameter-Varianten mit korrektem Canonical (von Duplikat-/hreflang-Prüfung ausgenommen)', variants.join(', '), '');
    const dup = (k) => { const m = {}; html.forEach((p) => { if (p[k]) (m[p[k]] = m[p[k]] || []).push(p.url); }); return Object.entries(m).filter(([, v]) => v.length > 1); };
    for (const p of html) {
      const is404 = /404/.test(p.url);
      if (!p.title) add('high', 'Title fehlt', p.url, ''); else if (p.title.length > 65 || p.title.length < 25) add('low', 'Title-Länge', p.url, `${p.title.length} Zeichen: ${p.title}`);
      if (!p.description) add(is404 ? 'info' : 'medium', 'Description fehlt', p.url, ''); else if (p.description.length > 165 || p.description.length < 70) add('low', 'Description-Länge', p.url, `${p.description.length} Zeichen`);
      if (p.h1 !== 1) add('medium', 'H1-Anzahl ≠ 1', p.url, String(p.h1));
      if (!p.canonical) add(is404 ? 'info' : 'medium', 'Canonical fehlt', p.url, '');
      else { const cp = pathOf(p.canonical); if (cp !== p.url.split('?')[0]) add('medium', 'Canonical nicht selbstreferenzierend', p.url, p.canonical); }
      if (!p.lang) add('high', 'lang-Attribut fehlt', p.url, '');
      if (/noindex/i.test(p.robots || '')) add('info', 'noindex', p.url, p.robots);
      const ogMiss = Object.entries(p.og).filter(([k, v]) => !v && k !== 'type').map(([k]) => k);
      if (ogMiss.length) add(is404 ? 'info' : 'low', 'OG-Tags fehlen', p.url, ogMiss.join(', '));
      if (p.jsonld.some((j) => !j.ok)) add('high', 'JSON-LD ungültig', p.url, p.jsonld.filter((j) => !j.ok).map((j) => j.err).join('; '));
      if (p.imgNoAlt.length) add('medium', 'Bild ohne alt-Attribut', p.url, p.imgNoAlt.slice(0, 5).join(', '));
      if (p.mixed.length) add('high', 'http://-Ressource (Mixed Content)', p.url, p.mixed.join(' '));
      // hreflang-Reziprozität
      for (const h of p.hreflang) {
        const tgt = toLocal(h.href); const tp = pages[tgt];
        if (!tp) { add('medium', 'hreflang-Ziel nicht gecrawlt', p.url, `${h.lang} → ${h.href}`); continue; }
        if (tp.status !== 200) { add('high', 'hreflang-Ziel ≠ 200', p.url, `${h.lang} → ${h.href} (${tp.status})`); continue; }
        if (tp.hreflang && !tp.hreflang.some((b) => pathOf(b.href) === p.url)) add('medium', 'hreflang nicht reziprok', p.url, `${h.lang} → ${tp.url} verweist nicht zurück`);
      }
      if (p.hreflang.length && !p.hreflang.some((h) => pathOf(h.href) === p.url)) add('low', 'hreflang ohne Selbstreferenz', p.url, '');
    }
    for (const [t, us] of dup('title')) add('medium', 'Doppelter Title', us.join(', '), t);
    for (const [t, us] of dup('description')) add('medium', 'Doppelte Description', us.join(', '), t.slice(0, 80));
    // Anker
    for (const a of anchorsWanted) {
      const tp = pages[a.target]; if (!tp || !tp.ids) continue;
      if (a.hash && !tp.ids.includes(decodeURIComponent(a.hash)) && a.hash !== 'open_preferences_center' && a.hash !== '') add('medium', 'Anker fehlt', a.from, `#${a.hash} auf ${tp.url}`);
    }
    // Assets
    for (const a of assets) { const r = await fetchOne(a); if (r.status !== 200) add('high', 'Defekte Ressource', pathOf(a), String(r.status)); }
  }
  // Sitemap-Prüfungen
  const smLocal = sitemapUrls.map(toLocal);
  for (const s of smLocal) {
    const p = pages[s];
    if (!p) { add('medium', 'Sitemap-URL nicht gecrawlt', pathOf(s), ''); continue; }
    if (p.status !== 200 || p.chain.length) add('high', 'Sitemap-URL nicht 200/direkt', p.url, `${p.status} ${p.chain.join(' | ')}`);
    if (/noindex/i.test(p.robots || '')) add('high', 'Sitemap-URL mit noindex', p.url, p.robots);
    if (!linkedFrom[s] || ![...linkedFrom[s]].some((f) => f !== p.url)) add('medium', 'Orphan (in Sitemap, nicht intern verlinkt)', p.url, '');
  }
  const notInSitemap = P.filter((p) => !p.variant && p.status === 200 && /html/.test(p.ct || '') && !smLocal.includes(base + p.url) && !/404/.test(p.url) && MODE === 'full' && !/noindex/i.test(p.robots || '')).map((p) => p.url);
  for (const u of notInSitemap) add('info', 'Indexierbare Seite nicht in Sitemap', u, '');

  // Optional: Dateien im Docroot, die der Crawl nicht erreicht hat (--docroot=../../docs bzw. ../dist)
  if (flags.docroot) {
    const root = path.resolve(flags.docroot); const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => e.isDirectory() ? walk(path.join(d, e.name)) : (e.name.endsWith('.html') ? [path.join(d, e.name)] : []));
    for (const f of walk(root)) {
      const rel = '/' + path.relative(root, f).replace(/index\.html$/, '').replace(/\\/g, '/');
      if (pages[base + rel] || rel === '/404.html') continue;
      const txt = fs.readFileSync(f, 'utf8');
      const refresh = /http-equiv="refresh"[^>]*url=([^"]+)"/i.exec(txt);
      add(refresh ? 'info' : 'medium', refresh ? 'Nicht verlinkter Weiterleitungs-Stub (meta refresh)' : 'Nicht verlinkte HTML-Datei im Docroot', rel, refresh ? '→ ' + refresh[1] + ' (Client-Redirect statt 301)' : '');
    }
  }

  // Live-Zusatz: http→https, www→apex
  const extra = [];
  if (!C.isLocal(base) && MODE === 'status') {
    const host = new URL(base).host;
    for (const u of [`http://${host}/`, `https://www.${host}/`, `http://www.${host}/`, base + '/buchen', base + '/does-not-exist-qa/']) {
      const r = await fetchOne(u); extra.push({ url: u, status: r.status, chain: r.chain.map((c) => `${c.status}→ ${c.to}`) });
    }
  }

  const counts = issues.reduce((m, i) => (m[i.sev] = (m[i.sev] || 0) + 1, m), {});
  const statusDist = P.reduce((m, p) => (m[p.status] = (m[p.status] || 0) + 1, m), {});
  const meta = { suite: 'crawl', mode: MODE, base, label, date: new Date().toISOString(), pages: P.length, sitemapUrls: sitemapUrls.length, robots: robots.status === 200 ? robots.body || 'ok' : robots.status, delayMs: DELAY, statusDist, issueCounts: counts };
  const file = `seo-crawl${SUFFIX}`;
  C.writeJSON(path.join(out, file + '.json'), { meta, issues, extra, pages: P.map((p) => { const { ids, ...rest } = p; return rest; }) });
  const order = { high: 0, medium: 1, low: 2, info: 3 };
  issues.sort((a, b) => order[a.sev] - order[b.sev] || a.type.localeCompare(b.type));
  const grouped = {}; issues.forEach((i) => { (grouped[i.sev + ' · ' + i.type] = grouped[i.sev + ' · ' + i.type] || []).push(i); });
  let md = `# Crawl (${MODE}) – ${label}\n\nBasis: ${base} · ${meta.date} · ${P.length} URLs · Sitemap ${sitemapUrls.length} URLs · Pause ${DELAY} ms\n\nStatusverteilung: ${JSON.stringify(statusDist)} · Befunde: ${JSON.stringify(counts)}\n\n`;
  md += '## Befunde nach Typ\n\n' + C.mdTable(Object.entries(grouped).map(([k, v]) => ({ k, n: v.length, ex: v.slice(0, 4).map((i) => i.url + (i.detail ? ` (${i.detail})` : '')).join('; ') })), [{ key: 'k', title: 'Schwere · Typ' }, { key: 'n', title: 'Anzahl' }, { key: 'ex', title: 'Beispiele' }]);
  if (extra.length) md += '\n## Host-/Protokoll-Weiterleitungen\n\n' + C.mdTable(extra, [{ key: 'url' }, { key: 'status' }, { key: 'chain', fmt: (r) => r.chain.join(' | ') }]);
  fs.writeFileSync(path.join(out, file + '.md'), md);
  console.log(md.split('\n').slice(0, 40).join('\n'));
  await api.dispose();
})();

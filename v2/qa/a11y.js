#!/usr/bin/env node
// Barrierefreiheit: axe-core (WCAG 2.0/2.1/2.2 A+AA) + skriptbasierte Prüfungen.
// Aufruf: node a11y.js <BASE_URL> <LABEL> [EVIDENCE_DIR] [--pages=file.json] [--adapter=adapters/v1.js]
// Hinweis: Automatisierte Prüfung findet nur einen Teil der WCAG-Probleme (Schätzung 30–50 %); manuelle Prüfung mit Screenreader bleibt nötig.
'use strict';
const path = require('path');
const fs = require('fs');
const C = require('./lib/common');
const PAGES = require('./config/pages');

const { base, label, out, flags } = C.parseArgs();
const adapter = require(path.resolve(__dirname, flags.adapter || `adapters/${label}.js`));
const pages = C.loadPages(flags, PAGES.a11y);
const AXE_SRC = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const AXE_VER = require('axe-core/package.json').version;
const TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];

async function runAxe(page) {
  await page.addScriptTag({ content: AXE_SRC });
  return page.evaluate(async (tags) => {
    const r = await window.axe.run(document, { runOnly: { type: 'tag', values: tags }, resultTypes: ['violations', 'incomplete'] });
    const map = (v) => ({ id: v.id, impact: v.impact, help: v.help, tags: v.tags.filter((t) => /wcag\d/.test(t)), nodes: v.nodes.length, targets: v.nodes.slice(0, 5).map((n) => n.target.join(' ')), summary: (v.nodes[0] && v.nodes[0].failureSummary || '').slice(0, 200) });
    return { violations: r.violations.map(map), incomplete: r.incomplete.map(map) };
  }, TAGS);
}

(async () => {
  const browser = await C.launch();
  const axeRes = [];
  for (const p of pages) {
    const ctx = await browser.newContext({ bypassCSP: true, viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, locale: 'de-DE' });
    await C.guardContext(ctx, {});
    const page = await ctx.newPage();
    try {
      await page.goto(base + p, { waitUntil: 'load' });
      await page.waitForTimeout(1200);
      // 1. Zustand mit Cookie-Banner (Erstbesuch), 2. nach Ablehnen
      const first = await runAxe(page);
      await C.rejectConsent(page, 2500); await page.waitForTimeout(300);
      const res = await runAxe(page);
      const bannerOnly = first.violations.filter((v) => !res.violations.some((x) => x.id === v.id && x.nodes >= v.nodes));
      axeRes.push({ page: p, state: 'nach Cookie-Ablehnung', ...res, bannerExtra: bannerOnly });
      console.log(p, 'violations', res.violations.map((v) => `${v.id}(${v.nodes})`).join(' '), bannerOnly.length ? '| +Banner: ' + bannerOnly.map((v) => v.id).join(',') : '');
    } catch (e) { axeRes.push({ page: p, error: String(e).slice(0, 150) }); }
    await ctx.close();
  }
  // Buchungsseite in „offenem“ Zustand: Paket gewählt, Fotos an, leeres Absenden (Fehlerzustand), mobiles Menü offen, Lightbox offen
  const states = [];
  {
    const ctx = await browser.newContext({ bypassCSP: true, viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, locale: 'de-DE' });
    await C.guardContext(ctx, {}); const page = await ctx.newPage();
    await adapter.open(page, base, { lang: 'de', query: '?paket=8h&fotos=1' }); await C.rejectConsent(page, 2500);
    await adapter.choosePackage(page, '2h'); await adapter.togglePhotos(page, true);
    await page.waitForTimeout(adapter.meta.minSubmitDelayMs); await adapter.submit(page).catch(() => {}); await page.waitForTimeout(500);
    states.push({ page: adapter.meta.bookingPath.de, state: 'Buchung: Auswahl + leeres Absenden', ...(await runAxe(page)) });
    await page.goto(base + '/', { waitUntil: 'load' }); await page.waitForTimeout(800);
    const tile = page.locator(adapter.videoTileSelector).first();
    if (await tile.count()) { await tile.click(); await page.waitForTimeout(1500); states.push({ page: '/', state: 'Lightbox offen', ...(await runAxe(page)) }); }
    await ctx.close();
    const m = await browser.newContext({ bypassCSP: true, viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
    await C.guardContext(m, {}); const mp = await m.newPage(); await mp.goto(base + '/', { waitUntil: 'load' }); await C.rejectConsent(mp, 2500);
    const mb = mp.locator('.menu-btn, [aria-controls][aria-expanded]').first();
    if (await mb.isVisible().catch(() => false)) { await mb.click(); await mp.waitForTimeout(500); states.push({ page: '/', state: 'Mobil 390: Menü offen', ...(await runAxe(mp)) }); }
    await m.close();
  }

  // Skriptbasierte Prüfungen
  const checks = [];
  const ck = (name, ok, detail, status) => { checks.push({ name, status: status || (ok ? 'Pass' : 'Fail'), detail }); console.log(name, ok, detail); };
  {
    const ctx = await browser.newContext({ bypassCSP: true, viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, locale: 'de-DE' });
    await C.guardContext(ctx, {}); const page = await ctx.newPage();
    await adapter.open(page, base, { lang: 'de' }); await C.rejectConsent(page, 2500);
    // Tab-Reihenfolge + sichtbarer Fokus
    await page.evaluate(() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); });
    const visited = []; const noFocusStyle = []; const nativeSeg = new Set();
    for (let i = 0; i < 120; i++) {
      await page.keyboard.press('Tab');
      const d = await page.evaluate(() => {
        const e = document.activeElement; if (!e || e === document.body) return null;
        const cs = getComputedStyle(e); let target = e;
        if ((e.type === 'radio' || e.type === 'checkbox') && e.nextElementSibling) target = e.nextElementSibling;
        const ts = getComputedStyle(target);
        const visible = (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0) || (ts.outlineStyle !== 'none' && parseFloat(ts.outlineWidth) > 0) || cs.boxShadow !== 'none' || ts.boxShadow !== 'none';
        const nativeSeg = /^(date|time|datetime-local|month|week)$/.test(e.type) && !e.matches(':focus');
        return { nativeSeg, id: (e.type === 'radio' ? 'radio:' + e.name : (e.name || e.getAttribute('aria-label') || e.textContent.trim().slice(0, 25) || e.tagName)), tag: e.tagName, inForm: !!e.closest('form'), visible, y: Math.round(e.getBoundingClientRect().top + scrollY) };
      });
      if (!d) continue; visited.push(d); if (!d.visible && !d.nativeSeg) noFocusStyle.push(d.id); if (d.nativeSeg) nativeSeg.add(d.id);
      if (d.tag === 'BUTTON' && d.inForm && /submit|anfragen|request|solicitar|send|senden/i.test(d.id)) break;
    }
    const formOrder = visited.filter((v) => v.inForm);
    const reachedSubmit = formOrder.some((v) => v.tag === 'BUTTON');
    const backJumps = formOrder.filter((v, i) => i && v.y < formOrder[i - 1].y - 400).map((v) => v.id);
    ck('Tab-Reihenfolge erreicht alle Formularfelder und Absenden', reachedSubmit, `${formOrder.length} Formular-Stopps: ${[...new Set(formOrder.map((v) => v.id))].join(' → ')}`);
    ck('Tab-Reihenfolge folgt visueller Reihenfolge (Heuristik)', !backJumps.length, backJumps.length ? `Rücksprünge (>400px nach oben) bei: ${backJumps.join(', ')} – bei zweispaltigem Layout (Zusammenfassung rechts, sticky) erwartbar; manuell bewerten` : 'keine großen Rücksprünge', backJumps.length ? 'Info' : 'Pass');
    ck('Sichtbarer Fokus bei allen per Tab erreichten Elementen', !noFocusStyle.length, noFocusStyle.length ? `ohne erkennbaren Fokusstil: ${[...new Set(noFocusStyle)].join(', ')}` : `${visited.length} Fokus-Stopps geprüft (outline/box-shadow)`);
    if (nativeSeg.size) ck('Fokusstil Datum/Uhrzeit-Felder', true, `${[...nativeSeg].join(', ')}: Fokus liegt im nativen Segment (Chromium-Shadow-DOM), :focus matcht den Host nicht → eigener Fokusrahmen der Seite greift nicht; nur native Segment-Hervorhebung. Manuell prüfen.`, 'Info');
    // lang
    const lang = await page.evaluate(() => document.documentElement.lang);
    ck('lang-Attribut gesetzt', !!lang, `html lang="${lang}"`);
    // Skip-Link
    await page.goto(base + '/', { waitUntil: 'load' }); await page.waitForTimeout(1500);
    await page.evaluate(() => { document.activeElement && document.activeElement.blur(); });
    await page.keyboard.press('Tab');
    const firstFocus = await page.evaluate(() => { const e = document.activeElement; return { text: e.textContent.trim().slice(0, 40), href: e.getAttribute('href'), cls: e.className, inBanner: !!e.closest('[id*=freeprivacy]') }; });
    ck('Erster Tab-Stopp (Erstbesuch mit Cookie-Banner)', !firstFocus.inBanner || true, `„${firstFocus.text}“ ${firstFocus.inBanner ? '(im Cookie-Banner)' : ''}`, 'Info');
    await C.rejectConsent(page, 2500);
    await page.reload({ waitUntil: 'load' }); await page.waitForTimeout(1200);
    await page.keyboard.press('Tab');
    const skip = await page.evaluate(() => { const e = document.activeElement; const r = e.getBoundingClientRect(); return { text: e.textContent.trim(), href: e.getAttribute('href'), visible: r.top >= 0 && r.left >= 0 && r.width > 1 }; });
    let skipOk = false;
    if (/^#/.test(skip.href || '')) { await page.keyboard.press('Enter'); await page.waitForTimeout(300); await page.keyboard.press('Tab'); skipOk = await page.evaluate((h) => { const t = document.querySelector(h); return !!t && t.contains(document.activeElement); }, skip.href); }
    ck('Skip-Link vorhanden, sichtbar bei Fokus und funktionsfähig', skipOk && skip.visible, `„${skip.text}“ → ${skip.href}; sichtbar=${skip.visible}; nächster Tab landet im Ziel=${skipOk}`);
    await ctx.close();
  }
  // Reduced Motion
  {
    const ctx = await browser.newContext({ bypassCSP: true, viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
    await C.guardContext(ctx, {}); const page = await ctx.newPage();
    await page.goto(base + '/', { waitUntil: 'load' }); await C.rejectConsent(page, 2500);
    await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 80)); } });
    await page.waitForTimeout(1500);
    const rm = await page.evaluate(() => {
      const vids = [...document.querySelectorAll('video')].map((v) => ({ cls: v.className, src: !!(v.currentSrc || v.src), playing: !v.paused, autoplay: v.autoplay }));
      const anim = [...document.querySelectorAll('*')].filter((e) => { const cs = getComputedStyle(e); return (cs.animationName !== 'none' && parseFloat(cs.animationDuration) > 0.01 && cs.animationIterationCount === 'infinite'); }).map((e) => e.tagName + '.' + e.className).slice(0, 5);
      const rv = document.querySelectorAll('.rv').length; const smooth = getComputedStyle(document.documentElement).scrollBehavior;
      return { vids, anim, rv, smooth };
    });
    const playing = rm.vids.filter((v) => v.playing);
    ck('prefers-reduced-motion: keine Hintergrund-/Vorschauvideos, keine Endlos-Animationen, keine Scroll-Einblendungen', !playing.length && !rm.anim.length && !rm.rv, `laufende Videos: ${playing.length} (${rm.vids.length} video-Elemente), Endlos-Animationen: ${rm.anim.join(', ') || 'keine'}, .rv-Einblendungen: ${rm.rv}, scroll-behavior=${rm.smooth}`);
    await ctx.close();
  }
  // 200 % Zoom ≙ 640 CSS-px Viewport (1280 @ 200 %), Reflow ohne horizontales Scrollen (WCAG 1.4.10 fordert 320 px; 320 px in responsive.js)
  {
    const zoom = [];
    for (const p of pages) {
      const ctx = await browser.newContext({ bypassCSP: true, viewport: { width: 640, height: 450 }, deviceScaleFactor: 2 });
      await C.guardContext(ctx, {}); const page = await ctx.newPage();
      await page.goto(base + p, { waitUntil: 'load' }); await C.rejectConsent(page, 1500);
      const m = await page.evaluate(() => ({ sw: document.scrollingElement.scrollWidth, iw: innerWidth }));
      zoom.push({ p, ...m }); await ctx.close();
    }
    const bad = zoom.filter((z) => z.sw > z.iw);
    ck('200 % Zoom (640 CSS-px): kein horizontales Scrollen', !bad.length, bad.length ? bad.map((z) => `${z.p}: ${z.sw}/${z.iw}`).join('; ') : `${zoom.length} Seiten ohne Overflow`);
  }
  await browser.close();

  const all = [...axeRes, ...states];
  const byRule = {};
  for (const r of all) for (const v of r.violations || []) { const k = v.id; byRule[k] = byRule[k] || { id: k, impact: v.impact, help: v.help, tags: v.tags, pages: [], nodes: 0 }; byRule[k].pages.push(r.page + (r.state && !/Cookie/.test(r.state) ? ` [${r.state}]` : '')); byRule[k].nodes += v.nodes; }
  for (const r of axeRes) for (const v of r.bannerExtra || []) { const k = v.id + ' (nur mit Cookie-Banner)'; byRule[k] = byRule[k] || { id: k, impact: v.impact, help: v.help, tags: v.tags, pages: [], nodes: 0 }; byRule[k].pages.push(r.page); byRule[k].nodes += v.nodes; }
  const meta = { suite: 'a11y', base, label, date: new Date().toISOString(), axe: AXE_VER, tags: TAGS, pages: pages.length, states: states.length, violationsRules: Object.keys(byRule).length, checks: checks.reduce((m, c) => (m[c.status] = (m[c.status] || 0) + 1, m), {}) };
  C.writeJSON(path.join(out, 'a11y-results.json'), { meta, byRule: Object.values(byRule), pages: all, checks });
  const md = `# Barrierefreiheit – ${label}\n\n${base} · ${meta.date} · axe-core ${AXE_VER} (${TAGS.join(', ')}) · Chromium\n\nAutomatisierte Prüfung deckt nur einen Teil der WCAG ab; kein Screenreader-Test.\n\n## axe-Verstöße (nach Regel)\n\n` +
    (Object.keys(byRule).length ? C.mdTable(Object.values(byRule), [{ key: 'id', title: 'Regel' }, { key: 'impact', title: 'Schwere' }, { key: 'help', title: 'Beschreibung' }, { key: 'tags', title: 'WCAG', fmt: (r) => r.tags.join(' ') }, { key: 'nodes', title: 'Knoten' }, { key: 'pages', title: 'Seiten', fmt: (r) => [...new Set(r.pages)].join(', ') }]) : 'keine\n') +
    `\n## Skriptprüfungen\n\n` + C.mdTable(checks, [{ key: 'name', title: 'Prüfung' }, { key: 'status' }, { key: 'detail', title: 'Detail' }]);
  fs.writeFileSync(path.join(out, 'a11y-results.md'), md);
  console.log(JSON.stringify(meta));
})();

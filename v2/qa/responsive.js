#!/usr/bin/env node
// Responsive-Prüfung: Screenshots je Breite + automatische Erkennung von
//  - horizontalem Overflow (scrollWidth > innerWidth, inkl. verursachender Elemente)
//  - Elementen unter fixierten Leisten am unteren Rand (Buchen-Balken, Cookie-Banner)
//  - zu kleinen Touch-Zielen (< 24 px, WCAG 2.5.8) bei mobilen Breiten (≤ 768)
// Aufruf: node responsive.js <BASE_URL> <LABEL> [EVIDENCE_DIR] [--pages=file.json] [--widths=320,390] [--no-shots]
'use strict';
const path = require('path');
const fs = require('fs');
const C = require('./lib/common');
const PAGES = require('./config/pages');

const { base, label, out, flags } = C.parseArgs();
const pages = C.loadPages(flags, PAGES.key);
const widths = flags.widths ? String(flags.widths).split(',').map(Number) : [320, 360, 375, 390, 414, 768, 1024, 1280, 1440, 1920, 2560];
const FULL = [390, 1440];
const SHOTS = !flags['no-shots'];
const dir = path.join(out, 'responsive');
fs.mkdirSync(dir, { recursive: true });
const slug = (p) => (p.replace(/^\/|\/$/g, '').replace(/[^a-z0-9]+/gi, '_') || 'home');

(async () => {
  const browser = await C.launch();
  const results = [];
  for (const p of pages) {
    for (const w of widths) {
      const mobile = w <= 768;
      const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1, isMobile: w < 768, hasTouch: w < 768, locale: 'de-DE' });
      const log = {}; await C.guardContext(ctx, log);
      const page = await ctx.newPage();
      let status = 0;
      try { const r = await page.goto(base + p, { waitUntil: 'load', timeout: 45000 }); status = r ? r.status() : 0; } catch (e) { results.push({ page: p, w, error: String(e).slice(0, 100) }); await ctx.close(); continue; }
      await C.rejectConsent(page, 2500);
      await page.addStyleTag({ content: '*{scroll-behavior:auto!important}' });
      // langsam durchscrollen, damit Lazy-Content/Einblendungen auslösen
      await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } window.scrollTo(0, 0); });
      await page.waitForTimeout(400);
      const m = await page.evaluate((mobile) => {
        const iw = window.innerWidth, sw = document.scrollingElement.scrollWidth;
        const off = [];
        if (sw > iw) {
          document.querySelectorAll('body *').forEach((e) => {
            const r = e.getBoundingClientRect(); if (!r.width) return;
            if (r.right > iw + 1 || r.left < -1) {
              const cs = getComputedStyle(e); if (cs.position === 'fixed' && cs.visibility === 'hidden') return;
              // nur äußerstes verursachendes Element melden
              if (e.parentElement && (() => { const pr = e.parentElement.getBoundingClientRect(); return pr.right > iw + 1 || pr.left < -1; })()) return;
              off.push(`${e.tagName.toLowerCase()}${e.id ? '#' + e.id : ''}${e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/).join('.') : ''} [${Math.round(r.left)}..${Math.round(r.right)}]`);
            }
          });
        }
        // Touch-Ziele
        // WCAG 2.5.8: < 24×24 nur Verstoß, wenn der 24-px-Kreis um die Mitte ein anderes Ziel schneidet (Abstands-Ausnahme); Inline-Links im Text ausgenommen
        const small = [];
        if (mobile) {
          const all = [...document.querySelectorAll('a[href], button, input:not([type=hidden]), select, textarea, [role=button], summary')].filter((e) => {
            if (e.tabIndex === -1 || e.closest('[aria-hidden=true]')) return false; const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
            return r.width && r.height && cs.visibility !== 'hidden';
          }).map((e) => { let r = e.getBoundingClientRect(); const lab = e.closest('label'); if (lab && (e.type === 'checkbox' || e.type === 'radio')) r = lab.getBoundingClientRect(); return { e, r }; });
          for (const t of all) {
            const { e, r } = t; const cs = getComputedStyle(e);
            if (r.width >= 24 && r.height >= 24) continue;
            const ctxEl = e.closest('p, li, dd, td, label, span');
            const inline = e.tagName === 'A' && cs.display === 'inline' && ctxEl && ctxEl.textContent.trim().length > e.textContent.trim().length + 15;
            if (inline) continue;
            const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
            const clash = all.find((o) => o !== t && !o.e.contains(e) && !e.contains(o.e) && (() => { const dx = Math.max(o.r.left - cx, 0, cx - o.r.right), dy = Math.max(o.r.top - cy, 0, cy - o.r.bottom); return Math.hypot(dx, dy) < 12; })());
            if (clash) small.push(`${e.tagName.toLowerCase()}${e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/)[0] : ''} „${(e.getAttribute('aria-label') || e.textContent || e.name || '').trim().slice(0, 30)}“ ${Math.round(r.width)}×${Math.round(r.height)} (zu nah an „${(clash.e.textContent || clash.e.name || '').trim().slice(0, 20)}“)`);
          }
        }
        // fixierte Leisten unten
        const fixed = [...document.querySelectorAll('body *')].filter((e) => { const cs = getComputedStyle(e); if (cs.position !== 'fixed' && cs.position !== 'sticky') return false; const r = e.getBoundingClientRect(); return r.height > 0 && r.bottom > innerHeight - 5 && r.top < innerHeight && cs.visibility !== 'hidden' && cs.display !== 'none' && r.top > innerHeight / 3; }).map((e) => ({ sel: (e.id ? '#' + e.id : '.' + String(e.className).split(' ')[0]), h: Math.round(e.getBoundingClientRect().height), top: Math.round(e.getBoundingClientRect().top) }));
        return { iw, sw, off: off.slice(0, 12), small: [...new Set(small)].slice(0, 25), smallCount: small.length, fixed };
      }, mobile);
      // Überlagerung durch fixierte Leiste: am Seitenende + in der Mitte prüfen, ob interaktive Elemente darunter liegen
      const overlap = await page.evaluate(async () => {
        const res = new Set(); const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
        for (const y of [Math.round(document.body.scrollHeight * 0.5), document.body.scrollHeight]) {
          window.scrollTo(0, y); await sleep(600);
          const bars = [...document.querySelectorAll('body *')].filter((e) => { const cs = getComputedStyle(e); if (cs.position !== 'fixed') return false; const r = e.getBoundingClientRect(); return r.height > 0 && r.bottom > innerHeight - 5 && r.top > innerHeight / 2 && cs.visibility !== 'hidden' && cs.display !== 'none'; });
          for (const b of bars) {
            const br = b.getBoundingClientRect();
            document.querySelectorAll('a[href], button, input, select, textarea').forEach((e) => {
              if (b.contains(e)) return; const r = e.getBoundingClientRect();
              if (!r.width || r.bottom <= br.top || r.top >= br.bottom || r.right <= br.left || r.left >= br.right) return;
              const cx = r.left + r.width / 2, cy = Math.min(Math.max(r.top + r.height / 2, br.top + 1), br.bottom - 1);
              const t = document.elementFromPoint(cx, cy); if (t && b.contains(t)) res.add(`${(b.id || String(b.className).split(' ')[0])} verdeckt ${e.tagName.toLowerCase()} „${(e.textContent || e.name || '').trim().slice(0, 25)}“ (bei Scroll ${y === document.body.scrollHeight ? 'Ende' : '50%'})`);
            });
          }
        }
        window.scrollTo(0, 0);
        return [...res].slice(0, 10);
      });
      let shot = null, fullShot = null;
      if (SHOTS) {
        await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(250);
        shot = path.join(dir, `${slug(p)}_${w}.jpg`);
        await page.screenshot({ path: shot, type: 'jpeg', quality: 70 });
        if (FULL.includes(w)) { fullShot = path.join(dir, `${slug(p)}_${w}_full.jpg`); await page.screenshot({ path: fullShot, type: 'jpeg', quality: 60, fullPage: true }).catch(() => { fullShot = null; }); }
      }
      results.push({ page: p, w, status, overflow: m.sw > m.iw, scrollWidth: m.sw, innerWidth: m.iw, offenders: m.off, smallTargets: m.small, smallCount: m.smallCount, fixedBottom: m.fixed, overlap, shot: shot && path.relative(out, shot), fullShot: fullShot && path.relative(out, fullShot) });
      process.stdout.write(`${p} ${w}: ${m.sw > m.iw ? 'OVERFLOW ' + m.sw : 'ok'} small=${m.smallCount} overlap=${overlap.length}\n`);
      await ctx.close();
    }
  }
  await browser.close();
  const summary = { suite: 'responsive', base, label, date: new Date().toISOString(), pages: pages.length, widths, checks: results.length, overflow: results.filter((r) => r.overflow).length, withSmallTargets: results.filter((r) => r.smallCount).length, withOverlap: results.filter((r) => r.overlap && r.overlap.length).length, errors: results.filter((r) => r.error).length, note: 'Chromium-Viewport-Emulation (isMobile/hasTouch < 768 px). Kein WebKit/Firefox, keine echten Geräte.' };
  C.writeJSON(path.join(out, 'responsive-results.json'), { meta: summary, results });
  const md = `# Responsive – ${label}\n\n${base} · ${summary.date} · ${summary.note}\n\n${pages.length} Seiten × ${widths.length} Breiten = ${results.length} Prüfungen · Overflow: ${summary.overflow} · mit Touch-Zielen < 24 px: ${summary.withSmallTargets} · mit Überlagerung durch fixierte Leiste: ${summary.withOverlap}\n\n` +
    C.mdTable(results, [{ key: 'page', title: 'Seite' }, { key: 'w', title: 'Breite' }, { key: 'overflow', title: 'Overflow', fmt: (r) => r.error ? 'FEHLER ' + r.error : (r.overflow ? `JA (${r.scrollWidth}) ${r.offenders.slice(0, 3).join(', ')}` : 'nein') }, { key: 'smallCount', title: '<24px', fmt: (r) => r.smallCount ? `${r.smallCount}: ${r.smallTargets.slice(0, 3).join('; ')}` : '0' }, { key: 'overlap', title: 'Überlagerung', fmt: (r) => (r.overlap || []).slice(0, 2).join('; ') || '-' }, { key: 'shot', title: 'Screenshot' }]);
  fs.writeFileSync(path.join(out, 'responsive-results.md'), md);
  console.log(JSON.stringify(summary));
})();

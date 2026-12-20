#!/usr/bin/env node
// Zusatzprüfungen V2 (Briefing 13 + 18), die die anderen Suiten nicht abdecken:
//  E-01 Einwilligung: individuelle Einstellungen (nur Statistik an) speichern
//  E-02 Widerruf über Footer-Link „Cookie-Einstellungen“ → Statistik aus, kein Tracking
//  E-03 Erneuter Besuch: Banner erscheint nicht erneut, Entscheidung bleibt
//  E-04 Querformat (Handy 844×390, Tablet 1024×768): kein horizontales Scrollen, Buchungsschritt bedienbar
// Aufruf: node extra-checks.js <BASE_URL> <LABEL> [EVIDENCE_DIR]   (nur lokale Testumgebung)
'use strict';
const fs = require('fs');
const path = require('path');
const C = require('./lib/common');
const { base, label, out } = C.parseArgs({ label: 'v2' });
if (!C.isLocal(base)) { console.error('Nur gegen die lokale Testumgebung erlaubt.'); process.exit(2); }
const dir = path.join(out, 'extra'); fs.mkdirSync(dir, { recursive: true });
const res = [];
const rec = (id, title, expected, actual, ok, ev) => { res.push({ id, title, expected, actual, status: ok ? 'Pass' : 'Fail', evidence: ev || '' }); console.log(id, ok ? 'Pass' : 'Fail', title, '|', actual); };

(async () => {
  const browser = await C.launch();
  try {
    // E-01 … E-03 in einem Kontext (gleicher Speicher = erneuter Besuch)
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, locale: 'de-DE' });
    const third = [];
    ctx.on('request', (r) => { const u = r.url(); if (!C.isLocal(u) && !u.startsWith('data:')) third.push(u); });
    const page = await ctx.newPage();
    await page.goto(base + '/', { waitUntil: 'load' });
    await page.waitForSelector('.cc:not([hidden])', { timeout: 5000 });
    const prefsHiddenFirst = !(await page.isVisible('.cc .cc-prefs'));   // vor dem Klick zugeklappt (V2-011)
    await page.click('.cc .cc-set');               // Einstellungen öffnen
    const prefsVisible = await page.isVisible('.cc .cc-prefs');
    await page.check('.cc .cc-stats');
    await page.click('.cc .cc-set');               // Speichern
    const c1 = await page.evaluate(() => JSON.parse(localStorage.getItem('mm_consent') || 'null'));
    const would1 = await page.evaluate(() => !!window.mmAnalyticsWouldLoad);
    await page.screenshot({ path: path.join(dir, 'E-01.jpg'), type: 'jpeg', quality: 70 });
    rec('E-01', 'Individuelle Einstellungen speichern', 'Einstellungen zunächst zugeklappt, aufklappbar, nur Statistik aktiviert, gespeichert; im Testmodus kein echtes Analytics',
      `vorher zugeklappt=${prefsHiddenFirst}; nach Klick sichtbar=${prefsVisible}; gespeichert=${JSON.stringify(c1 && { stats: c1.stats })}; Analytics würde laden=${would1}; Drittanbieter-Requests=${third.length}`,
      prefsHiddenFirst && prefsVisible && c1 && c1.stats === true && would1 && third.length === 0, 'extra/E-01.jpg');

    // E-02 Widerruf
    await page.goto(base + '/projekte/', { waitUntil: 'load' });
    const bannerOnRevisit = await page.isVisible('.cc:not([hidden])').catch(() => false);
    await page.click('[data-consent-open]');
    await page.waitForSelector('.cc:not([hidden])', { timeout: 3000 });
    const checkedBefore = await page.isChecked('.cc .cc-stats').catch(() => null);
    await page.click('.cc [data-consent="reject"]');
    const c2 = await page.evaluate(() => JSON.parse(localStorage.getItem('mm_consent') || 'null'));
    await page.evaluate(() => window.mmTrack && window.mmTrack('cta_click', { id: 'probe' }));
    const lastEv = await page.evaluate(() => (window.mmEvents || []).slice(-1)[0]);
    await page.screenshot({ path: path.join(dir, 'E-02.jpg'), type: 'jpeg', quality: 70 });
    rec('E-02', 'Widerruf über „Cookie-Einstellungen“', 'Link öffnet Banner mit aktuellem Stand; „Nur notwendige“ widerruft; danach keine Messung mit Einwilligung',
      `Banner wieder offen; Statistik vorher angehakt=${checkedBefore}; danach stats=${c2 && c2.stats}; nächstes Ereignis consent=${lastEv && lastEv.consent}; Drittanbieter-Requests=${third.length}`,
      checkedBefore === true && c2 && c2.stats === false && lastEv && lastEv.consent === false && third.length === 0, 'extra/E-02.jpg');

    // E-03 Erneuter Besuch (neuer Tab, gleicher Speicher)
    const p2 = await ctx.newPage();
    await p2.goto(base + '/en/', { waitUntil: 'load' }); await p2.waitForTimeout(800);
    const shown = await p2.isVisible('.cc:not([hidden])').catch(() => false);
    const c3 = await p2.evaluate(() => JSON.parse(localStorage.getItem('mm_consent') || 'null'));
    rec('E-03', 'Erneuter Besuch / andere Sprache', 'Kein erneutes Banner, gespeicherte Entscheidung gilt',
      `Banner beim zweiten Seitenaufruf=${bannerOnRevisit}, im neuen Tab (EN)=${shown}; stats=${c3 && c3.stats}`,
      !bannerOnRevisit && !shown && c3 && c3.stats === false);
    await ctx.close();

    // E-04 Querformat
    const sizes = [{ n: 'phone-landscape', w: 844, h: 390, mobile: true }, { n: 'tablet-landscape', w: 1024, h: 768, mobile: true }];
    const pages = ['/', '/buchen/', '/preise/', '/projekte/', '/en/booking/'];
    const lines = []; let ok4 = true;
    for (const s of sizes) {
      const c = await browser.newContext({ viewport: { width: s.w, height: s.h }, isMobile: s.mobile, hasTouch: true });
      await c.addInitScript(() => localStorage.setItem('mm_consent', JSON.stringify({ v: 1, stats: false, ts: Date.now() })));
      const p = await c.newPage();
      for (const pg of pages) {
        await p.goto(base + pg, { waitUntil: 'load' });
        const m = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }));
        let nextOk = null;
        if (/buchen|booking/.test(pg)) {           // Schritt 1 → 2 bedienbar und „Weiter“ erreichbar
          await p.evaluate(() => sessionStorage.clear()); await p.goto(base + pg + '#schritt-1', { waitUntil: 'load' });  // gespeicherten Fortschritt verwerfen
          await p.locator('form.rq label', { has: p.locator('input[name="service"][value="eventfilm"]') }).click();
          const btn = p.locator('[data-act="next"]');
          await btn.scrollIntoViewIfNeeded(); await btn.click();
          await p.waitForTimeout(400);
          nextOk = await p.evaluate(() => location.hash === '#schritt-2');
        }
        const name = `E-04_${s.n}_${pg.replace(/\W+/g, '_').replace(/^_|_$/g, '') || 'home'}.jpg`;
        await p.screenshot({ path: path.join(dir, name), type: 'jpeg', quality: 65 });
        const good = m.sw <= m.cw + 1 && nextOk !== false;
        if (!good) ok4 = false;
        lines.push(`${s.n} ${pg}: scroll ${m.sw}/${m.cw}${nextOk === null ? '' : `, Schritt 2 erreicht=${nextOk}`}`);
      }
      await c.close();
    }
    rec('E-04', 'Querformat Handy/Tablet', 'Kein horizontales Scrollen; Anfrage-Schritt bedienbar', lines.join('; '), ok4, 'extra/E-04_*.jpg');
    // E-05 Spamschutz der Anfrage (Honeypot, zu viele Links, Mengenbegrenzung, zu schnelles Absenden)
    const A = require('./adapters/v2.js');
    const ev = { date: new Date(Date.now() + 60 * 864e5).toISOString().slice(0, 10), start: '18:00', location: 'Kap Europa, Osloer Str. 5, 60327 Frankfurt am Main' };
    const co = { name: 'QA Test', company: 'QA Test GmbH', email: 'qa-test@example.com', phone: '+49 69 1234567', message: 'Automatisierter QA-Test.', consent: true };
    const spamCase = async (name, prep, msgOver) => {
      const c = await browser.newContext({ viewport: { width: 1280, height: 900 }, locale: 'de-DE' });
      await c.addInitScript(() => localStorage.setItem('mm_consent', JSON.stringify({ v: 1, stats: false, ts: Date.now() })));
      const log = {}; await C.guardContext(c, log);
      const p = await c.newPage();
      await A.open(p, base, {});
      await A.fillEvent(p, ev); await A.fillContact(p, msgOver ? { ...co, message: msgOver } : co);
      if (prep) await prep(p);
      await A.submit(p);
      await p.waitForTimeout(1200);
      const msg = await p.evaluate(() => { const m = document.querySelector('.form-msg'); return m && !m.hidden ? m.textContent.trim() : ''; });
      const ok = await p.evaluate(() => { const o = document.querySelector('.rq-ok'); return !!(o && !o.hidden); });
      await c.close();
      return { sent: log.formApi.length, msg, ok };
    };
    const cases = [];
    cases.push(['Honeypot ausgefüllt', await spamCase('honeypot', (p) => p.evaluate(() => { document.querySelector('input[name="website"]').value = 'http://spam.example'; }))]);
    cases.push(['3 Links in der Nachricht', await spamCase('links', null, 'Siehe http://a.example http://b.example www.c.example')]);
    cases.push(['5. Anfrage in einer Stunde', await spamCase('limit', (p) => p.evaluate(() => localStorage.setItem('mm_sent', JSON.stringify([1, 2, 3, 4].map(() => Date.now())))))]);
    const ref = await spamCase('normal', null);
    const good = cases.every(([, r]) => r.sent === 0 && !r.ok) && cases.slice(1).every(([, r]) => r.msg) && ref.sent === 1 && ref.ok;
    rec('E-05', 'Spamschutz der Anfrage', 'Honeypot/zu viele Links/Mengenbegrenzung: kein Versand (Links und Begrenzung mit Hinweis); normale Anfrage geht durch',
      cases.map(([n, r]) => `${n}: gesendet=${r.sent}${r.msg ? `, Hinweis „${r.msg}“` : ''}`).join('; ') + `; Gegenprobe normal: gesendet=${ref.sent}, Bestätigung=${ref.ok}`, good);
  } catch (err) {
    res.push({ id: 'E-xx', status: 'Blocked', actual: String(err) }); console.error(err);
  } finally { await browser.close(); }
  fs.writeFileSync(path.join(out, 'extra-checks.json'), JSON.stringify({ suite: 'extra', base, label, date: new Date().toISOString(), results: res }, null, 1));
  const md = ['# Zusatzprüfungen – ' + label, '', `${base} · ${new Date().toISOString()} · Chromium (Emulation)`, '', '| ID | Status | Prüfung | Soll | Ist |', '|---|---|---|---|---|',
    ...res.map((r) => `| ${r.id} | ${r.status} | ${r.title || ''} | ${r.expected || ''} | ${String(r.actual).replace(/\|/g, '/')} |`)];
  fs.writeFileSync(path.join(out, 'extra-checks.md'), md.join('\n') + '\n');
  const sum = res.reduce((a, r) => (a[r.status] = (a[r.status] || 0) + 1, a), {}); console.log(sum);
})();

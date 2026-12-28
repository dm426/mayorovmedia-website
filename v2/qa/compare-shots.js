// Vorher-/Nachher-Screenshots V1 (lokal :8101) vs V2 (lokal :8102) für V1_V2_COMPARISON.md
'use strict';
const C = require('./lib/common');
const path = require('path');
const OUT = path.resolve(__dirname, '../TEST_EVIDENCE/comparison');
const V1 = process.argv[2] || 'http://127.0.0.1:8101', V2 = process.argv[3] || 'http://127.0.0.1:8102';
const PAIRS = [
  ['startseite', '/', '/', 1280], ['startseite-mobil', '/', '/', 390],
  ['preise', '/#preise', '/preise/', 1280], ['buchung', '/buchen/', '/buchen/?leistung=eventfilm&paket=4h&fotos=1', 1280],
  ['buchung-mobil', '/buchen/', '/buchen/?leistung=eventfilm&paket=4h', 390], ['eventfotograf', '/eventfotograf-frankfurt/', '/eventfotograf-frankfurt/', 1280],
  ['konferenz', '/konferenz-video-frankfurt/', '/konferenz-video-frankfurt/', 1280], ['projekte', '/projekte/', '/projekte/', 1280],
  ['englisch', '/en/', '/en/', 1280], ['spanisch-mobil', '/es/', '/es/', 390],
];
(async () => {
  const b = await C.launch();
  for (const [name, p1, p2, w] of PAIRS) {
    for (const [v, base, p] of [['v1', V1, p1], ['v2', V2, p2]]) {
      const ctx = await b.newContext({ viewport: { width: w, height: w < 500 ? 844 : 900 }, deviceScaleFactor: 1, isMobile: w < 500, hasTouch: w < 500, locale: 'de-DE' });
      await C.guardContext(ctx, {});
      await ctx.addInitScript(() => { try { localStorage.setItem('mm_consent', JSON.stringify({ v: 1, stats: false, ts: 1 })); } catch (e) {} });
      const page = await ctx.newPage();
      await page.goto(base + p, { waitUntil: 'load' });
      await page.addStyleTag({ content: '#freeprivacypolicy-com---nb,.cc{display:none!important}' }).catch(() => {});
      await page.waitForTimeout(700);
      await page.screenshot({ path: path.join(OUT, `${name}_${v}.jpg`), type: 'jpeg', quality: 72 });
      await ctx.close();
    }
    console.log(name);
  }
  await b.close();
})();

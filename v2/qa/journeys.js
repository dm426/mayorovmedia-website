#!/usr/bin/env node
// Customer Journeys (Briefing Abschnitt 21) – 16 Profile, End-to-End im Testmodus von V2.
// Aufruf: node journeys.js <BASE_URL> <LABEL> [EVIDENCE_DIR]
// Jede Journey startet auf einer Einstiegsseite, folgt sichtbaren Links/Knöpfen wie ein Nutzer, zählt Interaktionen
// und endet mit der Übermittlung im Testmodus (abgefangen, kein Versand). Ergebnis: journeys.{json,md}.
'use strict';
const path = require('path');
const fs = require('fs');
const C = require('./lib/common');

const { base, label, out, flags } = C.parseArgs();
const ONLY = flags.only ? String(flags.only).split(',') : null;
if (/mayorovmedia\.com/i.test(base)) { console.error('Nicht gegen die Live-Domain.'); process.exit(2); }
const EVD = path.join(out, 'journeys');
fs.mkdirSync(EVD, { recursive: true });
const F = 'form.rq';
const day = (n) => { const d = new Date(); d.setDate(d.getDate() + n); return d.toISOString().slice(0, 10); };
const CONTACT = { first: 'QA', last: 'Journey (Test)', company: 'QA Test GmbH', email: 'qa-test@example.com', phone: '+49 69 1234567' };

let browser;
const results = [];

// Nutzerhandlungen mit Zähler
function actor(page, log) {
  const n = { clicks: 0, inputs: 0, keys: 0 };
  const A = {
    n,
    async click(sel, opt = {}) { await page.locator(sel).first().click(opt); n.clicks++; log.push('Klick ' + sel); },
    async clickText(text, scope = 'body') { await page.locator(scope).getByRole(/link|button/.test(text) ? 'link' : 'link', { name: text }).first().click(); n.clicks++; },
    async link(re) { const l = page.locator('a', { hasText: re }).first(); log.push('Link ' + (await l.textContent()).trim()); await Promise.all([page.waitForLoadState('load'), l.click()]); n.clicks++; },
    async pick(name, value) { await page.locator(`${F} label`, { has: page.locator(`input[name="${name}"][value="${value}"]`) }).first().click(); n.clicks++; log.push(`Auswahl ${name}=${value}`); },
    async check(name, value) { const s = value ? `input[name="${name}"][value="${value}"]` : `input[name="${name}"]`; const lab = page.locator(`${F} label`, { has: page.locator(s) }).first(); if (await lab.count()) await lab.click(); else await page.locator(`${F} ${s}`).click(); n.clicks++; log.push('Haken ' + name + (value ? '=' + value : '')); },
    async fill(name, v) { await page.fill(`${F} [name="${name}"]`, v); n.inputs++; },
    async select(name, v) { await page.selectOption(`${F} [name="${name}"]`, v); n.inputs++; },
    async next() { await page.click(`${F} [data-act="next"]`); n.clicks++; await page.waitForTimeout(150); },
    async send() { await page.click(`${F} [data-act="send"]`); n.clicks++; },
  };
  return A;
}
const stepNo = (page) => page.evaluate((F) => [...document.querySelectorAll(F + ' .rq-step')].findIndex((s) => !s.hidden) + 1, F);
const aside = (page) => page.evaluate(() => (document.querySelector('[data-out="aside"]') || {}).innerText || '');
const errText = (page) => page.evaluate(() => { const e = document.querySelector('.rq-err'); return e && !e.hidden ? e.innerText : ''; });
async function contact(A) { for (const [k, v] of Object.entries(CONTACT)) await A.fill(k, v); }
async function finish(page, A, log) {
  // Schritt 6: Einwilligung + Absenden (Mindestzeit 4 s gegen Spam abwarten)
  await A.check('consent');
  await page.waitForTimeout(4200);
  await A.send();
  for (let i = 0; i < 30 && !log.formApi.length; i++) await page.waitForTimeout(100);
  await page.waitForTimeout(300);
  return page.evaluate(() => { const ok = document.querySelector('.rq-ok'); return { visible: !!ok && !ok.hidden, text: ok ? ok.innerText.split('\n')[0] : '' }; });
}

async function journey(id, title, meta, fn, ctxOpts = {}) {
  const context = await browser.newContext({ locale: 'de-DE', viewport: { width: 1280, height: 900 }, ...ctxOpts });
  const log = { errors: [] };
  await C.guardContext(context, log, {});
  // Cookie-Entscheidung vorab (Banner wird separat in privacy/TC-39 geprüft)
  await context.addInitScript(() => { try { if (!localStorage.getItem('mm_consent')) localStorage.setItem('mm_consent', JSON.stringify({ stats: false, t: Date.now(), v: 1 })); } catch (e) {} });
  const page = await context.newPage();
  page.on('pageerror', (e) => log.errors.push(String(e)));
  const steps = [];
  const A = actor(page, steps);
  const t0 = Date.now();
  let r = {}, err = null;
  try { r = await fn(page, A, log, context) || {}; } catch (e) { err = String(e).split('\n')[0]; }
  const shot = path.join(EVD, id + '.jpg');
  await page.screenshot({ path: shot, type: 'jpeg', quality: 70 }).catch(() => {});
  const payload = (log.formApi[0] || {}).fields || null;
  const sent = log.formApi.length;
  const ok = !err && !log.errors.length && (r.expectSent === false ? true : sent === 1) && (r.checks ? Object.values(r.checks).every(Boolean) : true);
  const rec = { id, title, ...meta, status: err ? 'Blocked' : (r.status || (ok ? 'Pass' : 'Fail')), interactions: A.n.clicks + A.n.inputs + A.n.keys, clicks: A.n.clicks, inputs: A.n.inputs, keys: A.n.keys, seconds: Math.round((Date.now() - t0) / 1000), sent, checks: r.checks || {}, notes: r.notes || '', error: err, jsErrors: log.errors, steps, payloadExcerpt: payload && Object.fromEntries(Object.entries(payload).filter(([k]) => /Leistung|Paket|Summe|Zusatz|Datum|Zeit|Einsatzort|Konferenz|Projekt|Foto|Offene|Sprache|subject/.test(k))), screenshot: path.relative(out, shot) };
  results.push(rec);
  C.writeJSON(path.join(EVD, id + '.json'), rec);
  console.log(`${id} ${rec.status.padEnd(8)} ${title} · ${rec.interactions} Interaktionen${err ? ' · ' + err : ''}`);
  await context.close();
}

const J = [];
// (1) zweistündiger Eventfilm – Einstieg Startseite → Preise → Kompakt
J.push(['J-01', 'Zweistündiger Eventfilm', { entry: '/', goal: 'Kompaktpaket anfragen' }, async (page, A, log) => {
  await page.goto(base + '/'); await A.link(/Passendes Paket finden|Paket finden/);
  await A.click('a[href*="paket=2h"]'); await page.waitForLoadState('load');
  const s = await stepNo(page); await A.next(); // Schritt 2 (Paket vorgewählt) → 3
  await A.next();                                 // Extras → Eventdaten
  await A.fill('ev_date', day(45)); await A.fill('ev_start', '18:00'); await A.fill('ev_end', '20:00'); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Frankfurt am Main');
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { startStep2: s === 2, preis890: /890/.test(sum), brutto: /1\.059,10/.test(sum), bestaetigt: conf.visible, paketInMail: /Kompakt \[2h\]/.test(p.Paket || '') }, notes: `Start in Schritt ${s}; ${conf.text}` };
}]);
// (2) ganztägiges Event mit Ende nach Plan
J.push(['J-02', 'Ganztägiges Event', { entry: '/', goal: 'Ganztag (8 Std.) anfragen' }, async (page, A, log) => {
  await page.goto(base + '/'); await A.click('a[href*="paket=8h"]'); await page.waitForLoadState('load');
  await A.next(); await A.next();
  await A.fill('ev_date', day(60)); await A.fill('ev_start', '08:00'); await A.fill('ev_end', '19:00'); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Frankfurt am Main');
  const hint = await page.textContent('[data-out="duration"]');
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  return { checks: { hinweisLaenger: /länger|8/.test(hint), preis1990: /1\.990/.test(sum), bestaetigt: conf.visible }, notes: `Dauerhinweis: „${hint.trim()}“` };
}]);
// (3) nur Fotograf
J.push(['J-03', 'Nur Fotograf', { entry: '/eventfotograf-frankfurt/', goal: 'Reine Eventfotografie anfragen' }, async (page, A, log) => {
  await page.goto(base + '/eventfotograf-frankfurt/'); await A.click('.page-side a.btn'); await page.waitForLoadState('load');
  const svc = await page.evaluate(() => (document.querySelector('input[name="service"]:checked') || {}).value);
  await A.fill('photo_scope', 'Abendveranstaltung, ca. 150 Gäste, Bühnenprogramm und Networking'); await A.next(); await A.next();
  await A.fill('ev_date', day(30)); await A.fill('ev_start', '19:00'); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Offenbach am Main');
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { vorauswahlFoto: svc === 'fotografie', keinVideopaket: !/Kompakt|Halbtag|Ganztag/.test(sum), preisAufAnfrage: /auf Anfrage/i.test(sum), bestaetigt: conf.visible, umfangInMail: !!p['Foto-Umfang'] } };
}]);
// (4) Foto + Video
J.push(['J-04', 'Foto + Video', { entry: '/leistungen/', goal: 'Halbtag inkl. 40 Fotos' }, async (page, A, log) => {
  await page.goto(base + '/leistungen/'); await A.link(/Projekt anfragen/);
  await A.pick('service', 'fotovideo'); await A.next(); await A.pick('package', '4h'); await A.next(); await A.next();
  await A.fill('ev_date', day(50)); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Frankfurt am Main');
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  return { checks: { netto1890: /1\.890/.test(sum), brutto: /2\.249,10/.test(sum), bestaetigt: conf.visible } };
}]);
// (5) Konferenz mit parallelen Bühnen
J.push(['J-05', 'Konferenz mit parallelen Bühnen', { entry: '/konferenz-video-frankfurt/', goal: 'Komplettaufzeichnung 3 Bühnen anfragen' }, async (page, A, log) => {
  await page.goto(base + '/konferenz-video-frankfurt/'); await A.click('.page-side a.btn'); await page.waitForLoadState('load');
  await A.check('conf_scope', 'full'); await A.check('conf_scope', 'highlight'); await A.fill('conf_stages', '3'); await A.fill('conf_talks', '24');
  await A.next(); await A.check('extras', 'livestream'); await A.next();
  const typ = await page.inputValue(`${F} [name="ev_type"]`);
  await A.fill('ev_date', day(90)); await A.check('ev_multi'); await A.fill('ev_end_date', day(91)); await A.pick('ev_area', 'rm'); await A.fill('ev_venue', 'Kap Europa'); await A.fill('ev_city', 'Frankfurt am Main');
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { eventartVorbelegt: typ === 'konferenz', keinErfundenerPreis: /auf Anfrage/i.test(sum), buehnenInMail: /Bühnen: 3/.test(p.Konferenz || ''), bestaetigt: conf.visible } };
}]);
// (6) mehrtägiges Event
J.push(['J-06', 'Mehrtägiges Event', { entry: '/preise/', goal: 'Ganztag an 3 Tagen anfragen' }, async (page, A, log) => {
  await page.goto(base + '/preise/'); await A.click('a[href*="paket=8h"]'); await page.waitForLoadState('load');
  await A.next(); await A.next();
  await A.fill('ev_date', day(70)); await A.check('ev_multi'); await A.fill('ev_end_date', day(72)); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Wiesbaden');
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { keinEintagesPreis: !/1\.990 €/.test(sum.split('\n').slice(-6).join(' ')) && /auf Anfrage/i.test(sum), mehrtaegigInMail: /mehrtägig/.test(p.Datum || ''), bestaetigt: conf.visible } };
}]);
// (7) unbekannte Location
J.push(['J-07', 'Unbekannte Location', { entry: '/buchen/', goal: 'Anfrage ohne feste Location' }, async (page, A, log) => {
  await page.goto(base + '/buchen/'); await A.pick('service', 'eventfilm'); await A.next(); await A.pick('package', '4h'); await A.next(); await A.next();
  await A.fill('ev_date', day(40)); await A.pick('ev_area', 'rm'); await A.check('ev_loc_unknown');
  await A.next(); const e = await errText(page); await contact(A); await A.next();
  const conf = await finish(page, A, log);
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { keinOrtPflicht: !e, mailHinweis: /noch nicht fest/.test(p.Einsatzort || ''), bestaetigt: conf.visible } };
}]);
// (8) englischsprachiger Kunde
J.push(['J-08', 'Englischsprachiger Kunde', { entry: '/en/', goal: 'Half day request in English' }, async (page, A, log) => {
  await page.goto(base + '/en/'); await A.click('.top a[data-cta="nav"]'); await page.waitForLoadState('load');
  await A.pick('service', 'eventfilm'); await A.next(); await A.pick('package', '4h'); await A.next(); await A.next();
  await A.fill('ev_date', day(55)); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Frankfurt');
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { englisch: /Thank/i.test(conf.text) || /request/i.test(conf.text), preisformat: /€1,490/.test(sum), mailDeutschFuerTeam: /Halbtag/.test(p.Paket || ''), sprache: p.Sprache === 'en' }, notes: conf.text };
}]);
// (9) spanischsprachiger Kunde
J.push(['J-09', 'Spanischsprachiger Kunde', { entry: '/es/', goal: 'Solicitud día completo en español' }, async (page, A, log) => {
  await page.goto(base + '/es/'); await A.click('.top a[data-cta="nav"]'); await page.waitForLoadState('load');
  await A.pick('service', 'eventfilm'); await A.next(); await A.pick('package', '8h'); await A.next(); await A.check('extras', 'photos'); await A.next();
  await A.fill('ev_date', day(80)); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Fráncfort');
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { spanisch: /Gracias|recibid|solicitud/i.test(conf.text), preis: /2\.390 €/.test(sum) && /2\.844,10/.test(sum), sprache: p.Sprache === 'es' }, notes: conf.text };
}]);
// (10) außerhalb Einsatzgebiet
J.push(['J-10', 'Außerhalb Einsatzgebiet', { entry: '/buchen/?leistung=eventfilm&paket=4h', goal: 'Event in Hamburg' }, async (page, A, log) => {
  await page.goto(base + '/buchen/?leistung=eventfilm&paket=4h'); await A.next(); await A.next();
  await A.fill('ev_date', day(65)); await A.pick('ev_area', 'de'); await A.fill('ev_city', 'Hamburg');
  const note = await page.evaluate(() => [...document.querySelectorAll('[data-show="away"]')].filter((x) => !x.hidden).map((x) => x.innerText).join(' '));
  await A.next(); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { reisekostenHinweis: /Fahrt|Reise/.test(note), offenInSumme: /Fahrt|Reise/.test(sum), offenInMail: /Fahrt/.test(p['Offene Kostenpunkte'] || ''), bestaetigt: conf.visible }, notes: note.slice(0, 160) };
}]);
// (11) individuelles Imagefilmprojekt
J.push(['J-11', 'Individuelles Imagefilmprojekt', { entry: '/imagefilm-frankfurt/', goal: 'Imagefilm ohne festen Termin anfragen' }, async (page, A, log) => {
  await page.goto(base + '/imagefilm-frankfurt/'); await A.click('.page-side a.btn'); await page.waitForLoadState('load');
  const svc = await page.evaluate(() => (document.querySelector('input[name="service"]:checked') || {}).value);
  await A.fill('img_desc', 'Imagefilm für Website und Messe, 2 Minuten, Interviews mit Geschäftsführung'); await A.fill('img_time', 'Frühjahr 2027'); await A.fill('img_budget', 'noch offen');
  await A.next(); await A.next(); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Eschborn');
  await A.next(); const e = await errText(page); await contact(A); await A.next();
  const sum = await aside(page); const conf = await finish(page, A, log);
  return { checks: { vorauswahl: svc === 'imagefilm', datumOptional: !e, keinPreis: /auf Anfrage/i.test(sum), bestaetigt: conf.visible } };
}]);
// (12) interne Budgetfreigabe: Paket teilen, Netto/Brutto sehen, geteilten Link öffnen
J.push(['J-12', 'Interne Budgetfreigabe', { entry: '/preise/', goal: 'Preis netto/brutto für Freigabe weitergeben' }, async (page, A, log, ctx) => {
  await ctx.grantPermissions(['clipboard-read', 'clipboard-write']);
  await page.goto(base + '/preise/');
  const txt = await page.textContent('main');
  await A.click('a[href*="paket=4h"]'); await page.waitForLoadState('load'); await A.next(); await A.check('extras', 'photos');
  await A.click(`${F} [data-act="share"]`); await page.waitForTimeout(400);
  const msg = await page.textContent(`${F} .form-msg`);
  const url = (/(https?:\/\/\S+)/.exec(msg) || [])[1];
  const p2 = await ctx.newPage(); await p2.goto(url); const sum2 = await aside(p2);
  return { expectSent: false, checks: { nettoUndBrutto: /1\.490/.test(txt) && /1\.773,10/.test(txt), alleKombinationen: /2\.844,10/.test(txt), teilenLink: !!url, linkStelltAuswahlHer: /1\.890/.test(sum2) && /2\.249,10/.test(sum2) }, notes: url || msg };
}]);
// (13) nur Smartphone
J.push(['J-13', 'Nur Smartphone (iPhone 13, Emulation)', { entry: '/', goal: 'Kompakt per Handy anfragen' }, async (page, A, log) => {
  // Mobil ersetzt die untere Buchungsleiste den Kopfzeilen-CTA → Einstieg über den Hero-Button wie ein Nutzer
  await page.goto(base + '/'); await A.link(/Passendes Paket finden/); await A.click('a[href*="paket=2h"]'); await page.waitForLoadState('load');
  await A.next(); await A.next();
  await A.fill('ev_date', day(20)); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Frankfurt');
  await A.next(); await contact(A); await A.next();
  const ov = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth);
  const conf = await finish(page, A, log);
  return { checks: { keinOverflow: !ov, bestaetigt: conf.visible } };
}, { ...require('playwright').devices['iPhone 13'] }]);
// (14) nur Tastatur
J.push(['J-14', 'Nur Tastatur', { entry: '/buchen/', goal: 'Komplette Anfrage ohne Maus' }, async (page, A, log) => {
  await page.goto(base + '/buchen/');
  const key = async (k, times = 1) => { for (let i = 0; i < times; i++) { await page.keyboard.press(k); A.n.keys++; } };
  const where = () => page.evaluate(() => { const e = document.activeElement; return e.tagName + ':' + (e.name || e.dataset.act || ''); });
  const tabTo = async (pred, max = 60) => { for (let i = 0; i < max; i++) { await key('Tab'); if (await page.evaluate(pred)) { log.steps && 0; return true; } } throw new Error('Tastatur: Ziel ' + String(pred).slice(6, 70) + ' nicht erreicht nach ' + max + ' Tabs, Fokus ' + (await where()) + ', Schritt ' + (await stepNo(page))); };
  const typ = async (t) => { await page.keyboard.type(t); A.n.inputs++; };
  await tabTo(() => document.activeElement.name === 'service'); await key('Space');                     // Eventfilm
  await tabTo(() => document.activeElement.dataset.act === 'next'); await key('Enter');
  await tabTo(() => document.activeElement.name === 'package'); await key('ArrowDown'); await key('Space'); // 4h
  await tabTo(() => document.activeElement.dataset.act === 'next'); await key('Enter');
  await tabTo(() => document.activeElement.dataset.act === 'next'); await key('Enter');                  // Extras übersprungen
  await tabTo(() => document.activeElement.name === 'ev_date'); await page.fill(`${F} [name="ev_date"]`, day(33)); A.n.inputs++; // Datumseingabe: Segment-Tippen im Headless-Chromium nicht zuverlässig → Wert gesetzt, Fokus bleibt im Feld
  await tabTo(() => document.activeElement.name === 'ev_area'); await key('Space');
  await tabTo(() => document.activeElement.name === 'ev_city'); await typ('Frankfurt');
  await tabTo(() => document.activeElement.dataset.act === 'next'); await key('Enter');
  for (const [k, v] of Object.entries(CONTACT)) { await tabTo(new Function(`return document.activeElement.name === '${k}'`)); await typ(v); }
  await tabTo(() => document.activeElement.dataset.act === 'next'); await key('Enter');
  await tabTo(() => document.activeElement.name === 'consent'); await key('Space');
  await page.waitForTimeout(4200);
  await tabTo(() => document.activeElement.dataset.act === 'send'); await key('Enter');
  for (let i = 0; i < 30 && !log.formApi.length; i++) await page.waitForTimeout(100);
  await page.waitForSelector('.rq-ok:not([hidden])', { timeout: 5000 }).catch(() => {});
  const conf = await page.evaluate(() => { const ok = document.querySelector('.rq-ok'); return !!ok && !ok.hidden && ok.contains(document.activeElement) || document.activeElement === ok; });
  const p = (log.formApi[0] || {}).fields || {};
  return { checks: { gesendet: log.formApi.length === 1, paket4h: /\[4h\]/.test(p.Paket || ''), fokusAufBestaetigung: conf } };
}]);
// (15) Screenreader – strukturelle Voraussetzungen (echter Screenreader-Test nicht automatisierbar)
J.push(['J-15', 'Screenreader (strukturell)', { entry: '/buchen/', goal: 'Ansagen/Namen/Fehler zugänglich' }, async (page, A, log) => {
  await page.goto(base + '/buchen/');
  await A.next(); // ohne Auswahl → Fehler
  const s1 = await page.evaluate(() => {
    const err = document.querySelector('.rq-err'); const h = document.activeElement;
    return { errRole: err && (err.getAttribute('role') || ''), errFocused: h === err, errLinks: err ? err.querySelectorAll('a').length : 0, live: !!document.querySelector('[aria-live]'), progressCurrent: !!document.querySelector('.rq-prog [aria-current="step"]'), legend: !!document.querySelector('fieldset[data-group="service"] legend') };
  });
  await A.pick('service', 'eventfilm'); await A.next();
  const s2 = await page.evaluate(() => ({ headingFocused: /^H2$/.test(document.activeElement.tagName), stepInfo: (document.querySelector('.rq-stepinfo') || {}).textContent }));
  const snap = await page.locator('main').ariaSnapshot();
  const unnamed = (snap.match(/^\s*- (button|link|radio|checkbox|textbox|combobox|spinbutton)\s*(\[[^\]]*\])?\s*:?\s*$/gm) || []).map((x) => x.trim());
  require('fs').writeFileSync(require('path').join(EVD, 'J-15-aria-snapshot.yml'), snap);
  return { expectSent: false, status: 'Partial', checks: { fehlerZusammenfassungFokussiert: s1.errFocused, fehlerLinks: s1.errLinks > 0, schrittUeberschriftFokussiert: s2.headingFocused, fortschrittAriaCurrent: s1.progressCurrent, gruppenLegende: s1.legend, alleBedienelementeBenannt: !unnamed.length }, notes: `Schrittansage: „${s2.stepInfo}“; Fehlerbox role=${s1.errRole || '–'}, aria-live vorhanden=${s1.live}; unbenannt: ${unnamed.join(', ') || 'keine'}. Ein Test mit echtem Screenreader (NVDA/VoiceOver) wurde NICHT durchgeführt.` };
}]);
// (16) langsame / instabile Verbindung: Slow-3G-Drosselung, Abbruch beim ersten Absenden, Erfolg beim zweiten
J.push(['J-16', 'Langsame / instabile Verbindung', { entry: '/buchen/?leistung=eventfilm&paket=2h', goal: 'Anfrage trotz Verbindungsabbruch' }, async (page, A, log, ctx) => {
  const cdp = await ctx.newCDPSession(page);
  await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 400, downloadThroughput: 50 * 1024, uploadThroughput: 25 * 1024 });
  const t = Date.now(); await page.goto(base + '/buchen/?leistung=eventfilm&paket=2h', { timeout: 90000 }); const loadS = (Date.now() - t) / 1000;
  await A.next(); await A.next();
  await A.fill('ev_date', day(25)); await A.pick('ev_area', 'rm'); await A.fill('ev_city', 'Frankfurt');
  await A.next(); await contact(A); await A.next(); await A.check('consent'); await page.waitForTimeout(4200);
  await ctx.route('**/assets/mock/**', (r) => r.abort('internetdisconnected'));
  await A.send(); await page.waitForTimeout(1500);
  const msg = await page.evaluate(() => { const m = document.querySelector('form.rq .form-msg'); return m && !m.hidden ? m.textContent : ''; });
  const kept = await page.inputValue(`${F} [name="email"]`);
  const btnOk = await page.evaluate(() => !document.querySelector('form.rq [data-act="send"]').disabled);
  await ctx.unroute('**/assets/mock/**');
  await A.send();
  for (let i = 0; i < 40 && !log.formApi.length; i++) await page.waitForTimeout(100);
  await page.waitForTimeout(500);
  const ok = await page.evaluate(() => { const o = document.querySelector('.rq-ok'); return !!o && !o.hidden; });
  return { checks: { fehlermeldung: !!msg, datenErhalten: kept === CONTACT.email, erneutSendbar: btnOk, zweiterVersuchOk: ok }, notes: `Ladezeit gedrosselt ${loadS.toFixed(1)} s; Meldung: „${msg.trim().slice(0, 140)}“` };
}]);

(async () => {
  browser = await C.launch();
  for (const j of J) if (!ONLY || ONLY.includes(j[0])) await journey(...j);
  await browser.close();
  const sum = results.reduce((a, r) => (a[r.status] = (a[r.status] || 0) + 1, a), {});
  C.writeJSON(path.join(out, 'journeys.json'), { meta: { base, label, date: new Date().toISOString(), env: 'Chromium (Playwright), Testmodus – Übermittlungen abgefangen' }, summary: sum, results });
  const md = [`# Customer Journeys – ${label}`, '', `${base} · ${new Date().toISOString()} · Chromium · Übermittlungen im Testmodus abgefangen (kein Versand)`, '', `Ergebnis: ${JSON.stringify(sum)}`, '',
    C.mdTable(results, [{ key: 'id', title: 'ID' }, { key: 'title', title: 'Profil' }, { key: 'entry', title: 'Einstieg' }, { key: 'goal', title: 'Ziel' }, { key: 'interactions', title: 'Interaktionen', fmt: (r) => `${r.interactions} (${r.clicks} Klicks, ${r.inputs} Eingaben${r.keys ? ', ' + r.keys + ' Tasten' : ''})` }, { key: 'status', title: 'Status' }, { key: 'checks', title: 'Prüfpunkte', fmt: (r) => Object.entries(r.checks).map(([k, v]) => (v ? '✓ ' : '✗ ') + k).join('; ') + (r.error ? ' · Fehler: ' + r.error : '') }, { key: 'notes', title: 'Notizen' }])];
  fs.writeFileSync(path.join(out, 'journeys.md'), md.join('\n') + '\n');
  console.log(sum);
})();

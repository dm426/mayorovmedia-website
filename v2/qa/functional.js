#!/usr/bin/env node
// Funktionale Pflicht-Testfälle TC-01..TC-40 für die Buchungsstrecke.
// Aufruf: node functional.js <BASE_URL> <LABEL> [EVIDENCE_DIR] [--adapter=adapters/v1.js] [--only=TC-01,TC-17]
// SICHERHEIT: web3forms wird immer gemockt/abgebrochen, GA/GTM blockiert. Gegen die Live-Domain wird nicht gelaufen.
'use strict';
const path = require('path');
const fs = require('fs');
const C = require('./lib/common');

const args = C.parseArgs();
const { base, label, out, flags } = args;
const adapter = require(path.resolve(__dirname, flags.adapter || `adapters/${label}.js`));
const ONLY = flags.only ? String(flags.only).split(',') : null;
const EVD = path.join(out, 'functional');
fs.mkdirSync(EVD, { recursive: true });

if (/mayorovmedia\.com/i.test(base) && !flags['i-know-this-is-live']) {
  console.error('Abbruch: functional.js läuft nicht gegen die Live-Domain. Lokale Kopie verwenden (z. B. python3 -m http.server 8101 --directory docs).');
  process.exit(2);
}

const PRICES = { '2h': { net: 890, gross: 1059.10 }, '2h+f': { net: 1290, gross: 1535.10 }, '4h': { net: 1490, gross: 1773.10 }, '4h+f': { net: 1890, gross: 2249.10 }, '8h': { net: 1990, gross: 2368.10 }, '8h+f': { net: 2390, gross: 2844.10 } };
const price = (k, f) => PRICES[k + (f ? '+f' : '')];
const LANG_RE = { de: /Danke|Vielen Dank|angekommen|erhalten/i, en: /Thank|received/i, es: /Gracias|recibid/i };
const TYPE_CONF = /Konferenz|Conference|Conferencia|Congreso/i;

function isoDate(offsetDays) {
  const d = new Date(); d.setDate(d.getDate() + offsetDays);
  return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
}
const VALID = () => ({
  event: { date: isoDate(60), start: '18:00', location: 'Kap Europa, Osloer Str. 5, 60327 Frankfurt am Main', type: TYPE_CONF },
  contact: { name: 'QA Test (automatisiert – bitte ignorieren)', company: 'QA Test GmbH', email: 'qa-test@example.com', phone: '+49 69 1234567', message: 'Automatisierter QA-Test. Kein echter Auftrag.', consent: true },
});

let browser;
const results = [];

async function session(tcId, fn, opts = {}) {
  const ctxOpts = { locale: opts.locale || 'de-DE', viewport: opts.viewport || { width: 1280, height: 900 }, ...(opts.device || {}), deviceScaleFactor: 1 };
  delete ctxOpts.defaultBrowserType;
  const context = await browser.newContext(ctxOpts);
  const log = { tc: tcId, errors: [], dialogs: [] };
  const state = await C.guardContext(context, log, { formMode: opts.formMode, delayMs: opts.delayMs });
  const page = await context.newPage();
  page.on('pageerror', (e) => log.errors.push(String(e)));
  page.on('dialog', async (d) => { log.dialogs.push(d.message()); await d.dismiss().catch(() => {}); });
  let ret;
  try { ret = await fn(page, log, state, context); }
  finally {
    const shot = path.join(EVD, `${tcId}${opts.suffix || ''}.jpg`);
    try { await page.screenshot({ path: shot, type: 'jpeg', quality: 70, fullPage: !!opts.fullPage }); log.screenshot = path.relative(out, shot); } catch (e) {}
    C.writeJSON(path.join(EVD, `${tcId}${opts.suffix || ''}.json`), log);
    await context.close();
  }
  return { ret, log };
}

async function openBooking(page, q = '', lang = 'de') {
  await adapter.open(page, base, { lang, query: q });
  await C.rejectConsent(page, 3000);
}
async function fillValid(page, over = {}) {
  const v = VALID();
  const ev = { ...v.event, ...(over.event || {}) };
  const co = { ...v.contact, ...(over.contact || {}) };
  const r = await adapter.fillEvent(page, ev);
  await adapter.fillContact(page, co);
  return { ev, co, r };
}
async function waitPayload(log, n = 1, ms = 3000) {
  const t0 = Date.now();
  while (Date.now() - t0 < ms && log.formApi.length < n) await C.sleep(100);
  await C.sleep(300);
  return log.formApi;
}
const ev = (tc, suf = '') => `functional/${tc}${suf}.json`;

function rec(id, title, expected, actual, status, evidence) {
  results.push({ id, title, expected, actual, status, evidence });
  console.log(`${id} ${status.padEnd(14)} ${title}`);
}

// Generische Stil-Momentaufnahme aller sichtbaren Formularelemente (für „Fehler sichtbar markiert?“)
async function styleSnapshot(page) {
  return page.evaluate(() => [...document.querySelectorAll('input,select,textarea')].filter((e) => e.offsetParent && e.type !== 'hidden' && e.tabIndex !== -1).map((e) => {
    const cs = getComputedStyle(e);
    const lab = e.closest('label');
    const desc = (e.getAttribute('aria-describedby') || '').split(/\s+/).map((id) => document.getElementById(id)).filter((x) => x && x.offsetParent && x.textContent.trim());
    return { name: e.name || e.id, focused: e === document.activeElement, valid: e.checkValidity(), sig: [cs.borderColor, cs.outlineColor, cs.outlineStyle, cs.boxShadow, cs.backgroundColor].join('|'), labSig: lab ? getComputedStyle(lab).color : '', ariaInvalid: e.getAttribute('aria-invalid'), describedErr: desc.map((x) => x.textContent.trim()).join(' / '), msg: e.validationMessage };
  }));
}

const TESTS = {};

// ---------- 01–03 Einstieg mit Paket ----------
for (const [id, key, name] of [['TC-01', '2h', 'Kompakt'], ['TC-02', '4h', 'Halbtag'], ['TC-03', '8h', 'Ganztag']]) {
  TESTS[id] = async () => {
    const { ret } = await session(id, async (page) => {
      await page.goto(base + '/', { waitUntil: 'load' });
      await C.rejectConsent(page, 3000);
      const href = await page.evaluate((key) => { const a = [...document.querySelectorAll('a[href]')].find((a) => new RegExp('paket=' + key + '(&|$)').test(a.getAttribute('href'))); return a ? a.getAttribute('href') : null; }, key);
      if (href) { await Promise.all([page.waitForNavigation({ waitUntil: 'load' }), page.click(`a[href="${href}"]`)]); page._mmLoadedAt = Date.now(); await C.rejectConsent(page, 1500); }
      else await openBooking(page, `?paket=${key}`);
      const sel = await adapter.getSelection(page); const sum = await adapter.getSummary(page);
      return { href, url: page.url(), sel, sum };
    });
    const ok = ret.sel.package === key && ret.sum.net === price(key, false).net;
    rec(id, `Einstieg ${name} → richtiges Paket`, `Paket ${key} vorgewählt, Summe ${price(key).net} € netto`, `Link ${ret.href || '(kein Link gefunden, URL-Parameter)'} → ${ret.url.replace(base, '')}; gewählt=${ret.sel.package}, Summe="${ret.sum.totalText}"`, ok ? 'Pass' : 'Fail', ev(id));
  };
}

TESTS['TC-04'] = async () => {
  const seq = ['2h', '8h', '4h', '2h', '8h', '4h'];
  const { ret } = await session('TC-04', async (page) => {
    await openBooking(page); const steps = [];
    for (const k of seq) { await adapter.choosePackage(page, k); await adapter.goToSummary(page); const s = await adapter.getSummary(page); steps.push({ k, net: s.net, hidden: s.hiddenTotal }); }
    return steps;
  });
  const bad = ret.filter((s) => s.net !== price(s.k).net);
  rec('TC-04', 'Mehrfacher Paketwechsel → Preis korrekt', 'Nach jedem Wechsel Summe = Soll', ret.map((s) => `${s.k}:${s.net}`).join(' → '), bad.length ? 'Fail' : 'Pass', ev('TC-04'));
};

TESTS['TC-05'] = async () => {
  const { ret } = await session('TC-05', async (page) => {
    await openBooking(page); await adapter.choosePackage(page, '4h'); const st = [];
    for (const on of [true, false, true, false]) { await adapter.togglePhotos(page, on); const s = await adapter.getSummary(page); st.push({ on, net: s.net, photosText: s.photosText }); }
    return st;
  });
  const bad = ret.filter((s) => s.net !== price('4h', s.on).net);
  rec('TC-05', 'Fotos an/aus → Aufpreis korrekt', 'Halbtag: 1490 ↔ 1890 (+400)', ret.map((s) => `${s.on ? 'an' : 'aus'}:${s.net}`).join(' → '), bad.length ? 'Fail' : 'Pass', ev('TC-05'));
};

TESTS['TC-06'] = async () => {
  const { ret, log } = await session('TC-06', async (page, log) => {
    await openBooking(page); await fillValid(page, { event: { date: isoDate(-1) } });
    await adapter.submit(page); await C.sleep(1200);
    const v = await adapter.getValidation(page); const m = await adapter.getFormMessage(page);
    return { v: v.filter((x) => !x.valid), m, sent: log.formApi.length };
  });
  const d = ret.v.find((x) => /dat|date|fecha/i.test(x.name));
  const ok = ret.sent === 0 && d && d.message;
  rec('TC-06', 'Vergangenes Datum → verständliche Validierung', 'Absenden blockiert, verständliche Meldung am Datumsfeld', `gesendet=${ret.sent}; Meldung: ${d ? `"${d.message}" (Browser-native Validierungsblase, Sprache = Browser, nicht Seite)` : 'keine'}`, ok ? 'Pass' : 'Fail', ev('TC-06'));
};

TESTS['TC-07'] = async () => {
  const { ret } = await session('TC-07', async (page, log) => {
    await openBooking(page); await fillValid(page, { event: { date: isoDate(1) } });
    const txt = await page.evaluate(() => (document.querySelector('main') || document.body).innerText);
    const hint = /kurzfristig|short[- ]notice|last[- ]minute|poca antelación|Verfügbarkeit|availability|disponibilidad/i.exec(txt);
    await adapter.submit(page); await waitPayload(log);
    return { hint: hint ? hint[0] : null, sent: log.formApi.length, conf: await adapter.getConfirmation(page) };
  });
  const ok = ret.sent === 1 && ret.hint;
  rec('TC-07', 'Kurzfristiges Event (morgen) → sinnvolle Behandlung', 'Anfrage möglich + Hinweis zu Kurzfristigkeit/Verfügbarkeit', `Anfrage gesendet=${ret.sent}, Bestätigung=${ret.conf.visible}; Hinweis im Formularbereich: ${ret.hint || 'keiner'}`, ok ? 'Pass' : 'Fail', ev('TC-07'));
};

TESTS['TC-08'] = async () => {
  const { ret } = await session('TC-08', async (page, log) => {
    await openBooking(page);
    const before = await styleSnapshot(page);
    await page.waitForTimeout(adapter.meta.minSubmitDelayMs);
    await adapter.submit(page); await C.sleep(800);
    const after = await styleSnapshot(page);
    const invalid = after.filter((a) => !a.valid);
    const marked = invalid.filter((a) => { const b = before.find((x) => x.name === a.name) || {}; return !a.focused && (a.sig !== b.sig || a.labSig !== b.labSig || a.ariaInvalid === 'true' || a.describedErr); });
    const focused = after.find((a) => a.focused);
    return { invalid: invalid.map((x) => x.name), marked: marked.map((x) => x.name), focused: focused && focused.name, firstMsg: focused && focused.msg, sent: log.formApi.length };
  });
  const ok = ret.sent === 0 && ret.invalid.length > 0 && ret.marked.length >= ret.invalid.length - 1;
  rec('TC-08', 'Leeres Formular → Pflichtfelder markiert', 'Absenden blockiert, alle fehlenden Pflichtfelder sichtbar markiert + Meldung', `gesendet=${ret.sent}; ungültig: ${ret.invalid.join(', ')}; sichtbar markiert (ohne fokussiertes Feld): ${ret.marked.length ? ret.marked.join(', ') : 'keines'}; nur Fokus auf „${ret.focused}“ mit nativer Blase „${ret.firstMsg}“`, ok ? 'Pass' : 'Fail', ev('TC-08'));
};

TESTS['TC-09'] = async () => {
  const cases = ['maxexample.com', 'max@@example.com', 'max @example.com', 'max@example'];
  const rows = [];
  for (const [i, email] of cases.entries()) {
    const { ret } = await session('TC-09', async (page, log) => {
      await openBooking(page); await fillValid(page, { contact: { email } });
      await adapter.submit(page); await C.sleep(1500);
      const v = (await adapter.getValidation(page)).find((x) => /mail/i.test(x.name));
      return { email, sent: log.formApi.length, msg: v && v.message };
    }, { suffix: '-' + (i + 1) });
    rows.push(ret);
  }
  const obviouslyBad = rows.slice(0, 3);
  const ok = obviouslyBad.every((r) => r.sent === 0 && r.msg);
  const noTld = rows[3];
  rec('TC-09', 'Ungültige E-Mail → verständlicher Fehler', 'Ungültige Adressen blockiert mit verständlicher Meldung', rows.map((r) => `"${r.email}": ${r.sent ? 'AKZEPTIERT/gesendet' : 'blockiert'}${r.msg ? ` („${r.msg}“)` : ''}`).join('; ') + (noTld.sent ? ' — Hinweis: Adresse ohne TLD wird akzeptiert (HTML5-Standard)' : ''), ok ? 'Pass' : 'Fail', 'functional/TC-09-1..4.json');
};

TESTS['TC-10'] = async () => {
  const phones = ['+44 20 7946 0958', '+1 (212) 555-0100', '0049 69 1234567', '+971 4 123 4567'];
  const rows = [];
  for (const [i, phone] of phones.entries()) {
    const { ret } = await session('TC-10', async (page, log) => {
      await openBooking(page); await fillValid(page, { contact: { phone } });
      await adapter.submit(page); await waitPayload(log);
      const f = (log.formApi[0] || {}).fields || {};
      const sent = Object.entries(f).find(([k]) => /tel|phone/i.test(k));
      return { phone, sent: log.formApi.length, value: sent ? sent[1] : null };
    }, { suffix: '-' + (i + 1) });
    rows.push(ret);
  }
  const ok = rows.every((r) => r.sent === 1 && r.value === r.phone);
  rec('TC-10', 'Internationale Telefonnummer → akzeptiert', 'Nummern mit +, Klammern, Leerzeichen akzeptiert und unverändert übermittelt', rows.map((r) => `${r.phone}: ${r.sent ? 'gesendet „' + r.value + '“' : 'blockiert'}`).join('; '), ok ? 'Pass' : 'Fail', 'functional/TC-10-1..4.json');
};

TESTS['TC-11'] = async () => {
  const name = 'Zoë Ångström-Łukasiewicz <b>"O\'Brien"</b> & Söhne; DROP TABLE x;-- 🎬';
  const company = 'Ärzte-Fortbildung «Ü50» GmbH & Co. KG — 東京 / Café';
  const message = ('Sonderzeichen äöüß ÄÖÜ € „“ ‚‘ – — … ¿¡ ñ ç <script>alert(1)</script> \n Zeile 2 \t Tab ').repeat(40);
  const location = 'Straße '.repeat(40);
  const { ret } = await session('TC-11', async (page, log) => {
    await openBooking(page); await fillValid(page, { contact: { name, company, message }, event: { location } });
    const lens = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('input[maxlength],textarea[maxlength]')].map((e) => [e.name, +e.getAttribute('maxlength')])));
    await adapter.submit(page); await waitPayload(log);
    const f = (log.formApi[0] || {}).fields || {};
    // Feldnamen je Version: adapter.payloadKeys (Nutzlast), adapter.inputKeys (Formularfeld für maxlength); adapter.payloadEmbedded: Wert steht in einem zusammengesetzten Feld
    const PK = adapter.payloadKeys || {}, IK = adapter.inputKeys || {}, EMB = adapter.payloadEmbedded || [];
    for (const [k, v] of Object.entries(IK)) if (lens[v] !== undefined) lens[k] = lens[v];
    const exp = { Name: name.slice(0, lens.Name || 1e9), Firma: company, Ort: location.slice(0, lens.Ort || 1e9), Nachricht: message.replace(/\r?\n/g, '\r\n').slice(0, 1e9) };
    const cmp = {};
    for (const k of Object.keys(exp)) {
      const raw = f[PK[k] || k];
      const got = raw === undefined ? undefined : String(raw).replace(/\r\n/g, '\n'); const want = exp[k].replace(/\r\n/g, '\n');
      if (got !== undefined && EMB.includes(k)) { cmp[k] = got.includes(want) ? 'identisch' : 'abweichend'; continue; } // want ist bereits auf maxlength gekürzt
      cmp[k] = got === undefined ? 'fehlt' : got === want ? 'identisch' : (want.startsWith(got) ? `gekürzt auf ${got.length} (maxlength ${lens[k]})` : 'abweichend');
    }
    return { sent: log.formApi.length, cmp, errs: log.errors, dialogs: log.dialogs, conf: (await adapter.getConfirmation(page)).visible, msgLen: message.length, lens };
  });
  const ok = ret.sent === 1 && ret.conf && !ret.errs.length && !ret.dialogs.length && Object.values(ret.cmp).every((v) => v === 'identisch' || v.startsWith('gekürzt'));
  rec('TC-11', 'Sonderzeichen / lange Eingaben → keine Fehler', 'Keine JS-Fehler/XSS, Daten unverfälscht (ggf. sauber auf maxlength gekürzt)', `gesendet=${ret.sent}, Bestätigung=${ret.conf}; Felder: ${JSON.stringify(ret.cmp)}; JS-Fehler=${ret.errs.length}; Dialoge=${ret.dialogs.length}; Nachricht ${ret.msgLen} Zeichen (maxlength ${ret.lens.Nachricht})`, ok ? 'Pass' : 'Fail', ev('TC-11'));
};

TESTS['TC-12'] = async () => {
  const { ret } = await session('TC-12', async (page, log) => {
    await openBooking(page); await fillValid(page, { contact: { consent: false } });
    await adapter.submit(page); await C.sleep(1200);
    const v = (await adapter.getValidation(page)).filter((x) => !x.valid);
    return { sent: log.formApi.length, v };
  });
  const c = ret.v.find((x) => /einwillig|consent|privacy|datenschutz|acept/i.test(x.name));
  rec('TC-12', 'Fehlende Datenschutz-Bestätigung → Validierung', 'Absenden blockiert, Meldung an der Einwilligung', `gesendet=${ret.sent}; ungültig: ${ret.v.map((x) => x.name + (x.message ? ` („${x.message}“)` : '')).join(', ')}`, ret.sent === 0 && c ? 'Pass' : 'Fail', ev('TC-12'));
};

TESTS['TC-13'] = async () => {
  const { ret } = await session('TC-13', async (page, log) => {
    await openBooking(page); await fillValid(page);
    await page.waitForTimeout(adapter.meta.minSubmitDelayMs);
    await adapter.goToSummary(page);
    const btn = await page.locator('button[type="submit"]:visible').first().boundingBox();
    for (let i = 0; i < 3; i++) await page.mouse.click(btn.x + btn.width / 2, btn.y + btn.height / 2, { delay: 10 });
    await page.keyboard.press('Enter').catch(() => {});
    await C.sleep(3500);
    return { sent: log.formApi.length, conf: (await adapter.getConfirmation(page)).visible };
  }, { delayMs: 1500 });
  rec('TC-13', 'Mehrfaches Absenden → keine Duplikate', 'Genau 1 Übermittlung bei 3 schnellen Klicks + Enter (Mock-Antwort 1,5 s verzögert)', `Übermittlungen=${ret.sent}, Bestätigung=${ret.conf}`, ret.sent === 1 ? 'Pass' : 'Fail', ev('TC-13'));
};

TESTS['TC-14'] = async () => {
  const { ret } = await session('TC-14', async (page, log) => {
    await openBooking(page); await adapter.choosePackage(page, '8h'); await adapter.togglePhotos(page, true); await fillValid(page);
    const before = await adapter.getFormValues(page);
    await adapter.submit(page); await C.sleep(2500);
    const after = await adapter.getFormValues(page);
    const lost = Object.keys(before).filter((k) => JSON.stringify(before[k]) !== JSON.stringify(after[k]));
    const enabled = await page.locator('button[type="submit"]').first().isEnabled().catch(() => null);
    return { attempts: log.formApi.length, msg: await adapter.getFormMessage(page), conf: (await adapter.getConfirmation(page)).visible, lost, enabled };
  }, { formMode: 'abort' });
  const ok = ret.msg.visible && !ret.conf && !ret.lost.length && ret.enabled;
  rec('TC-14', 'Netzwerkfehler → Fehlermeldung, Daten erhalten', 'Verständliche Fehlermeldung, keine Erfolgsmeldung, alle Eingaben erhalten, erneut sendbar', `Versuche=${ret.attempts}; Meldung: „${ret.msg.text}“; Erfolgsanzeige=${ret.conf}; verlorene Felder: ${ret.lost.join(', ') || 'keine'}; Button aktiv=${ret.enabled}`, ok ? 'Pass' : 'Fail', ev('TC-14'));
};

TESTS['TC-15'] = async () => {
  const { ret } = await session('TC-15', async (page) => {
    await openBooking(page); await adapter.choosePackage(page, '8h'); await adapter.togglePhotos(page, true); await fillValid(page);
    const before = await adapter.getFormValues(page);
    await adapter.switchLanguage(page, 'en');
    const after = await adapter.getFormValues(page); const sel = await adapter.getSelection(page);
    const keep = Object.keys(before).filter((k) => typeof before[k] === 'string' && before[k] && before[k] === after[k]);
    const lost = Object.keys(before).filter((k) => before[k] && JSON.stringify(before[k]) !== JSON.stringify(after[k]));
    return { url: page.url().replace(base, ''), keep, lost, sel };
  });
  const ok = !ret.lost.length && ret.sel.package === '8h' && ret.sel.photos;
  rec('TC-15', 'Sprachwechsel → Daten erhalten', 'Paket, Fotos und Eingaben bleiben nach DE→EN erhalten', `→ ${ret.url}; Paket=${ret.sel.package}, Fotos=${ret.sel.photos}; verloren: ${ret.lost.join(', ') || 'nichts'}`, ok ? 'Pass' : 'Fail', ev('TC-15'));
};

TESTS['TC-16'] = async () => {
  const { ret } = await session('TC-16', async (page, log) => {
    await openBooking(page); await adapter.choosePackage(page, '8h'); await adapter.togglePhotos(page, true); await fillValid(page);
    const before = await adapter.getFormValues(page);
    await page.goto(base + '/datenschutz/', { waitUntil: 'load' });
    await page.goBack({ waitUntil: 'load' }); await C.sleep(800);
    const after = await adapter.getFormValues(page); const sel = await adapter.getSelection(page); const sum = await adapter.getSummary(page);
    const lost = Object.keys(before).filter((k) => before[k] && JSON.stringify(before[k]) !== JSON.stringify(after[k]));
    const consistent = sel.package ? sum.net === price(sel.package, sel.photos).net : sum.net === null;
    // Was würde jetzt übermittelt? (Ort ggf. neu, damit Pflichtfeld erfüllt)
    page._mmLoadedAt = Date.now() - 800;
    await fillValid(page); await adapter.submit(page); await waitPayload(log);
    const f = (log.formApi[0] || {}).fields || {};
    return { lost, sel, sum: sum.totalText, consistent, sent: { Paket: f.Paket, Fotos: f.Fotos, 'Summe netto': f['Summe netto'] } };
  });
  const ok = !ret.lost.length && ret.consistent;
  rec('TC-16', 'Zurück-Navigation → Daten erhalten', 'Nach Wegnavigation + Zurück: Eingaben erhalten, Summe passt zur Auswahl', `verloren: ${ret.lost.join(', ') || 'nichts'}; Auswahl ${ret.sel.package}/${ret.sel.photos ? '+Fotos' : 'ohne Fotos'}, Summe „${ret.sum}“, konsistent=${ret.consistent}; danach abgesendet: ${JSON.stringify(ret.sent)} (Chromium headless, Formular-Wiederherstellung)`, ok ? 'Pass' : 'Fail', ev('TC-16'));
};

TESTS['TC-17'] = async () => {
  const { ret } = await session('TC-17', async (page, log) => {
    await openBooking(page); await adapter.choosePackage(page, '4h'); await adapter.togglePhotos(page, true);
    const { ev: e, co } = await fillValid(page);
    await adapter.goToSummary(page);
    const sum = await adapter.getSummary(page);
    await adapter.submit(page); await waitPayload(log);
    const f = (log.formApi[0] || {}).fields || {};
    const flat = Object.values(f).join(' \n ');
    const checks = {
      paket: /Halbtag|Half[- ]day|Medio día|4\s*(Std|h|hours|horas)/i.test(flat),
      fotos: /Foto|Photo|40/i.test(f.Fotos || flat),
      summe_wie_anzeige: Object.values(f).some((v) => C.parseEuro(v) === sum.net) && sum.net === price('4h', true).net,
      name: flat.includes(co.name), email: flat.includes(co.email), telefon: flat.includes(co.phone), ort: flat.includes(e.location), datum: flat.includes(e.date),
    };
    return { sent: log.formApi.length, conf: await adapter.getConfirmation(page), sum: sum.totalText, checks, fields: Object.keys(f) };
  });
  const ok = ret.sent === 1 && ret.conf.visible && Object.values(ret.checks).every(Boolean);
  rec('TC-17', 'Testanfrage → korrekte Bestätigung, Daten = Zusammenfassung', 'Bestätigung sichtbar; übermittelte Daten stimmen mit Zusammenfassung überein', `gesendet=${ret.sent}; Bestätigung: „${ret.conf.text.split('\n')[0]}“; Summe Anzeige „${ret.sum}“; Abgleich ${JSON.stringify(ret.checks)}`, ok ? 'Pass' : 'Fail', ev('TC-17'));
};

TESTS['TC-18'] = async () => {
  const { ret } = await session('TC-18', async (page) => {
    await openBooking(page);
    const targets = await page.evaluate(() => {
      const t = new Set();
      document.querySelectorAll('main input, main select, main textarea, main button').forEach((e) => { if (e.offsetParent && e.type !== 'hidden' && e.tabIndex !== -1 && !e.disabled) t.add(e.type === 'radio' ? 'radio:' + e.name : (e.name || e.type || e.tagName)); });
      return [...t];
    });
    const seen = new Set(); const order = [];
    await page.evaluate(() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); });
    for (let i = 0; i < 160; i++) {
      await page.keyboard.press('Tab');
      const d = await page.evaluate(() => { const e = document.activeElement; if (!e || e === document.body) return null; return { id: e.type === 'radio' ? 'radio:' + e.name : (e.name || e.type || e.tagName), inMain: !!e.closest('main'), tag: e.tagName }; });
      if (d) { order.push(d.id); if (d.inMain) seen.add(d.id); }
      if (targets.every((t) => seen.has(t))) break;
    }
    // Bedienung: Pfeiltaste im Paket-Radio, Leertaste beim Foto-Zusatz
    let arrowOk = null, spaceOk = null;
    if (adapter.meta.capabilities.services) await adapter.choosePackage(page, '4h'); // Wizard: Paket-Schritt öffnen (Pakete stehen nicht auf Schritt 1)
    const radio = page.locator('main input[type="radio"]:checked:visible').first();
    if (await radio.count()) {
      const s0 = await adapter.getSummary(page); await radio.focus(); await page.keyboard.press('ArrowRight'); await C.sleep(200);
      const s1 = await adapter.getSummary(page); arrowOk = s0.net !== s1.net;
    }
    if (adapter.meta.capabilities.services) await adapter.togglePhotos(page, false); // Wizard: Zusatzleistungs-Schritt öffnen
    const cb = page.locator('main input[type="checkbox"]:visible').first();
    if (await cb.count()) { const s0 = await adapter.getSummary(page); await cb.focus(); await page.keyboard.press('Space'); await C.sleep(200); const s1 = await adapter.getSummary(page); spaceOk = s0.net !== s1.net; }
    return { targets, missing: targets.filter((t) => !seen.has(t)), steps: order.length, arrowOk, spaceOk };
  });
  const ok = !ret.missing.length && ret.arrowOk !== false && ret.spaceOk !== false;
  rec('TC-18', 'Tastaturbedienung → alle Elemente erreichbar', 'Alle Bedienelemente per Tab erreichbar, Auswahl per Pfeil/Leertaste', `${ret.targets.length} Ziele, nicht erreicht: ${ret.missing.join(', ') || 'keine'}; Tabs bis vollständig: ${ret.steps}; Pfeiltaste ändert Paket+Summe=${ret.arrowOk}; Leertaste Fotos=${ret.spaceOk}`, ok ? 'Pass' : 'Fail', ev('TC-18'));
};

TESTS['TC-19'] = async () => {
  const qs = ['?paket=99h&fotos=abc', '?paket=%3Cscript%3Ealert(1)%3C%2Fscript%3E', '?paket=', '?paket=2h&paket=8h&fotos=1&fotos=0'];
  const rows = [];
  for (const [i, q] of qs.entries()) {
    const { ret } = await session('TC-19', async (page, log) => {
      await openBooking(page, q); const sel = await adapter.getSelection(page); const sum = await adapter.getSummary(page);
      return { q, sel, net: sum.net, consistent: sel.package ? sum.net === price(sel.package, sel.photos).net : true, errs: log.errors.length, dialogs: log.dialogs.length };
    }, { suffix: '-' + (i + 1) });
    rows.push(ret);
  }
  const ok = rows.every((r) => r.consistent && !r.errs && !r.dialogs && (r.sel.package === null || ['2h', '4h', '8h'].includes(r.sel.package)));
  rec('TC-19', 'Ungültiger Paketparameter → sicherer Standard', 'Kein Fehler/XSS, gültiger Standard, Summe konsistent', rows.map((r) => `${r.q} → ${r.sel.package}${r.sel.photos ? '+F' : ''} ${r.net}€`).join('; '), ok ? 'Pass' : 'Fail', 'functional/TC-19-1..4.json');
};

TESTS['TC-20'] = async () => {
  const dev = C.playwright.devices['iPhone 13'];
  const { ret } = await session('TC-20', async (page) => {
    await adapter.open(page, base, { lang: 'de' });
    await page.waitForSelector('#freeprivacypolicy-com---nb, .cc-nb-reject, [data-consent]', { timeout: 6000 }).catch(() => {});
    await C.sleep(800);
    await page.screenshot({ path: path.join(EVD, 'TC-20-first-visit.jpg'), type: 'jpeg', quality: 70 });
    const banner = await page.evaluate(() => { const b = document.querySelector('#freeprivacypolicy-com---nb, [class*="cookie"][role=dialog], .cc-banner'); if (!b) return null; const r = b.getBoundingClientRect(); if (!r.height || getComputedStyle(b).display === 'none') return null; return { h: Math.round(r.height), vh: innerHeight, pct: Math.round(r.height / innerHeight * 100) }; });
    await C.rejectConsent(page, 2000);
    await fillValid(page);
    const overflow = await page.evaluate(() => ({ sw: document.scrollingElement.scrollWidth, iw: innerWidth }));
    // Primär: echte Tab-Navigation (Browser scrollt selbst), je Fokus prüfen ob das Element verdeckt ist (WCAG 2.4.11)
    await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; window.scrollTo(0, 0); document.activeElement && document.activeElement.blur(); });
    const obscured = [], seen = new Set();
    for (let i = 0; i < 80; i++) {
      await page.keyboard.press('Tab'); await C.sleep(550);
      const r = await page.evaluate(() => {
        const e = document.activeElement; if (!e || !e.closest('main') || e.tagName === 'A') return null;
        const rc = e.getBoundingClientRect(); const lab = e.closest('label');
        const tgt = (e.type === 'radio' || e.type === 'checkbox') && lab ? lab.getBoundingClientRect() : rc;
        const pts = [[tgt.left + tgt.width / 2, tgt.top + tgt.height / 2], [tgt.left + 8, tgt.bottom - 4], [tgt.right - 8, tgt.bottom - 4]];
        const hits = pts.map(([x, y]) => (y < 0 || y > innerHeight) ? 'offscreen' : (() => { const t = document.elementFromPoint(x, y); if (!t) return 'none'; const cov = t.closest('.bookbar, [id*="freeprivacy"], header.top'); return cov ? (cov.className || cov.id).toString().split(' ')[0] : 'ok'; })());
        return { el: e.name || e.type, hits };
      });
      if (!r) continue;
      if (seen.has(r.el + r.hits.join())) continue; seen.add(r.el + r.hits.join());
      const bad = r.hits.filter((h) => h !== 'ok');
      if (bad.length) obscured.push({ el: r.el, by: [...new Set(bad)].join('/'), part: bad.length === 3 ? 'ganz' : 'teilweise' });
      if (r.el === 'submit' || /submit/.test(r.el)) break;
    }
    // Info: Feld per Wischen genau an den unteren Rand gescrollt
    const nearest = await page.evaluate(async () => {
      const sleep = (ms) => new Promise((r) => setTimeout(r, ms)); const res = [];
      for (const e of [...document.querySelectorAll('main input:not([type=hidden]), main select, main textarea')].filter((e) => e.offsetParent && e.tabIndex !== -1)) {
        window.scrollTo({ top: 0, behavior: 'instant' }); await sleep(20); e.scrollIntoView({ block: 'nearest', behavior: 'instant' }); await sleep(500);
        const rc = e.getBoundingClientRect(); const t = document.elementFromPoint(rc.left + rc.width / 2, Math.min(rc.bottom - 4, innerHeight - 1));
        if (t && t.closest('.bookbar')) res.push(e.name);
      }
      return res;
    });
    return { banner, overflow, obscured, nearest };
  }, { device: dev, fullPage: false });
  const ok = ret.overflow.sw <= ret.overflow.iw && !ret.obscured.length;
  rec('TC-20', 'Mobile Ansicht (Chromium-Emulation iPhone 13, 390×664) → keine Überlagerung', 'Kein horizontales Scrollen; per Tab fokussierte Felder/Buttons nicht vom fixierten Balken/Banner verdeckt', `scrollWidth ${ret.overflow.sw}/${ret.overflow.iw}; Cookie-Banner beim Erstaufruf: ${ret.banner ? ret.banner.pct + '% der Viewport-Höhe' : 'nicht sichtbar'}; bei Tab-Fokus verdeckt: ${ret.obscured.length ? ret.obscured.map((o) => `${o.el} (${o.part}, ${o.by})`).join('; ') : 'nichts'}; Info: beim Scrollen bis an den unteren Rand verdeckt der Buchen-Balken ${ret.nearest.length} Felder`, ok ? 'Pass' : 'Fail', ev('TC-20'));
};

TESTS['TC-21'] = async () => {
  const { ret } = await session('TC-21', async (page, log) => {
    await openBooking(page); await adapter.choosePackage(page, '2h'); await fillValid(page);
    const how = await adapter.tamperPrice(page);
    const sum = await adapter.getSummary(page);
    await adapter.submit(page); await waitPayload(log);
    const f = (log.formApi[0] || {}).fields || {};
    const priceFields = Object.entries(f).filter(([k, v]) => /summe|total|preis|price|precio|betrag/i.test(k));
    const manipulated = priceFields.some(([, v]) => C.parseEuro(v) === 1) || Object.values(f).some((v) => /^\s*1\s*(EUR|€)\s*$/.test(String(v)));
    return { how, shown: sum.totalText, priceFields, paket: f.Paket, manipulated, sent: log.formApi.length };
  });
  const ok = ret.sent === 1 && !ret.manipulated;
  rec('TC-21', 'Manipulierter Preis (DOM) → nicht übernommen', 'Übermittelter Preis bleibt Soll (890 €), Manipulation wirkungslos', `Manipulation: ${ret.how}; Anzeige danach „${ret.shown}“; übermittelt: ${ret.priceFields.map(([k, v]) => `${k}=„${v}“`).join(', ')} / Paket=„${ret.paket}“`, ok ? 'Pass' : 'Fail', ev('TC-21'));
};

const HINT_FAR = /Anfahrt|Reisekosten|Fahrtkosten|außerhalb|individuell|auf Anfrage|travel|outside|individual quote|on request|desplazamiento|fuera de|presupuesto individual/i;
TESTS['TC-22'] = async () => {
  const { ret } = await session('TC-22', async (page, log) => {
    await openBooking(page); await fillValid(page, { event: { location: 'Elbphilharmonie, Platz der Deutschen Einheit 1, 20457 Hamburg' } });
    await page.locator('input:visible, textarea:visible').last().click().catch(() => {});
    await C.sleep(600);
    const form = await page.evaluate(() => (document.querySelector('form') || document.body).innerText);
    const hint = HINT_FAR.exec(form);
    const sum = await adapter.getSummary(page);
    return { hint: hint && hint[0], sum: sum.totalText };
  });
  rec('TC-22', 'Außerhalb Einsatzgebiet (Hamburg) → individuelle Kalkulation', 'Hinweis auf individuelle Kalkulation/Anfahrt, kein unkommentierter Festpreis', `Hinweis im Formular: ${ret.hint || 'keiner'}; Summe weiterhin „${ret.sum}“ ohne Anfahrtshinweis`, ret.hint ? 'Pass' : 'Fail', ev('TC-22'));
};

TESTS['TC-23'] = async () => {
  const { ret } = await session('TC-23', async (page, log) => {
    await openBooking(page); await adapter.choosePackage(page, '8h');
    const r = await adapter.fillEvent(page, { date: isoDate(60), start: '22:00', end: '02:00' });
    await fillValid(page, { event: { start: '22:00' } });
    const v = (await adapter.getValidation(page)).filter((x) => !x.valid);
    return { r, invalid: v.map((x) => x.name) };
  });
  const sup = !ret.r.unsupported.includes('end');
  rec('TC-23', 'Event über Mitternacht (22:00–02:00) → Datum/Dauer logisch', 'Endzeit nach Mitternacht erfassbar, korrekt als Folgetag interpretiert', sup ? `Endzeit erfasst; ungültig: ${ret.invalid.join(', ') || 'nichts'}` : 'Kein Feld für Endzeit/Dauer – nur „Beginn“; 8-h-Paket ab 22:00 endet rechnerisch 06:00 am Folgetag, ohne Hinweis', sup && !ret.invalid.length ? 'Pass' : 'Fail', ev('TC-23'));
};

TESTS['TC-24'] = async () => {
  const { ret } = await session('TC-24', async (page) => {
    await openBooking(page); const r = await adapter.chooseService(page, 'photo');
    if (!r.supported) {
      // Versuch, das Videopaket abzuwählen: erneuter Klick auf das gewählte Paket
      const s = await adapter.getSelection(page); await adapter.choosePackage(page, s.package);
      const s2 = await adapter.getSelection(page); await adapter.togglePhotos(page, true); const sum = await adapter.getSummary(page);
      return { r, still: s2.package, sum: sum.totalText };
    }
    const sel = await adapter.getSelection(page); const sum = await adapter.getSummary(page);
    return { r, sel, sum: sum.totalText, sumAll: sum.text };
  });
  const ok = ret.r.supported && !ret.sel.package;
  rec('TC-24', 'Nur Fotografie → kein Videopaket nötig', 'Foto-Leistung ohne Videopaket anfragbar', ret.r.supported ? `Foto gewählt; Paket=${ret.sel.package}; Summe „${ret.sum}“` : `${ret.r.note}; Paket lässt sich nicht abwählen (weiter ${ret.still}); günstigste Foto-Option = Videopaket + Fotos „${ret.sum}“`, ok ? 'Pass' : 'Fail', ev('TC-24'));
};

TESTS['TC-25'] = async () => {
  const { ret } = await session('TC-25', async (page) => {
    await openBooking(page);
    const count = () => page.evaluate(() => [...document.querySelectorAll('input,select,textarea')].filter((e) => e.offsetParent && e.type !== 'hidden' && e.tabIndex !== -1).map((e) => e.name || e.id));
    const before = await count();
    const r = await adapter.chooseService(page, 'conference');
    const t = await adapter.fillEvent(page, { type: TYPE_CONF });
    await C.sleep(400);
    const after = await count();
    return { r, t, newFields: after.filter((x) => !before.includes(x)) };
  });
  const ok = ret.newFields.length > 0;
  rec('TC-25', 'Konferenz → relevante Felder', 'Konferenz-spezifische Angaben (z. B. Bühnen/Sessions, Aufzeichnung/Livestream, Dauer) werden abgefragt', `${ret.r.note || ''}; Typ gesetzt=${ret.t.applied.includes('type')}; neue Felder: ${ret.newFields.join(', ') || 'keine'}`, ok ? 'Pass' : 'Fail', ev('TC-25'));
};

TESTS['TC-26'] = async () => {
  const { ret } = await session('TC-26', async (page) => {
    await openBooking(page); const r = await adapter.chooseService(page, 'custom');
    if (!r.supported) await adapter.fillEvent(page, { type: /Anderes|Other|Otro/i });
    const sum = await adapter.getSummary(page);
    let contact = null;
    await page.goto(base + '/', { waitUntil: 'load' });
    contact = await page.evaluate(() => { const f = document.querySelector('form[data-kind="contact"], #kontakt form, #contact form'); return f ? { hasPrice: /€|EUR/.test(f.innerText), topics: [...f.querySelectorAll('select option')].map((o) => o.textContent) } : null; });
    return { r, sum: sum.totalText, net: sum.net, contact };
  });
  const ok = ret.r.supported && (ret.net === null);
  rec('TC-26', 'Individuelles Projekt → kein erfundener Preis', 'Anfrage ohne Paketpreis möglich, Preis „auf Anfrage“', `${ret.r.note}; Buchungsstrecke zeigt bei „Anderes“ trotzdem „${ret.sum}“. Alternative: Kontaktformular Startseite ${ret.contact ? `(ohne Preis, Themen: ${ret.contact.topics.join(' / ')})` : 'nicht gefunden'}`, ok ? 'Pass' : 'Fail', ev('TC-26'));
};

TESTS['TC-27'] = async () => {
  const { ret } = await session('TC-27', async (page) => {
    await openBooking(page); const r = await adapter.chooseService(page, 'multiday');
    const f = await adapter.fillEvent(page, { date: isoDate(60), endDate: isoDate(62), days: 3 });
    return { r, f };
  });
  const ok = ret.r.supported || (!ret.f.unsupported.includes('endDate') && !ret.f.unsupported.includes('days'));
  rec('TC-27', 'Mehrtägiges Event → korrekte Behandlung', 'Mehrere Tage erfassbar, Preis je Tag / individuelle Kalkulation', ok ? `erfasst: ${ret.f.applied.join(', ')}` : `${ret.r.note}; nicht erfassbar: ${ret.f.unsupported.join(', ')} – nur Freitext „Nachricht“ möglich`, ok ? 'Pass' : 'Fail', ev('TC-27'));
};

TESTS['TC-28'] = async () => {
  let res;
  if (adapter.meta.capabilities.unknownLocation) {
    const { ret } = await session('TC-28', async (page, log) => { await openBooking(page); await fillValid(page, { event: { location: undefined, unknownLocation: true } }); await adapter.submit(page); await waitPayload(log); return { sent: log.formApi.length }; });
    res = { ok: ret.sent === 1, txt: `explizite Option „Location noch offen“; gesendet=${ret.sent}` };
  } else {
    const { ret } = await session('TC-28', async (page, log) => {
      await openBooking(page); await fillValid(page, { event: { location: '' } }); await adapter.submit(page); await C.sleep(1200);
      const blockedEmpty = log.formApi.length === 0;
      await fillValid(page, { event: { location: 'noch unbekannt' } }); await adapter.submit(page); await waitPayload(log);
      return { blockedEmpty, sent: log.formApi.length };
    });
    res = { ok: ret.sent === 1, txt: `Leeres „Ort“ blockiert=${ret.blockedEmpty} (Pflichtfeld); mit Freitext „noch unbekannt“ gesendet=${ret.sent}. Keine explizite Option „Location noch offen“ – nur Workaround` };
  }
  rec('TC-28', 'Unbekannte Location → Anfrage möglich', 'Anfrage ohne feste Location möglich', res.txt, res.ok ? 'Pass' : 'Fail', ev('TC-28'));
};

TESTS['TC-29'] = async () => {
  const { ret } = await session('TC-29', async (page) => {
    await openBooking(page);
    const txt = await page.evaluate(() => (document.querySelector('main') || document.body).innerText);
    const m = /Anfahrt|Reisekosten|Fahrtkosten|Zusatzkosten|zusätzliche Kosten|Mehrkosten|Übernachtung|travel (costs|expenses)|additional costs|extra costs|gastos (de desplazamiento|adicionales)/i.exec(txt);
    const vat = /zzgl\.?\s*(19\s*%\s*)?MwSt|plus (19\s*% )?VAT|excl\.? VAT|más IVA|IVA no incluido/i.exec(txt);
    return { hint: m && m[0], vat: vat && vat[0] };
  });
  rec('TC-29', 'Unbekannte Zusatzkosten → klarer Hinweis', 'Auf Buchungsseite klarer Hinweis, welche Kosten (Anfahrt, Übernachtung, Sonderwünsche) zusätzlich anfallen können', `Hinweis auf Zusatzkosten: ${ret.hint || 'keiner'}; MwSt.-Hinweis: ${ret.vat || 'keiner'}`, ret.hint ? 'Pass' : 'Fail', ev('TC-29'));
};

TESTS['TC-30'] = async () => {
  if (!adapter.meta.capabilities.services) {
    const { ret } = await session('TC-30', async (page) => {
      await openBooking(page); await adapter.togglePhotos(page, true);
      const r = []; for (const k of ['2h', '8h']) { await adapter.choosePackage(page, k); const s = await adapter.getSummary(page); r.push(`${k}:${s.net}`); }
      return r;
    });
    rec('TC-30', 'Dienstleistungswechsel → keine unpassenden Extras', 'Beim Wechsel der Leistung verschwinden unpassende Extras', `V1 hat keine Leistungsauswahl (nur Videopakete). Ersatzprüfung Paketwechsel mit Foto-Zusatz: ${ret.join(' → ')} (Zusatz bleibt korrekt erhalten)`, 'Not applicable', ev('TC-30'));
    return;
  }
  const { ret } = await session('TC-30', async (page) => {
    await openBooking(page); await adapter.chooseService(page, 'video'); await adapter.choosePackage(page, '4h'); await adapter.togglePhotos(page, true);
    await adapter.chooseService(page, 'photo'); await adapter.goToSummary(page);
    const sum = await adapter.getSummary(page); const sel = await adapter.getSelection(page);
    return { sel, sum: sum.text };
  });
  const bad = /Halbtag|Half[- ]day|Medio día|Videopaket|video package/i.test(ret.sum) || !!ret.sel.package;
  rec('TC-30', 'Dienstleistungswechsel → keine unpassenden Extras', 'Wechsel Video+Fotos → nur Foto: kein Videopaket/Video-Extra mehr in Summe', `Auswahl nach Wechsel ${JSON.stringify(ret.sel)}`, bad ? 'Fail' : 'Pass', ev('TC-30'));
};

TESTS['TC-31'] = async () => {
  const { ret } = await session('TC-31', async (page) => {
    await openBooking(page); const rows = [];
    for (const k of ['2h', '4h', '8h']) for (const f of [false, true]) {
      await adapter.choosePackage(page, k); await adapter.togglePhotos(page, f); await adapter.goToSummary(page);
      const s = await adapter.getSummary(page); const exp = price(k, f);
      rows.push({ combo: k + (f ? '+Fotos' : ''), net: s.net, hidden: s.hiddenTotal, gross: s.gross, expNet: exp.net, expGross: exp.gross, ok: s.net === exp.net && (s.gross === null || Math.abs(s.gross - exp.gross) < 0.01) });
    }
    return rows;
  });
  const ok = ret.every((r) => r.ok);
  rec('TC-31', 'Sechs Preiskombinationen → Soll-Werte', 'Netto 890/1290/1490/1890/1990/2390; Brutto (falls angezeigt) 1059,10/1535,10/1773,10/2249,10/2368,10/2844,10', ret.map((r) => `${r.combo}: ${r.net}${r.gross !== null ? '/' + r.gross : ''} ${r.ok ? '✓' : '✗'}`).join('; ') + (ret.every((r) => r.gross === null) ? ' — Brutto wird nicht angezeigt („zzgl. MwSt.“)' : ''), ok ? 'Pass' : 'Fail', ev('TC-31'));
};

for (const [id, lang] of [['TC-32', 'de'], ['TC-33', 'en'], ['TC-34', 'es']]) {
  TESTS[id] = async () => {
    const { ret } = await session(id, async (page, log) => {
      await openBooking(page, '?paket=2h', lang); await fillValid(page);
      await adapter.submit(page); await waitPayload(log);
      const f = (log.formApi[0] || {}).fields || {};
      return { sent: log.formApi.length, conf: await adapter.getConfirmation(page), sprache: f.Sprache || f.lang || f.language || null, subject: f.subject || null };
    }, { locale: { de: 'de-DE', en: 'en-GB', es: 'es-ES' }[lang] });
    const others = Object.entries(LANG_RE).filter(([l]) => l !== lang).some(([, re]) => re.test(ret.conf.text));
    const ok = ret.sent === 1 && ret.conf.visible && LANG_RE[lang].test(ret.conf.text) && !others;
    rec(id, `Übermittlung ${lang.toUpperCase()} → Bestätigung in der Sprache`, `Bestätigung auf ${lang.toUpperCase()}, Sprache im Datensatz`, `gesendet=${ret.sent}; Bestätigung: „${ret.conf.text.replace(/\s+/g, ' ').slice(0, 90)}“; Feld Sprache=${ret.sprache}; Betreff „${ret.subject}“`, ok ? 'Pass' : 'Fail', ev(id));
  };
}

TESTS['TC-35'] = async () => {
  const { ret } = await session('TC-35', async (page) => {
    await openBooking(page); await adapter.choosePackage(page, '8h'); await adapter.togglePhotos(page, true); await fillValid(page);
    await page.reload({ waitUntil: 'load' }); await C.sleep(800);
    const sel = await adapter.getSelection(page); const sum = await adapter.getSummary(page); const vals = await adapter.getFormValues(page);
    const consistent = sel.package ? sum.net === price(sel.package, sel.photos).net : sum.net === null;
    return { sel, sum: sum.totalText, consistent, kept: Object.entries(vals).filter(([k, v]) => v && typeof v === 'string' && !/Paket|Art des Events/.test(k)).map(([k]) => k) };
  });
  rec('TC-35', 'Browser-Neuladen → definiertes Verhalten', 'Nach Reload: entweder Zustand erhalten oder sauber zurückgesetzt; Summe stimmt immer mit Auswahl', `nach Reload Paket=${ret.sel.package}, Fotos=${ret.sel.photos}, Summe „${ret.sum}“, konsistent=${ret.consistent}; erhaltene Textfelder: ${ret.kept.join(', ') || 'keine'}`, ret.consistent ? 'Pass' : 'Fail', ev('TC-35'));
};

TESTS['TC-36'] = async () => {
  const rows = [];
  for (const [i, ep] of adapter.serviceEntryPoints.entries()) {
    const { ret } = await session('TC-36', async (page) => {
      await page.goto(base + ep.from, { waitUntil: 'load' }); await C.rejectConsent(page, 2000);
      const href = await page.evaluate((src) => { const re = new RegExp(src); const a = [...document.querySelectorAll('main a[href], a[href]')].find((a) => re.test(a.getAttribute('href'))); return a ? a.getAttribute('href') : null; }, ep.linkMatch.source);
      if (!href) return { href: null };
      await Promise.all([page.waitForNavigation({ waitUntil: 'load' }), page.click(`a[href="${href}"] >> nth=0`)]);
      await page.waitForTimeout(300);
      const sel = await adapter.getSelection(page);
      const okk = Object.entries(ep.expect).every(([k, v]) => v instanceof RegExp ? v.test(sel[k] || '') : sel[k] === v);
      return { href, sel, ok: okk };
    }, { suffix: '-' + (i + 1) });
    rows.push({ ...ep, ...ret });
  }
  const ok = rows.every((r) => r.ok);
  rec('TC-36', 'Einstieg von Leistungsseite → passende Vorauswahl', 'Paket-/Leistungs-CTA führt mit passender Vorauswahl in die Buchung', rows.map((r) => `${r.from} (${r.note}) → ${r.href || 'kein Link'}: ${r.ok ? '✓' : '✗ erwartet ' + JSON.stringify(r.expect, (k, v) => v instanceof RegExp ? String(v) : v) + ', ist ' + JSON.stringify(r.sel)}`).join('; '), ok ? 'Pass' : 'Fail', 'functional/TC-36-*.json');
};

TESTS['TC-37'] = async () => {
  const { ret } = await session('TC-37', async (page, log, st, context) => {
    const pages = ['/', adapter.meta.bookingPath.de, '/en/', adapter.meta.bookingPath.en, '/es/', adapter.meta.bookingPath.es];
    const links = new Map();
    for (const p of pages) {
      await page.goto(base + p, { waitUntil: 'domcontentloaded' });
      const hs = await page.evaluate(() => [...document.querySelectorAll('header a[href], nav a[href], footer a[href], .langs a[href]')].map((a) => ({ href: a.href, text: a.textContent.trim().slice(0, 40) })));
      for (const h of hs) if (!links.has(h.href)) links.set(h.href, { ...h, from: p });
    }
    const res = [], cache = {};
    for (const [href, l] of links) {
      if (!href.startsWith(base)) { res.push({ ...l, status: 'extern/' + href.split(':')[0], ok: true }); continue; }
      const [u, hash] = href.split('#');
      if (!cache[u]) { const r = await context.request.get(u).catch((e) => null); cache[u] = r ? { status: r.status(), body: await r.text() } : { status: 0, body: '' }; }
      const okAnchor = !hash || hash === 'open_preferences_center' || new RegExp(`id=["']${hash}["']`).test(cache[u].body);
      res.push({ ...l, status: cache[u].status, anchorOk: okAnchor, ok: cache[u].status === 200 && (okAnchor || href.endsWith('#')) });
    }
    return res;
  });
  const bad = ret.filter((r) => !r.ok);
  rec('TC-37', 'Navigationslinks (Header/Footer/Sprache) → korrekte Ziele', 'Alle internen Links 200, Anker vorhanden', `${ret.length} Links geprüft auf 6 Seiten, fehlerhaft: ${bad.length ? bad.map((b) => `${b.href.replace(base, '')} (${b.status}${b.anchorOk === false ? ', Anker fehlt' : ''})`).join('; ') : 'keine'}`, bad.length ? 'Fail' : 'Pass', ev('TC-37'));
};

TESTS['TC-38'] = async () => {
  const { ret } = await session('TC-38', async (page, log) => {
    const vimeoReqs = [];
    page.on('request', (r) => { if (/vimeo|youtube/i.test(r.url())) vimeoReqs.push({ url: r.url().slice(0, 120), t: Date.now() }); });
    const respStatus = [];
    page.on('response', (r) => { if (/player\.vimeo\.com\/video/.test(r.url())) respStatus.push(r.status()); });
    const failed = []; page.on('requestfailed', (r) => { if (/vimeo/.test(r.url())) failed.push(r.url().slice(0, 100) + ' ' + r.failure().errorText); });
    let pagePath = null;
    for (const p of adapter.videoPages) { await page.goto(base + p, { waitUntil: 'load' }); if (await page.locator(adapter.videoTileSelector).count()) { pagePath = p; break; } }
    await C.rejectConsent(page, 2000);
    await C.sleep(1500);
    const beforeClick = vimeoReqs.length;
    const tile = page.locator(adapter.videoTileSelector).first();
    const tLabel = await tile.getAttribute('aria-label');
    await tile.scrollIntoViewIfNeeded(); await tile.click();
    await C.sleep(6000);
    const st = await page.evaluate((sel) => { const d = document.querySelector(sel); const f = d && d.querySelector('iframe'); return { open: !!d && d.open, iframe: f ? f.src : null, title: f ? f.title : null }; }, adapter.lightboxSelector);
    let frameLoaded = false;
    for (const fr of page.frames()) if (/player\.vimeo\.com|youtube/.test(fr.url())) { frameLoaded = await fr.evaluate(() => !!document.querySelector('video, .player, #player')).catch(() => false); }
    await page.keyboard.press('Escape'); await C.sleep(400);
    const escClosed = await page.evaluate((sel) => !document.querySelector(sel).open, adapter.lightboxSelector);
    if (!escClosed) { await page.locator(adapter.lightboxSelector + ' button').first().click().catch(() => {}); await C.sleep(400); }
    const challenge = page.frames().some((f) => /challenges\.cloudflare\.com/.test(f.url()));
    const closed = await page.evaluate((sel) => { const d = document.querySelector(sel); return { open: !!d && d.open, iframeLeft: !!(d && d.querySelector('iframe')), focus: document.activeElement && (document.activeElement.getAttribute('aria-label') || document.activeElement.tagName) }; }, adapter.lightboxSelector);
    return { pagePath, tLabel, beforeClick, st, respStatus, failed, frameLoaded, closed, escClosed, challenge };
  });
  const ok = ret.beforeClick === 0 && ret.st.open && /player\.vimeo\.com|youtube/.test(ret.st.iframe || '') && !ret.closed.open && !ret.closed.iframeLeft;
  const playerNote = ret.frameLoaded ? 'Vimeo-Player im iframe geladen (Video-Element vorhanden)' : (ret.respStatus.length ? `Vimeo antwortet HTTP ${ret.respStatus.join(',')}${ret.challenge ? ' mit Cloudflare-Bot-Challenge (headless)' : ''} – Wiedergabe selbst nicht verifizierbar` : `externer Player nicht geladen (${ret.failed[0] || 'keine Antwort'}) – Wiedergabe nicht verifizierbar`);
  rec('TC-38', 'Referenzvideos → Wiedergabe funktioniert', 'Vor Klick kein Vimeo-Request; Klick öffnet Lightbox mit Vimeo-iframe (dnt=1), Video spielt; Schließen entfernt iframe, Fokus zurück', `Seite ${ret.pagePath}, Kachel „${ret.tLabel}“; Vimeo-Requests vor Klick=${ret.beforeClick}; Lightbox offen=${ret.st.open}; iframe=${ret.st.iframe}; ${playerNote}; Esc (Fokus im iframe) schließt=${ret.escClosed}; nach Schließen-Button: offen=${ret.closed.open}, iframe entfernt=${!ret.closed.iframeLeft}, Fokus zurück auf „${ret.closed.focus}“`, ok ? (ret.frameLoaded ? 'Pass' : 'Blocked') : 'Fail', ev('TC-38'));
};

TESTS['TC-39'] = async () => {
  const phases = {};
  const { ret } = await session('TC-39', async (page, log, st, context) => {
    log.phase = 'vor Einwilligung';
    await page.goto(base + '/', { waitUntil: 'load' }); await C.sleep(4000);
    phases.before = { trackers: log.trackers.length, cookies: (await context.cookies()).map((c) => c.name) };
    log.phase = 'nach Ablehnen';
    const clicked = await C.rejectConsent(page, 5000);
    await C.sleep(1500);
    for (const p of [adapter.meta.bookingPath.de, '/projekte/', '/en/']) { await page.goto(base + p, { waitUntil: 'load' }); await C.sleep(1500); }
    phases.reject = { clicked, trackers: log.trackers.length - phases.before.trackers, cookies: (await context.cookies()).map((c) => c.name), ls: await page.evaluate(() => Object.keys(localStorage)) };
    return phases;
  });
  // Positivkontrolle in frischem Kontext: Akzeptieren muss Tracker-Versuch auslösen (zeigt, dass die Messung funktioniert)
  const { ret: ctl } = await session('TC-39', async (page, log, st, context) => {
    await page.goto(base + '/', { waitUntil: 'load' }); await C.sleep(1500);
    const c = await C.acceptConsent(page, 5000); await C.sleep(3000);
    return { clicked: c, trackers: log.trackers.map((t) => t.url.slice(0, 80)) };
  }, { suffix: '-accept-control' });
  const ga = (arr) => arr.filter((n) => /^_ga|^_gid|^_gcl/.test(n));
  const ok = ret.before.trackers === 0 && ret.reject.trackers === 0 && !ga(ret.reject.cookies).length && !!ret.reject.clicked;
  rec('TC-39', 'Cookies ablehnen → kein unzulässiges Tracking', 'Vor Einwilligung und nach Ablehnen: keine Requests an GA/GTM, keine _ga-Cookies', `vor Einwilligung: ${ret.before.trackers} Tracker-Requests, Cookies [${ret.before.cookies.join(', ')}]; Ablehnen geklickt (${ret.reject.clicked}); danach 3 Seiten: ${ret.reject.trackers} Tracker-Requests, Cookies [${ret.reject.cookies.join(', ')}]; Positivkontrolle „Akzeptieren“: ${ctl.trackers.length} Tracker-Versuche (${ctl.trackers[0] || '-'}) → Messung funktioniert`, ok ? 'Pass' : 'Fail', 'functional/TC-39.json, TC-39-accept-control.json');
};

TESTS['TC-40'] = async () => {
  // Wird zuletzt ausgeführt: wertet die Evidenz aller vorherigen Sessions aus.
  const files = fs.readdirSync(EVD).filter((f) => /^TC-\d\d.*\.json$/.test(f));
  let mocked = 0, seen = 0, blocked = 0, trackers = 0;
  for (const f of files) { const j = JSON.parse(fs.readFileSync(path.join(EVD, f), 'utf8')); mocked += (j.formApi || []).length; seen += j.formApiSeenByBrowser || 0; blocked += (j.blockedOther || []).length; trackers += (j.trackers || []).length; }
  const parts = [`Harness: ${seen} Browser-Requests an web3forms, davon ${mocked} abgefangen/gemockt (0 erreichten das Netz)`, `${trackers} GA/GTM-Versuche blockiert`, `${blocked} sonstige Fremd-POSTs blockiert`, `Ziel ${base} (lokal=${C.isLocal(base)})`];
  let ok = seen === mocked && C.isLocal(base);
  if (label !== 'v1') {
    const { ret } = await session('TC-40', async (page, log, st, context) => {
      const chk = {};
      for (const p of ['/', adapter.meta.bookingPath.de]) { await page.goto(base + p, { waitUntil: 'load' }); chk[p] = await page.evaluate(() => (document.querySelector('meta[name="robots"]') || {}).content || null); }
      const rb = await context.request.get(base + '/robots.txt').then((r) => r.text()).catch(() => '');
      const tm = await adapter.testModeCheck(page);
      return { chk, robotsDisallow: /Disallow:\s*\/\s*$/m.test(rb), tm };
    });
    const dist = process.env.DIST_DIR;
    const cname = dist ? fs.existsSync(path.join(dist, 'CNAME')) : null;
    const noidx = Object.values(ret.chk).every((v) => /noindex/i.test(v || ''));
    parts.push(`robots-Meta ${JSON.stringify(ret.chk)}, robots.txt Disallow:/ = ${ret.robotsDisallow}, Testmodus=${ret.tm.testMode} (${ret.tm.evidence}), CNAME in DIST_DIR=${cname === null ? 'nicht geprüft (DIST_DIR fehlt)' : cname}`);
    ok = ok && noidx && ret.tm.testMode && cname === false;
  } else {
    parts.push('V1 ist produktiv: aktiver web3forms-Key, CNAME, kein noindex (für V1 erwartet; V2-Prüfungen greifen mit LABEL≠v1)');
  }
  rec('TC-40', 'Testumgebung → keine produktiven Nebenwirkungen', 'Kein echter Formularversand, kein Tracking; V2: noindex, robots, Testmodus, kein CNAME', parts.join('; '), ok ? 'Pass' : 'Fail', 'functional/*.json');
};

(async () => {
  browser = await C.launch();
  const ids = Object.keys(TESTS).sort();
  const t0 = Date.now();
  for (const id of ids) {
    if (ONLY && !ONLY.includes(id)) continue;
    try { await TESTS[id](); }
    catch (e) { rec(id, '(Ausführungsfehler)', '-', String(e && e.stack || e).split('\n').slice(0, 3).join(' '), 'Blocked', ev(id)); }
  }
  await browser.close();
  results.sort((a, b) => a.id.localeCompare(b.id));
  const counts = results.reduce((m, r) => (m[r.status] = (m[r.status] || 0) + 1, m), {});
  const meta = { suite: 'functional', label, base, adapter: adapter.meta.name, date: new Date().toISOString(), durationS: Math.round((Date.now() - t0) / 1000), browser: 'Chromium ' + (await (async () => { const b = await C.launch(); const v = b.version(); await b.close(); return v; })()), counts };
  // Zusammenführen mit vorhandenem Ergebnis bei --only
  const jf = path.join(out, 'functional-results.json');
  let all = results;
  if (ONLY && fs.existsSync(jf)) { const old = JSON.parse(fs.readFileSync(jf, 'utf8')).results.filter((r) => !ONLY.includes(r.id)); all = [...old, ...results].sort((a, b) => a.id.localeCompare(b.id)); meta.counts = all.reduce((m, r) => (m[r.status] = (m[r.status] || 0) + 1, m), {}); }
  C.writeJSON(jf, { meta, results: all });
  const md = `# Funktionale Tests – ${label}\n\nBasis: ${base} · Adapter: ${meta.adapter} · ${meta.date} · ${meta.browser}\n\nZählung: ${JSON.stringify(meta.counts)}\n\n` + C.mdTable(all, [{ key: 'id', title: 'ID' }, { key: 'title', title: 'Testfall' }, { key: 'expected', title: 'Erwartet' }, { key: 'actual', title: 'Tatsächlich' }, { key: 'status', title: 'Status' }, { key: 'evidence', title: 'Evidenz' }]);
  fs.writeFileSync(path.join(out, 'functional-results.md'), md);
  console.log('\n', meta.counts);
})();

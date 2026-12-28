// Adapter für die V2-Anfragestrecke (/buchen/): Wizard form.rq mit 6 Bildschirmen + Absenden.
// Schnittstelle wie adapters/v1.js (siehe Kommentar dort). Navigation zwischen Schritten über #schritt-N
// (popstate → show(n), ohne Validierung) – so lassen sich Felder späterer Schritte gezielt setzen.
// Absenden validiert immer ALLE Schritte und springt zum ersten fehlerhaften.
'use strict';
const { parseEuro } = require('../lib/common');

const F = 'form.rq';
const SVC = { video: 'eventfilm', photo: 'fotografie', photovideo: 'fotovideo', conference: 'konferenz', custom: 'individuell', image: 'imagefilm', unsure: 'unsicher', multiday: 'eventfilm' };

async function step(page) { return page.evaluate((F) => { const s = [...document.querySelectorAll(F + ' .rq-step')].findIndex((x) => !x.hidden); return s + 1; }, F); }
async function goto(page, n) {
  if ((await step(page)) === n) return;
  await page.evaluate((n) => { location.hash = '#schritt-' + n; }, n);
  await page.waitForFunction(([F, n]) => { const s = document.querySelectorAll(F + ' .rq-step')[n - 1]; return s && !s.hidden; }, [F, n], { timeout: 3000 });
}
async function clickLabelOf(page, sel) {
  const inp = page.locator(`${F} ${sel}`);
  if (!(await inp.count())) return false;
  const id = await inp.first().getAttribute('id');
  const lab = id ? page.locator(`${F} label[for="${id}"]`) : page.locator(`${F} label`, { has: page.locator(sel) });
  if (await lab.count()) await lab.first().click(); else await inp.first().click();
  return true;
}
async function setCheck(page, sel, on) {
  const cb = page.locator(`${F} ${sel}`).first();
  if (!(await cb.count())) return false;
  if ((await cb.isChecked()) !== on) await clickLabelOf(page, sel);
  return true;
}
async function service(page) { return page.evaluate((F) => { const x = document.querySelector(F + ' input[name="service"]:checked'); return x ? x.value : null; }, F); }

module.exports = {
  meta: {
    name: 'v2',
    bookingPath: { de: '/buchen/', en: '/en/booking/', es: '/es/reservar/' },
    minSubmitDelayMs: 4300,
    capabilities: { services: true, endTime: true, multiDay: true, grossShown: true, unknownLocation: true },
  },

  async open(page, base, { lang = 'de', query = '' } = {}) {
    await page.goto(base + this.meta.bookingPath[lang] + query, { waitUntil: 'load' });
    await page.waitForSelector(F);
    page._mmLoadedAt = Date.now();
  },

  async chooseService(page, svc) {
    const key = SVC[svc] || svc;
    await goto(page, 1);
    const ok = await clickLabelOf(page, `input[name="service"][value="${key}"]`);
    if (svc === 'multiday' && ok) { await goto(page, 4); await setCheck(page, 'input[name="ev_multi"]', true); }
    return { supported: ok, note: `V2: Leistung „${key}“ gewählt` };
  },

  async choosePackage(page, key) {
    const s = await service(page);
    if (s !== 'eventfilm' && s !== 'fotovideo') { await goto(page, 1); await clickLabelOf(page, 'input[name="service"][value="eventfilm"]'); }
    await goto(page, 2);
    return clickLabelOf(page, `input[name="package"][value="${key}"]`);
  },

  async togglePhotos(page, on) {
    const s = await service(page);
    if (s === 'fotovideo') return on; // Fotos sind im Kombipaket enthalten
    if (s !== 'eventfilm') { await goto(page, 1); await clickLabelOf(page, 'input[name="service"][value="eventfilm"]'); }
    await goto(page, 3);
    return setCheck(page, 'input[name="extras"][value="photos"]', on);
  },

  async fillEvent(page, d = {}) {
    const applied = [], unsupported = [];
    // Wie ein echter Nutzer: ohne gewählte Leistung zuerst Eventfilm + Halbtag (V1 hatte 4h vorausgewählt)
    if (!(await service(page))) { await this.choosePackage(page, '4h'); applied.push('default:eventfilm+4h'); }
    else if (['eventfilm', 'fotovideo'].includes(await service(page)) && !(await page.locator(`${F} input[name="package"]:checked`).count())) { await this.choosePackage(page, '4h'); applied.push('default:4h'); }
    await goto(page, 4);
    const fill = async (name, v) => { await page.fill(`${F} [name="${name}"]`, v); };
    if (d.type !== undefined) {
      const opts = await page.$$eval(`${F} select[name="ev_type"] option`, (os) => os.map((o) => [o.value, o.textContent]));
      const re = d.type instanceof RegExp ? d.type : new RegExp(d.type, 'i');
      const hit = opts.find((o) => re.test(o[1]));
      if (hit) { await page.selectOption(`${F} select[name="ev_type"]`, hit[0]); applied.push('type'); } else unsupported.push('type');
    }
    if (d.date !== undefined) { await fill('ev_date', d.date); applied.push('date'); }
    if (d.endDate !== undefined || d.days !== undefined) {
      await setCheck(page, 'input[name="ev_multi"]', true);
      if (d.endDate !== undefined) { await fill('ev_end_date', d.endDate); applied.push('endDate'); }
      if (d.days !== undefined) applied.push('days');
    }
    if (d.start !== undefined) { await fill('ev_start', d.start); applied.push('start'); }
    if (d.end !== undefined) { await fill('ev_end', d.end); applied.push('end'); }
    // Einsatzgebiet wählt der Nutzer selbst; der Test leitet es aus der PLZ ab (60xxx–65xxx = Rhein-Main, sonst Deutschland)
    const plz = /\b(\d{5})\b/.exec(d.location || '');
    const areaKey = plz && !/^6[0-5]/.test(plz[1]) ? 'de' : 'rm';
    if (!(await page.locator(`${F} input[name="ev_area"]:checked`).count()) || plz) await clickLabelOf(page, `input[name="ev_area"][value="${areaKey}"]`);
    if (d.unknownLocation) { await setCheck(page, 'input[name="ev_loc_unknown"]', true); applied.push('unknownLocation'); }
    else if (d.location !== undefined) {
      await setCheck(page, 'input[name="ev_loc_unknown"]', false);
      const m = /^(.*?),\s*(.*?)(?:,\s*(\d{5}\s.*))?$/.exec(d.location);
      if (d.location && m && m[3]) { await fill('ev_venue', m[1]); await fill('ev_address', m[2]); await fill('ev_city', m[3]); }
      else await fill('ev_city', d.location);
      applied.push('location');
    }
    if (d.guests !== undefined) { await fill('ev_people', String(d.guests)); applied.push('guests'); }
    return { applied, unsupported };
  },

  async fillContact(page, d = {}) {
    await goto(page, 5);
    if (d.name !== undefined) {
      const parts = String(d.name).trim().split(/\s+/);
      const last = parts.length > 1 ? parts.pop() : '';
      await page.fill(`${F} [name="first"]`, parts.join(' '));
      await page.fill(`${F} [name="last"]`, last);
    }
    const map = { company: 'company', email: 'email', phone: 'phone', message: 'message' };
    for (const [k, n] of Object.entries(map)) if (d[k] !== undefined) await page.fill(`${F} [name="${n}"]`, d[k]);
    if (d.consent !== undefined) await this.setConsent(page, d.consent);
  },

  async setConsent(page, on) {
    await goto(page, 6);
    await setCheck(page, 'input[name="consent"]', on);
  },

  async goToSummary(page) { await goto(page, 6); },

  async getSelection(page) {
    return page.evaluate((F) => {
      const f = document.querySelector(F);
      const v = (n) => { const x = f.querySelector(`input[name="${n}"]:checked`); return x ? x.value : null; };
      const svc = v('service');
      const pk = v('package');
      return {
        package: ['2h', '4h', '8h'].includes(pk) ? pk : null,
        photos: svc === 'fotovideo' || !!f.querySelector('input[name="extras"][value="photos"]:checked'),
        service: svc,
        eventType: f.querySelector('select[name="ev_type"]').value,
      };
    }, F);
  },

  async getSummary(page) {
    const s = await page.evaluate(() => {
      const a = document.querySelector('[data-out="aside"]');
      const q = (k) => (a.querySelector(`[data-sum="${k}"]`) || {}).textContent || '';
      const dd = [...a.querySelectorAll('dt')].map((dt) => [dt.textContent, (dt.nextElementSibling || {}).textContent || '']);
      const find = (re) => (dd.find((x) => re.test(x[0])) || [])[1] || '';
      const total = a.querySelector('.total');
      return { text: a.innerText, pkgText: find(/Paket|Package|Paquete/i), photosText: find(/Zusatz|Extras|Adicional/i), totalText: q('net') || (total ? total.innerText : ''), grossText: q('gross'), hiddenTotal: null };
    });
    s.net = s.totalText && /\d/.test(s.totalText) ? parseEuro(s.totalText) : null;
    s.gross = s.grossText ? parseEuro(s.grossText) : null;
    return s;
  },

  async getFormValues(page) {
    return page.evaluate((F) => {
      const f = document.querySelector(F), o = {};
      f.querySelectorAll('input,select,textarea').forEach((e) => {
        if (!e.name || e.type === 'hidden' || e.tabIndex === -1 || e.name === 'website' || e.name === 'botcheck') return;
        if (e.type === 'radio') { if (e.checked) o[e.name] = e.value; else if (!(e.name in o)) o[e.name] = null; }
        else if (e.type === 'checkbox') { if (e.name === 'extras' || e.name === 'conf_scope') o[e.name + ':' + e.value] = e.checked; else o[e.name] = e.checked; }
        else o[e.name] = e.value;
      });
      return o;
    }, F);
  },

  async getValidation(page) {
    return page.evaluate((F) => {
      const f = document.querySelector(F);
      return [...f.querySelectorAll('input,select,textarea')].filter((e) => e.name && e.type !== 'hidden' && e.tabIndex !== -1 && e.name !== 'website' && e.name !== 'botcheck').map((e) => {
        const box = e.closest('.fld, .grp');
        const err = box && box.querySelector('.ferr');
        const shown = !!err && !err.hidden && !!err.textContent.trim();
        return { name: e.name, valid: e.getAttribute('aria-invalid') !== 'true' && (!box || !box.classList.contains('bad')), message: shown ? err.textContent : e.validationMessage, ariaInvalid: e.getAttribute('aria-invalid'), visiblyMarked: shown && !!box.offsetParent };
      });
    }, F);
  },

  async submit(page) {
    const wait = this.meta.minSubmitDelayMs - (Date.now() - (page._mmLoadedAt || 0));
    if (wait > 0) await page.waitForTimeout(wait);
    await goto(page, 6);
    await page.click(`${F} button[data-act="send"]`);
  },

  async getConfirmation(page) {
    return page.evaluate(() => { const ok = document.querySelector('.rq-ok'); return { visible: !!ok && !ok.hidden && ok.offsetParent !== null, text: ok ? ok.innerText : '' }; });
  },

  async getFormMessage(page) {
    return page.evaluate((F) => {
      const m = document.querySelector(F + ' .form-msg'), e = document.querySelector(F + ' .rq-err');
      const mv = !!m && !m.hidden && !!m.textContent.trim(), ev = !!e && !e.hidden;
      return { visible: mv || ev, text: [mv ? m.textContent : '', ev ? e.innerText : ''].filter(Boolean).join(' | ') };
    }, F);
  },

  async tamperPrice(page) {
    return page.evaluate(() => {
      const cfg = document.getElementById('mm-rq');
      const j = JSON.parse(cfg.textContent); j.offer.packages.forEach((p) => { p.net = 1; }); j.offer.photos = 0;
      cfg.textContent = JSON.stringify(j);
      document.querySelectorAll('[data-sum]').forEach((d) => { d.textContent = '1 €'; });
      const pk = document.querySelector('input[name="package"]:checked'); if (pk) pk.value = '1';
      return 'Preis-JSON (#mm-rq) auf 1 € je Paket/0 € Fotos gesetzt, angezeigte Summen auf „1 €“, value des gewählten Pakets auf „1“';
    });
  },

  async switchLanguage(page, lang) {
    await Promise.all([page.waitForNavigation({ waitUntil: 'load' }), page.click(`.langs a[hreflang="${lang}"]`)]);
    page._mmLoadedAt = Date.now();
  },

  // Nutzlast-/Feldnamen für TC-11 (V2: deutsche Mailfelder, Ort steht im zusammengesetzten Feld „Einsatzort“)
  payloadKeys: { Name: 'Name', Firma: 'Firma', Ort: 'Einsatzort', Nachricht: 'Nachricht' },
  inputKeys: { Name: 'first', Firma: 'company', Ort: 'ev_city', Nachricht: 'message' },
  payloadEmbedded: ['Ort'],

  serviceEntryPoints: [
    { from: '/', linkMatch: /buchen\/\?leistung=eventfilm&paket=2h/, expect: { package: '2h' }, note: 'Paketkarte Kompakt auf Startseite' },
    { from: '/', linkMatch: /buchen\/\?leistung=eventfilm&paket=8h/, expect: { package: '8h' }, note: 'Paketkarte Ganztag auf Startseite' },
    { from: '/eventfilm-frankfurt/', linkMatch: /buchen\/\?leistung=eventfilm/, expect: { service: 'eventfilm' }, note: 'Leistungsseite Eventfilm' },
    { from: '/eventfotograf-frankfurt/', linkMatch: /buchen\/\?leistung=fotografie/, expect: { service: 'fotografie' }, note: 'Leistungsseite Eventfotograf → Fotografie vorgewählt' },
    { from: '/konferenz-video-frankfurt/', linkMatch: /buchen\/\?leistung=konferenz/, expect: { service: 'konferenz', eventType: /konferenz/ }, note: 'Leistungsseite Konferenz → Konferenz vorgewählt' },
    { from: '/en/event-photographer-frankfurt/', linkMatch: /booking\/\?leistung=fotografie/, expect: { service: 'fotografie' }, note: 'EN Leistungsseite Fotograf' },
    { from: '/preise/', linkMatch: /buchen\/\?leistung=eventfilm&paket=4h/, expect: { package: '4h' }, note: 'Preisseite Halbtag' },
  ],
  videoPages: ['/', '/projekte/'],
  videoTileSelector: '[data-vimeo], [data-yt]',
  lightboxSelector: 'dialog.lightbox',
  async testModeCheck(page) {
    return page.evaluate(() => {
      const bar = document.querySelector('.v2-test');
      const robots = (document.querySelector('meta[name="robots"]') || {}).content || '';
      return { testMode: !!bar && /noindex/.test(robots), evidence: `Testleiste: ${bar ? bar.textContent.trim() : 'fehlt'}; robots: ${robots}` };
    });
  },
};

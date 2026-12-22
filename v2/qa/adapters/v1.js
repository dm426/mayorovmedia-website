// Adapter für die V1-Buchungsstrecke (docs/ = Live-Site): ein einseitiges Formular form.book.
// ---------------------------------------------------------------------------------------------
// ADAPTER-INTERFACE (für adapters/v2.js nachbauen; alle Funktionen async, erster Parameter = Playwright page):
//   meta:            { name, bookingPath:{de,en,es}, minSubmitDelayMs, capabilities:{services,endTime,multiDay,grossShown,unknownLocation} }
//   open(page, base, {lang, query})          Buchungsseite öffnen, bis Formular bereit
//   choosePackage(page, key)                  key ∈ '2h'|'4h'|'8h' → true/false (unterstützt?)
//   togglePhotos(page, on)                    Foto-Zusatz an/aus
//   chooseService(page, svc)                  svc ∈ 'video'|'photo'|'conference'|'custom'|'multiday' → {supported, note}
//   fillEvent(page, data)                     {date,start,end,endDate,days,location,type,guests} → {applied:[], unsupported:[]}
//   fillContact(page, data)                   {name,company,email,phone,message,consent}
//   setConsent(page, on)                      Datenschutz-Einwilligung
//   goToSummary(page)                         (Wizard) bis zur Zusammenfassung navigieren; V1: no-op
//   getSelection(page)                        {package, photos, service, eventType}
//   getSummary(page)                          {text, pkgText, photosText, totalText, net, gross, hiddenTotal}
//   getFormValues(page)                       {feldname: wert} (für Datenerhalt-Tests)
//   getValidation(page)                       [{name, valid, message, ariaInvalid, visiblyMarked}]
//   submit(page)                              Absenden auslösen
//   getConfirmation(page)                     {visible, text}
//   getFormMessage(page)                      {visible, text}  (Fehler-/Info-Meldung)
//   tamperPrice(page)                         Preis im DOM manipulieren → Beschreibung
//   switchLanguage(page, lang)                Sprachumschalter klicken
//   serviceEntryPoints                        [{from, linkMatch, expect:{package?, photos?, service?, eventType?}}]
//   videoPages, videoTileSelector, lightboxSelector
//   testModeCheck(page)                       (V2) {testMode:boolean, evidence}
// ---------------------------------------------------------------------------------------------
'use strict';
const { parseEuro } = require('../lib/common');

const F = 'form.book';

module.exports = {
  meta: {
    name: 'v1',
    bookingPath: { de: '/buchen/', en: '/en/booking/', es: '/es/reservar/' },
    minSubmitDelayMs: 4300,
    capabilities: { services: false, endTime: false, multiDay: false, grossShown: false, unknownLocation: false },
  },

  async open(page, base, { lang = 'de', query = '' } = {}) {
    await page.goto(base + this.meta.bookingPath[lang] + query, { waitUntil: 'load' });
    await page.waitForSelector(F);
    page._mmLoadedAt = Date.now();
  },

  async choosePackage(page, key) {
    const sel = `input[name="Paket"][data-key="${key}"]`;
    if (!(await page.locator(`${F} ${sel}`).count())) return false;
    await page.locator(`${F} label.opt`, { has: page.locator(sel) }).click();
    return true;
  },

  async togglePhotos(page, on) {
    const cb = page.locator(`${F} input[name="Fotos"]`);
    if ((await cb.isChecked()) !== on) await page.locator(`${F} label.opt`, { has: page.locator('input[name="Fotos"]') }).click();
    return true;
  },

  async chooseService(page, svc) {
    if (svc === 'video') return { supported: true, note: 'V1: Videopakete sind die einzige Hauptleistung' };
    const notes = {
      photo: 'V1: Fotos nur als Zusatz (+400 €) zu einem Videopaket; ein Paket ist Pflicht (Radio, vorausgewählt 4h)',
      conference: 'V1: keine Leistungsauswahl; nur „Art des Events: Konferenz / Kongress“ im Select',
      custom: 'V1: keine Option „individuelles Projekt“ in der Buchungsstrecke; Paketpreis immer gesetzt',
      multiday: 'V1: nur ein Datumsfeld',
    };
    return { supported: false, note: notes[svc] || 'V1: nicht unterstützt' };
  },

  async fillEvent(page, d = {}) {
    const applied = [], unsupported = [];
    if (d.date !== undefined) { await page.fill(`${F} input[name="Datum"]`, d.date); applied.push('date'); }
    if (d.start !== undefined) { await page.fill(`${F} input[name="Beginn"]`, d.start); applied.push('start'); }
    if (d.location !== undefined) { await page.fill(`${F} input[name="Ort"]`, d.location); applied.push('location'); }
    if (d.type !== undefined) {
      const opts = await page.$$eval(`${F} select[name="Art des Events"] option`, (os) => os.map((o) => o.textContent));
      const re = d.type instanceof RegExp ? d.type : new RegExp(d.type, 'i');
      const hit = opts.find((o) => re.test(o));
      if (hit) { await page.selectOption(`${F} select[name="Art des Events"]`, { label: hit }); applied.push('type'); } else unsupported.push('type');
    }
    for (const k of ['end', 'endDate', 'days', 'guests', 'unknownLocation']) if (d[k] !== undefined) unsupported.push(k);
    return { applied, unsupported };
  },

  async fillContact(page, d = {}) {
    const map = { name: 'Name', company: 'Firma', email: 'email', phone: 'Telefon', message: 'Nachricht' };
    for (const [k, n] of Object.entries(map)) if (d[k] !== undefined) await page.fill(`${F} [name="${n}"]`, d[k]);
    if (d.consent !== undefined) await this.setConsent(page, d.consent);
  },

  async setConsent(page, on) {
    const cb = page.locator(`${F} input[name="Einwilligung"]`);
    if ((await cb.isChecked()) !== on) await cb.click();
  },

  async goToSummary() {},

  async getSelection(page) {
    return page.evaluate((F) => {
      const f = document.querySelector(F);
      const p = f.querySelector('input[name="Paket"]:checked');
      return {
        package: p ? p.dataset.key : null,
        photos: f.querySelector('input[name="Fotos"]').checked,
        service: 'video',
        eventType: f.querySelector('select[name="Art des Events"]').value,
      };
    }, F);
  },

  async getSummary(page) {
    const s = await page.evaluate((F) => {
      const f = document.querySelector(F);
      const q = (k) => (f.querySelector(`[data-sum="${k}"]`) || {}).textContent || '';
      return { text: f.querySelector('.book-sum').innerText, pkgText: q('pkg'), photosText: q('photos'), totalText: q('total'), hiddenTotal: f.querySelector('input[name="Summe netto"]').value };
    }, F);
    s.net = parseEuro(s.totalText);
    s.gross = null; // V1 zeigt keinen Bruttobetrag („zzgl. MwSt.“)
    return s;
  },

  async getFormValues(page) {
    return page.evaluate((F) => {
      const f = document.querySelector(F), o = {};
      f.querySelectorAll('input,select,textarea').forEach((e) => {
        if (!e.name || e.type === 'hidden' || e.tabIndex === -1) return;
        if (e.type === 'radio') { if (e.checked) o[e.name] = e.dataset.key || e.value; else if (!(e.name in o)) o[e.name] = null; }
        else if (e.type === 'checkbox') o[e.name] = e.checked;
        else o[e.name] = e.value;
      });
      return o;
    }, F);
  },

  async getValidation(page) {
    return page.evaluate((F) => {
      const f = document.querySelector(F);
      return [...f.querySelectorAll('input,select,textarea')].filter((e) => e.name && e.type !== 'hidden' && e.tabIndex !== -1).map((e) => {
        const cs = getComputedStyle(e);
        return { name: e.name, valid: e.checkValidity(), message: e.validationMessage, ariaInvalid: e.getAttribute('aria-invalid'), visiblyMarked: e.matches(':user-invalid') && (cs.borderColor.includes('255, 0') || cs.outlineStyle !== 'none') || !!e.closest('label')?.querySelector('.err, .error, [role=alert]:not([hidden])') };
      });
    }, F);
  },

  async submit(page) {
    const wait = this.meta.minSubmitDelayMs - (Date.now() - (page._mmLoadedAt || 0));
    if (wait > 0) await page.waitForTimeout(wait);
    await page.click(`${F} button[type="submit"]`);
  },

  async getConfirmation(page) {
    return page.evaluate(() => { const ok = document.querySelector('.form-ok'); return { visible: !!ok && !ok.hidden && ok.offsetParent !== null, text: ok ? ok.innerText : '' }; });
  },

  async getFormMessage(page) {
    return page.evaluate((F) => { const m = document.querySelector(F + ' .form-msg'); return { visible: !!m && !m.hidden, text: m ? m.textContent : '' }; }, F);
  },

  async tamperPrice(page) {
    return page.evaluate((F) => {
      const f = document.querySelector(F);
      const p = f.querySelector('input[name="Paket"]:checked');
      const before = { dataPrice: p.dataset.price, value: p.value };
      p.dataset.price = '1';
      f.querySelector('input[name="Fotos"]').dataset.price = '0';
      f.dispatchEvent(new Event('change', { bubbles: true }));
      f.querySelector('input[name="Summe netto"]').value = '1 EUR';
      return 'data-price des gewählten Pakets 1 → ' + JSON.stringify(before) + ', Foto data-price → 0, hidden „Summe netto“ → „1 EUR“';
    }, F);
  },

  async switchLanguage(page, lang) {
    await Promise.all([page.waitForNavigation({ waitUntil: 'load' }), page.click(`.langs a[hreflang="${lang}"]`)]);
    page._mmLoadedAt = Date.now();
  },

  serviceEntryPoints: [
    { from: '/', linkMatch: /buchen\/\?paket=2h/, expect: { package: '2h' }, note: 'Preis-Karte Kompakt auf Startseite' },
    { from: '/', linkMatch: /buchen\/\?paket=8h/, expect: { package: '8h' }, note: 'Preis-Karte Ganztag auf Startseite' },
    { from: '/eventfilm-frankfurt/', linkMatch: /buchen\//, expect: { service: 'video' }, note: 'Leistungsseite Eventfilm' },
    { from: '/eventfotograf-frankfurt/', linkMatch: /buchen\//, expect: { photos: true }, note: 'Leistungsseite Eventfotograf → Foto vorgewählt erwartet' },
    { from: '/konferenz-video-frankfurt/', linkMatch: /buchen\//, expect: { eventType: /Konferenz/ }, note: 'Leistungsseite Konferenz → Konferenz vorgewählt erwartet' },
    { from: '/en/event-photographer-frankfurt/', linkMatch: /booking\//, expect: { photos: true }, note: 'EN Leistungsseite Fotograf' },
  ],
  videoPages: ['/', '/projekte/'],
  videoTileSelector: '[data-vimeo], [data-yt]',
  lightboxSelector: 'dialog.lightbox',
  async testModeCheck() { return { testMode: false, evidence: 'V1 ist die produktive Site (web3forms-Key aktiv, keine Testmodus-Kennung)' }; },
};

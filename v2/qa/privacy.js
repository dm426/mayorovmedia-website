#!/usr/bin/env node
// Datenschutz-Beobachtung (nur lesend): Netzwerk-Requests, Cookies, Storage je Szenario.
// Aufruf: node privacy.js <BASE_URL> <LABEL> [EVIDENCE_DIR] [--adapter=adapters/v1.js]
// Sicherheit: Formular-API wird abgebrochen (kein Absenden), GA-Messhits (collect) werden abgebrochen und nur protokolliert,
// damit die Messung der Live-Statistik nicht verfälscht. gtag.js selbst darf nach „Akzeptieren“ laden (zeigt Consent-Wirkung).
'use strict';
const path = require('path');
const fs = require('fs');
const C = require('./lib/common');

const { base, label, out, flags } = C.parseArgs({ base: 'https://mayorovmedia.com' });
const adapter = require(path.resolve(__dirname, flags.adapter || `adapters/${label}.js`));
const origin = new URL(base).host;
const SUFFIX = C.isLocal(base) ? '-local' : '';

async function scenarioContext(browser) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, locale: 'de-DE' });
  const rec = { requests: [], aborted: [] };
  ctx.on('request', (r) => rec.requests.push({ t: Date.now(), phase: rec.phase, method: r.method(), url: r.url(), host: new URL(r.url()).host, type: r.resourceType() }));
  await ctx.route('**/*', (route) => {
    const u = route.request().url();
    if (C.FORM_API_RE.test(u)) { rec.aborted.push({ phase: rec.phase, url: u }); return route.abort(); }
    // Alles an Google-/DoubleClick-Messendpunkte abbrechen; nur das Skript gtag.js (GET www.googletagmanager.com/gtag/js) darf laden
    if (/(google-analytics\.com|analytics\.google\.com|doubleclick\.net|www\.google\.[a-z.]+\/(ccm|g|pagead|ads|measurement)|googleadservices\.com)/.test(u) || (/googletagmanager\.com/.test(u) && !/\/gtag\/js/.test(u))) { rec.aborted.push({ phase: rec.phase, url: u.slice(0, 160) }); return route.abort(); }
    return route.continue();
  });
  return { ctx, rec };
}
async function snapshot(ctx, page) {
  const cookies = (await ctx.cookies()).map((c) => ({ name: c.name, domain: c.domain, expires: c.expires > 0 ? new Date(c.expires * 1000).toISOString().slice(0, 10) : 'Session', secure: c.secure, sameSite: c.sameSite, httpOnly: c.httpOnly }));
  const storage = await page.evaluate(() => ({ local: Object.keys(localStorage), session: Object.keys(sessionStorage) })).catch(() => ({}));
  return { cookies, storage };
}
const thirdParty = (reqs) => [...new Set(reqs.filter((r) => r.host !== origin && !/^data:|^blob:/.test(r.url)).map((r) => r.host))];

(async () => {
  const browser = await C.launch();
  const S = {};

  // A) Erstbesuch ohne Interaktion
  { const { ctx, rec } = await scenarioContext(browser); const page = await ctx.newPage(); rec.phase = 'erstbesuch';
    await page.goto(base + '/', { waitUntil: 'load' }); await C.sleep(5000);
    await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 100)); } });
    await C.sleep(1500);
    const bannerVisible = await page.locator('#freeprivacypolicy-com---nb, .cc-nb-reject').first().isVisible().catch(() => false);
    S.firstVisit = { thirdPartyHosts: thirdParty(rec.requests), requests: rec.requests.length, bannerVisible, ...(await snapshot(ctx, page)), thirdPartyRequests: rec.requests.filter((r) => r.host !== origin).map((r) => `${r.method} ${r.url.slice(0, 140)}`) };
    // B) Ablehnen → Folgeseiten, Sprachwechsel, Video-Klick, Buchungsformular ausfüllen (ohne Absenden)
    rec.phase = 'ablehnen'; const n0 = rec.requests.length;
    const clicked = await C.rejectConsent(page, 5000); await C.sleep(1500);
    await page.goto(base + '/projekte/', { waitUntil: 'load' }); await C.sleep(2000);
    S.afterReject = { clicked, newThirdParty: thirdParty(rec.requests.slice(n0)), ...(await snapshot(ctx, page)) };
    rec.phase = 'sprachwechsel'; const n1 = rec.requests.length;
    await page.goto(base + '/', { waitUntil: 'load' });
    await Promise.all([page.waitForNavigation({ waitUntil: 'load' }), page.click('.langs a[hreflang="en"]')]); await C.sleep(2000);
    S.languageSwitch = { url: page.url(), newThirdParty: thirdParty(rec.requests.slice(n1)), ...(await snapshot(ctx, page)) };
    rec.phase = 'video'; await page.goto(base + '/', { waitUntil: 'load' }); await C.sleep(1500); const n2 = rec.requests.length;
    const tile = page.locator(adapter.videoTileSelector).first(); await tile.scrollIntoViewIfNeeded(); await C.sleep(800);
    const beforeClickHosts = thirdParty(rec.requests.slice(n2));
    await tile.click(); await C.sleep(5000);
    S.videoClick = { beforeClickThirdParty: beforeClickHosts, afterClickThirdParty: thirdParty(rec.requests.slice(n2)), ...(await snapshot(ctx, page)) };
    rec.phase = 'buchung-ausfuellen'; await page.goto(base + adapter.meta.bookingPath.de, { waitUntil: 'load' }); await C.sleep(1500); const n3 = rec.requests.length;
    await adapter.choosePackage(page, '8h'); await adapter.togglePhotos(page, true);
    await adapter.fillEvent(page, { date: '2027-03-15', location: 'QA Test Location' });
    await adapter.fillContact(page, { name: 'QA Privacy Test', company: 'QA', email: 'qa@example.com', phone: '+49 69 000000', message: 'nur Beobachtung, kein Absenden' });
    await C.sleep(3000);
    S.bookingFill = { requestsWhileTyping: rec.requests.slice(n3).map((r) => `${r.method} ${r.url.slice(0, 120)}`), formApiAttempts: rec.aborted.filter((a) => C.FORM_API_RE.test(a.url)).length, ...(await snapshot(ctx, page)) };
    await ctx.close(); }

  // C) Alle akzeptieren (Wegwerf-Kontext). GA-Messhits werden abgebrochen.
  { const { ctx, rec } = await scenarioContext(browser); const page = await ctx.newPage(); rec.phase = 'akzeptieren';
    await page.goto(base + '/', { waitUntil: 'load' }); await C.sleep(2500); const n0 = rec.requests.length;
    const clicked = await C.acceptConsent(page, 5000); await C.sleep(4000);
    await page.goto(base + '/projekte/', { waitUntil: 'load' }); await C.sleep(3000);
    const abortedSet = new Set(rec.aborted.map((a) => a.url));
    S.afterAccept = { clicked, newThirdParty: thirdParty(rec.requests.slice(n0)), gaCollectAttemptsAborted: rec.aborted.filter((a) => !C.FORM_API_RE.test(a.url)).length, thirdPartyRequests: rec.requests.slice(n0).filter((r) => r.host !== origin).map((r) => `${abortedSet.has(r.url.slice(0, 160)) ? '[ABGEBROCHEN] ' : ''}${r.method} ${r.url.slice(0, 140)}`), ...(await snapshot(ctx, page)) };
    await ctx.close(); }

  await browser.close();
  const findings = [];
  if (S.firstVisit.thirdPartyHosts.length) findings.push(`Vor jeder Einwilligung kontaktierte Drittanbieter: ${S.firstVisit.thirdPartyHosts.join(', ')}`);
  if (S.firstVisit.thirdPartyHosts.some((h) => /google|doubleclick/.test(h))) findings.push('Google-Requests vor Einwilligung!');
  if (S.afterReject.newThirdParty.some((h) => /google/.test(h))) findings.push('Google-Requests nach Ablehnen!');
  if (S.videoClick.beforeClickThirdParty.some((h) => /vimeo|youtube/.test(h))) findings.push('Vimeo/YouTube vor Klick geladen!');
  const tracking = (arr) => arr.filter((c) => /^_ga|^_gid|^_gcl|^_fbp/.test(c.name)).map((c) => c.name);
  const meta = { suite: 'privacy', base, label, date: new Date().toISOString(), note: 'Nur lesend. Kein Formularversand. GA-collect-Hits nach „Akzeptieren“ abgebrochen (nicht an Google gesendet).' };
  C.writeJSON(path.join(out, `privacy${SUFFIX}.json`), { meta, scenarios: S, findings });
  const cookieStr = (s) => s.cookies.map((c) => `${c.name} (${c.domain}, ${c.expires}, Secure=${c.secure}, SameSite=${c.sameSite})`).join('; ') || '–';
  const md = `# Datenschutz-Beobachtung – ${label}\n\n${base} · ${meta.date} · ${meta.note}\n\n` + C.mdTable([
    { s: 'Erstbesuch (keine Interaktion, 5 s + Scroll)', hosts: S.firstVisit.thirdPartyHosts.join(', '), cookies: cookieStr(S.firstVisit), storage: JSON.stringify(S.firstVisit.storage) },
    { s: `„Ablehnen“ (${S.afterReject.clicked}) + /projekte/`, hosts: S.afterReject.newThirdParty.join(', '), cookies: cookieStr(S.afterReject), storage: JSON.stringify(S.afterReject.storage) },
    { s: 'Sprachwechsel DE→EN', hosts: S.languageSwitch.newThirdParty.join(', '), cookies: cookieStr(S.languageSwitch), storage: JSON.stringify(S.languageSwitch.storage) },
    { s: 'Video-Kachel: vor Klick / nach Klick', hosts: `vor: ${S.videoClick.beforeClickThirdParty.join(', ') || '–'} · nach: ${S.videoClick.afterClickThirdParty.join(', ')}`, cookies: cookieStr(S.videoClick), storage: JSON.stringify(S.videoClick.storage) },
    { s: 'Buchungsformular ausfüllen (ohne Absenden)', hosts: `${S.bookingFill.requestsWhileTyping.length} Requests beim Tippen; Formular-API-Versuche: ${S.bookingFill.formApiAttempts}`, cookies: cookieStr(S.bookingFill), storage: JSON.stringify(S.bookingFill.storage) },
    { s: `„Alle akzeptieren“ (${S.afterAccept.clicked}) + /projekte/`, hosts: S.afterAccept.newThirdParty.join(', ') + ` (Google-Messhits abgebrochen: ${S.afterAccept.gaCollectAttemptsAborted})`, cookies: cookieStr(S.afterAccept) + ` · Tracking-Cookies: ${tracking(S.afterAccept.cookies).join(', ') || '–'}`, storage: JSON.stringify(S.afterAccept.storage) },
  ], [{ key: 's', title: 'Szenario' }, { key: 'hosts', title: 'Drittanbieter-Hosts' }, { key: 'cookies', title: 'Cookies' }, { key: 'storage', title: 'Storage-Keys' }]) + '\n## Befunde\n\n' + (findings.map((f) => '- ' + f).join('\n') || '- keine') + '\n\n## Requests an Dritte beim Erstbesuch\n\n' + S.firstVisit.thirdPartyRequests.map((r) => '- ' + r).join('\n') + '\n\n## Requests an Dritte nach „Alle akzeptieren“\n\n' + S.afterAccept.thirdPartyRequests.map((r) => '- ' + r).join('\n') + '\n';
  fs.writeFileSync(path.join(out, `privacy${SUFFIX}.md`), md);
  console.log(md);
})();

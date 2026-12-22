// Gemeinsame Hilfsfunktionen für alle QA-Skripte (V1-Baseline / V2).
// Aufruf-Konvention aller Skripte:
//   node <script>.js [BASE_URL] [LABEL] [EVIDENCE_DIR]   oder per ENV BASE_URL / LABEL / EVIDENCE_DIR
//   Zusätzlich: --pages=config/pages.json (Liste von Pfaden) wo sinnvoll.
'use strict';
const fs = require('fs');
const path = require('path');

let playwright;
try { playwright = require('playwright'); } catch (e) {
  playwright = require('/opt/node-tools/node_modules/playwright');
}

function parseArgs(defaults = {}) {
  const pos = [], flags = {};
  for (const a of process.argv.slice(2)) {
    const m = /^--([^=]+)(?:=(.*))?$/.exec(a);
    if (m) flags[m[1]] = m[2] === undefined ? true : m[2]; else pos.push(a);
  }
  const base = (pos[0] || process.env.BASE_URL || defaults.base || 'http://127.0.0.1:8101').replace(/\/+$/, '');
  const label = pos[1] || process.env.LABEL || defaults.label || 'v1';
  const out = path.resolve(pos[2] || process.env.EVIDENCE_DIR || path.join(__dirname, '..', '..', 'TEST_EVIDENCE', label));
  fs.mkdirSync(out, { recursive: true });
  return { base, label, out, flags, pos };
}

function isLocal(url) {
  try { const h = new URL(url).hostname; return h === 'localhost' || h === '127.0.0.1' || h === '::1'; } catch (e) { return false; }
}

function proxyOpt() {
  const p = process.env.HTTPS_PROXY || process.env.https_proxy;
  return p ? { server: p, bypass: 'localhost,127.0.0.1,::1' } : undefined;
}

async function launch(opts = {}) {
  return playwright.chromium.launch({ headless: true, proxy: proxyOpt(), ...opts });
}

function chromePath() {
  try { return playwright.chromium.executablePath(); } catch (e) { return null; }
}

const TRACKER_RE = /(google-analytics\.com|googletagmanager\.com|doubleclick\.net|analytics\.google\.com)/i;
// V1: web3forms; V2-Testmodus: statische Testdatei, Daten im Parameter d (kein Versand)
const FORM_API_RE = /web3forms\.com|\/assets\/mock\/submit-ok\.json/i;

// Parst einen multipart/form-data-Body (FormData) in ein Objekt.
function parseMultipart(body, contentType) {
  const out = {};
  if (!body) return out;
  const m = /boundary=([^;]+)/i.exec(contentType || '');
  if (!m) {
    try { return Object.fromEntries(new URLSearchParams(body)); } catch (e) { return { _raw: body }; }
  }
  const parts = body.split('--' + m[1]);
  for (const part of parts) {
    const nm = /name="([^"]+)"/.exec(part);
    if (!nm) continue;
    const idx = part.indexOf('\r\n\r\n');
    let val = idx >= 0 ? part.slice(idx + 4) : '';
    val = val.replace(/\r\n$/, '');
    if (out[nm[1]] !== undefined) out[nm[1]] = [].concat(out[nm[1]], val); else out[nm[1]] = val;
  }
  return out;
}

// Schutzschicht für jeden Browser-Kontext:
//  - Formular-API (web3forms) wird NIE erreicht: gemockt (success) oder abgebrochen (Netzwerkfehler).
//  - Tracker (GA/GTM) werden abgebrochen, Versuche werden protokolliert.
//  - Jeder nicht-GET-Request an fremde Hosts wird abgebrochen (Sicherheitsnetz).
async function guardContext(context, log, opts = {}) {
  log.formApi = log.formApi || [];
  log.trackers = log.trackers || [];
  log.blockedOther = log.blockedOther || [];
  log.formApiSeenByBrowser = log.formApiSeenByBrowser || 0;
  context.on('request', (r) => { if (FORM_API_RE.test(r.url())) log.formApiSeenByBrowser++; });
  const state = { mode: opts.formMode || 'success', delayMs: opts.delayMs || 0 };
  await context.route('**/*', async (route) => {
    const req = route.request();
    const url = req.url();
    if (FORM_API_RE.test(url)) {
      let fields = {};
      try {
        if (/\/assets\/mock\//.test(url)) fields = JSON.parse(new URL(url).searchParams.get('d') || '{}');
        else fields = parseMultipart(req.postData() || '', req.headers()['content-type']);
      } catch (e) { fields = { _err: String(e) }; }
      if (fields.access_key) fields.access_key = '[REDACTED in evidence]';
      log.formApi.push({ t: new Date().toISOString(), method: req.method(), url, mode: state.mode, fields });
      if (state.delayMs) await new Promise((r) => setTimeout(r, state.delayMs));
      if (state.mode === 'abort') return route.abort('internetdisconnected');
      if (state.mode === 'error500') return route.fulfill({ status: 500, contentType: 'application/json', body: '{"success":false}' });
      return route.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ success: true, message: 'MOCK – not sent' }) });
    }
    if (TRACKER_RE.test(url)) {
      log.trackers.push({ t: new Date().toISOString(), url, phase: log.phase || '' });
      return route.abort('blockedbyclient');
    }
    const u = new URL(url);
    if (req.method() !== 'GET' && req.method() !== 'HEAD' && !isLocal(url) && !(opts.allowPostHosts || []).includes(u.hostname)) {
      log.blockedOther.push({ method: req.method(), url });
      return route.abort('blockedbyclient');
    }
    return route.continue();
  });
  return state;
}

// Cookie-Banner wegklicken (ablehnen). Generisch für V1 (freeprivacypolicy) und typische V2-Banner.
async function rejectConsent(page, timeout = 4000) {
  const sels = ['.cc-nb-reject', '[data-consent="reject"]', '[data-cc="reject"]', 'button#cookie-reject', 'button:has-text("Ablehnen")', 'button:has-text("Ich lehne ab")', 'button:has-text("Reject")', 'button:has-text("Rechazar")'];
  const t0 = Date.now();
  while (Date.now() - t0 < timeout) {
    for (const s of sels) {
      const l = page.locator(s).first();
      if (await l.isVisible().catch(() => false)) { await l.click().catch(() => {}); return s; }
    }
    await page.waitForTimeout(250);
  }
  return null;
}
async function acceptConsent(page, timeout = 4000) {
  const sels = ['.cc-nb-okagree', '[data-consent="accept"]', '[data-cc="accept"]', 'button#cookie-accept', 'button:has-text("Alle akzeptieren")', 'button:has-text("Accept all")', 'button:has-text("Aceptar")'];
  const t0 = Date.now();
  while (Date.now() - t0 < timeout) {
    for (const s of sels) {
      const l = page.locator(s).first();
      if (await l.isVisible().catch(() => false)) { await l.click().catch(() => {}); return s; }
    }
    await page.waitForTimeout(250);
  }
  return null;
}

function writeJSON(file, data) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify(data, null, 2));
}

function mdEscape(s) { return String(s === undefined || s === null ? '' : s).replace(/\|/g, '\\|').replace(/\n+/g, ' '); }
function mdTable(rows, cols) {
  const head = '| ' + cols.map((c) => c.title || c.key).join(' | ') + ' |\n|' + cols.map(() => '---').join('|') + '|\n';
  return head + rows.map((r) => '| ' + cols.map((c) => mdEscape(typeof c.fmt === 'function' ? c.fmt(r) : r[c.key])).join(' | ') + ' |').join('\n') + '\n';
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// Euro-Text -> Zahl ("1.490 €", "€1,490", "1.059,10 €", "2.368,10")
function parseEuro(text) {
  if (text === null || text === undefined) return null;
  const s = String(text).replace(/[^\d.,]/g, '');
  if (!s) return null;
  const m = /[.,](\d{2})$/.exec(s);
  if (m && !/[.,]\d{3}$/.test(s)) {
    const intPart = s.slice(0, -3).replace(/[.,]/g, '');
    return Number(intPart + '.' + m[1]);
  }
  return Number(s.replace(/[.,]/g, ''));
}

function loadPages(flags, fallback) {
  if (flags.pages) {
    const p = path.resolve(flags.pages);
    return JSON.parse(fs.readFileSync(p, 'utf8'));
  }
  if (process.env.PAGES) return process.env.PAGES.split(',').map((s) => s.trim()).filter(Boolean);
  return fallback;
}

function envInfo() {
  return { node: process.version, platform: process.platform + ' ' + require('os').release(), playwright: (() => { try { return require(require.resolve('playwright/package.json', { paths: ['/opt/node-tools/node_modules'] })).version; } catch (e) { return 'unknown'; } })() };
}

module.exports = { playwright, parseArgs, isLocal, proxyOpt, launch, chromePath, guardContext, rejectConsent, acceptConsent, writeJSON, mdTable, mdEscape, sleep, parseEuro, loadPages, envInfo, TRACKER_RE, FORM_API_RE, parseMultipart };

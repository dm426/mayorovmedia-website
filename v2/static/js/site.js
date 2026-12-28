// Mayorov Media – Videos, Formulare, Buchung. Keine externen Bibliotheken.
(function () {
  'use strict';
  var cfg = {};
  try { cfg = JSON.parse(document.getElementById('mm-cfg').textContent); } catch (e) {}
  var msg = cfg.msg || {};
  var loadedAt = Date.now();

  // ---- Hintergrundvideo: erst nach dem Seitenaufbau laden; am Handy die kleine Fassung, im Datensparmodus gar nicht
  var bg = document.querySelector('.hero-bg');
  if (bg && bg.dataset.src && 'IntersectionObserver' in window) {
    var c = navigator.connection || {};
    var still = c.saveData || /(^|-)2g$/.test(c.effectiveType || '') || (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    if (!still) {
      // erst laden, wenn das Sucherfenster in Sicht kommt; außerhalb pausieren
      new IntersectionObserver(function (es) {
        es.forEach(function (en) {
          if (en.isIntersecting) {
            if (!bg.src) bg.src = (c.effectiveType === '3g') ? bg.dataset.srcS : bg.dataset.src;
            var p = bg.play(); if (p && p.catch) p.catch(function () {});
          } else if (bg.src) { bg.pause(); }
        });
      }, { rootMargin: '200px 0px' }).observe(bg);
    }
  }

  // ---- Vorschau-Clips auf Filmkacheln: stumm, lokal, erst bei Bedarf laden.
  // Rechner: beim Überfahren. Handy: die Kachel in der Bildmitte. Nicht im Datensparmodus / bei reduzierter Bewegung.
  (function () {
    var tiles = document.querySelectorAll('.vid[data-clip]');
    if (!tiles.length) return;
    var cn = navigator.connection || {};
    var mm = window.matchMedia || function () { return { matches: false }; };
    if (cn.saveData || /(^|-)[23]g$/.test(cn.effectiveType || '') || mm('(prefers-reduced-motion: reduce)').matches) return;
    var start = function (b) {
      var v = b.querySelector('video.clip');
      if (!v) {
        v = document.createElement('video');
        v.className = 'clip'; v.muted = true; v.loop = true; v.playsInline = true;
        v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('aria-hidden', 'true');
        v.preload = 'auto'; v.src = b.dataset.clip;
        v.addEventListener('playing', function () { if (b._on) b.classList.add('live'); });
        b.insertBefore(v, b.querySelector('.play'));
      }
      var im = b.querySelector('img');
      if (im && im.offsetHeight) { v.style.height = im.offsetHeight + 'px'; v.style.aspectRatio = 'auto'; }
      b._on = true;
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    };
    var stop = function (b) {
      b._on = false; b.classList.remove('live');
      var v = b.querySelector('video.clip'); if (v) v.pause();
    };
    if (mm('(hover: hover) and (pointer: fine)').matches) {
      tiles.forEach(function (b) {
        b.addEventListener('pointerenter', function () { start(b); });
        b.addEventListener('pointerleave', function () { stop(b); });
        b.addEventListener('focus', function () { start(b); });
        b.addEventListener('blur', function () { stop(b); });
      });
    } else if ('IntersectionObserver' in window) {
      var io2 = new IntersectionObserver(function (es) {
        es.forEach(function (en) { if (en.isIntersecting) start(en.target); else stop(en.target); });
      }, { rootMargin: '-42% 0px -42% 0px' });
      tiles.forEach(function (b) { io2.observe(b); });
    }
  })();

  // ---- Videos: erst beim Klick von Vimeo laden (Datenschutz + Ladezeit) – groß in einem Fenster über der Seite
  var lb = null, lbFrame, lbTitle, lbIn, lastTrigger;
  var openFilm = function (b) {
    if (!lb) {
      lb = document.createElement('dialog');
      lb.className = 'lightbox';
      lb.innerHTML = '<div class="lb-in"><div class="lb-frame"></div><div class="lb-bar"><span class="lb-title"></span><button class="lb-close" type="button"></button></div></div>';
      document.body.appendChild(lb);
      lbIn = lb.querySelector('.lb-in'); lbFrame = lb.querySelector('.lb-frame'); lbTitle = lb.querySelector('.lb-title');
      lb.querySelector('.lb-close').textContent = cfg.close || 'Close';
      lb.querySelector('.lb-close').addEventListener('click', function () { lb.close(); });
      lb.addEventListener('click', function (ev) { if (ev.target === lb) lb.close(); });
      lb.addEventListener('close', function () { lbFrame.innerHTML = ''; if (lastTrigger) lastTrigger.focus(); });
    }
    lastTrigger = b;
    var label = b.getAttribute('aria-label') || 'Video';
    var f = document.createElement('iframe');
    f.src = b.dataset.yt ? 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0'
      : 'https://player.vimeo.com/video/' + b.dataset.vimeo + '?dnt=1&autoplay=1' + (b.dataset.h ? '&h=' + b.dataset.h : '');
    f.allow = 'autoplay; fullscreen; picture-in-picture; encrypted-media';
    f.allowFullscreen = true;
    f.title = label;
    lbIn.classList.toggle('sq', b.classList.contains('sq'));
    lbTitle.textContent = label.replace(/^[^:]+:\s*/, '');
    lbFrame.innerHTML = ''; lbFrame.appendChild(f);
    if (lb.showModal) lb.showModal(); else lb.setAttribute('open', '');
    // Fokus auf „Schließen“ statt ins Video-iframe: so schließt Esc das Fenster (V1-019)
    lb.querySelector('.lb-close').focus();
  };
  document.querySelectorAll('[data-vimeo], [data-yt]').forEach(function (b) {
    b.addEventListener('click', function () { openFilm(b); });
  });

  // ---- Handy-Menü
  var top = document.querySelector('.top'), mb = document.querySelector('.menu-btn');
  if (top && mb) {
    var setMenu = function (on) { top.classList.toggle('open', on); mb.setAttribute('aria-expanded', on ? 'true' : 'false'); };
    mb.addEventListener('click', function () { setMenu(!top.classList.contains('open')); });
    top.querySelectorAll('nav a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') setMenu(false); });
  }

  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- Einblenden beim Scrollen: einmalig, nur was beim Laden noch nicht zu sehen ist
  if (!calm && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('.band-head, .vgrid > *, .pkg, .gal figure, .cards > .card, .proj-card, .post-card, .split > *, .revs, .cta-box').forEach(function (el) {
      if (el.getBoundingClientRect().top < window.innerHeight) return;
      var i = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.style.setProperty('--i', Math.min(i, 5));
      el.classList.add('rv');
      io.observe(el);
    });
  }

  // ---- Kennzahlen zählen einmal hoch
  if (!calm) {
    document.querySelectorAll('.stats strong').forEach(function (el) {
      var m = /^(\d+)(\D.*)?$/.exec(el.textContent.trim());
      if (!m || +m[1] < 10) return;
      var end = +m[1], rest = m[2] || '', t0 = null;
      var step = function (t) {
        if (!t0) t0 = t;
        var p = Math.min((t - t0) / 1300, 1);
        el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + rest;
        if (p < 1) requestAnimationFrame(step);
      };
      el.textContent = '0' + rest;
      setTimeout(function () { requestAnimationFrame(step); }, 600);
    });
  }

  // ---- Buchen-Balken am Handy: nach dem Kopfbereich zeigen, bei Formular und Fußzeile ausblenden
  var bar = document.querySelector('.bookbar');
  if (bar && !document.querySelector('form.book, form.rq')) {
    bar.hidden = false;
    var hideNear = [document.querySelector('#kontakt'), document.querySelector('.foot')].filter(Boolean);
    var upd = function () {
      var heroEl = document.querySelector('.hero');
      var on = heroEl ? heroEl.getBoundingClientRect().bottom < 60 : window.scrollY > 700;
      hideNear.forEach(function (el) { var r = el.getBoundingClientRect(); if (r.top < window.innerHeight && r.bottom > 0) on = false; });
      bar.classList.toggle('on', on);
    };
    window.addEventListener('scroll', upd, { passive: true });
    upd();
  }

  // ---- FAQ: Frage aus der Adresse (#frage-...) aufklappen
  if (location.hash.indexOf('#frage-') === 0) {
    var d = document.getElementById(location.hash.slice(1));
    if (d && d.tagName === 'DETAILS') d.open = true;
  }

  // =====================================================================
  // V2: Einwilligung, Messung, Formular-Versand, Anfrageprozess
  // =====================================================================
  var TEST = !!cfg.test;
  var store = {
    get: function (k, s) { try { return JSON.parse((s || localStorage).getItem(k)); } catch (e) { return null; } },
    set: function (k, v, s) { try { (s || localStorage).setItem(k, JSON.stringify(v)); } catch (e) {} },
    del: function (k, s) { try { (s || localStorage).removeItem(k); } catch (e) {} }
  };

  // ---- Einwilligung (eigener Hinweis, keine Fremdskripte vor der Entscheidung)
  var ct = cfg.consent || {};
  var consent = store.get('mm_consent');
  var gaLoaded = false;
  var loadAnalytics = function () {
    if (gaLoaded || !(consent && consent.stats)) return;
    gaLoaded = true;
    if (TEST || !cfg.ga) { window.mmAnalyticsWouldLoad = true; return; }   // Testumgebung: nie echtes Analytics
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', cfg.ga, { anonymize_ip: true });
    var sc = document.createElement('script'); sc.async = true; sc.src = 'https://www.googletagmanager.com/gtag/js?id=' + cfg.ga;
    document.head.appendChild(sc);
  };
  // Messung ohne personenbezogene Daten; nur mit Einwilligung (im Testmodus nur lokal protokolliert)
  window.mmEvents = window.mmEvents || [];
  var track = function (name, props) {
    var ok = !!(consent && consent.stats);
    if (TEST) window.mmEvents.push({ event: name, props: props || {}, consent: ok });
    if (ok && window.gtag && !TEST) window.gtag('event', name, props || {});
  };
  window.mmTrack = track;
  var banner = null;
  var showBanner = function (withPrefs) {
    if (banner) { banner.hidden = false; banner.querySelector('button').focus(); return; }
    banner = document.createElement('div');
    banner.className = 'cc'; banner.setAttribute('role', 'dialog'); banner.setAttribute('aria-modal', 'false');
    banner.setAttribute('aria-labelledby', 'cc-h');
    banner.innerHTML = '<div class="cc-in"><p class="cc-h" id="cc-h"></p><p class="cc-p"></p>' +
      '<div class="cc-prefs" hidden><label class="chk"><input type="checkbox" checked disabled> <span class="cc-nec"></span></label>' +
      '<label class="chk"><input type="checkbox" class="cc-stats"> <span class="cc-st"></span></label></div>' +
      '<div class="cc-btns"><button type="button" class="btn small ghost cc-rej" data-consent="reject"></button><button type="button" class="btn small ghost cc-set"></button><button type="button" class="btn small ghost cc-acc" data-consent="accept"></button></div></div>';
    document.body.appendChild(banner);
    var q = function (s) { return banner.querySelector(s); };
    q('.cc-h').textContent = ct.h || 'Cookies'; q('.cc-p').innerHTML = ct.p || '';
    q('.cc-nec').textContent = ct.nec || ''; q('.cc-st').textContent = ct.stats || '';
    q('.cc-rej').textContent = ct.reject || 'Reject'; q('.cc-acc').textContent = ct.accept || 'Accept';
    q('.cc-set').textContent = ct.settings || 'Settings';
    q('.cc-stats').checked = !!(consent && consent.stats);
    var decide = function (stats) {
      var had = consent && consent.stats;
      consent = { v: 1, stats: !!stats, ts: Date.now() };
      store.set('mm_consent', consent);
      banner.hidden = true;
      track('consent', { stats: !!stats });
      if (stats) loadAnalytics();
      else if (had) {                         // Widerruf: Analytics-Cookies löschen, Seite neu laden
        document.cookie.split(';').forEach(function (c) {
          var n = c.split('=')[0].trim();
          if (/^_ga/.test(n)) { document.cookie = n + '=; Max-Age=0; path=/'; document.cookie = n + '=; Max-Age=0; path=/; domain=.' + location.hostname.replace(/^www\./, ''); }
        });
        if (gaLoaded && !TEST) location.reload();
      }
    };
    q('.cc-rej').addEventListener('click', function () { decide(false); });
    q('.cc-acc').addEventListener('click', function () { decide(true); });
    q('.cc-set').addEventListener('click', function () {
      var pr = q('.cc-prefs');
      if (pr.hidden) { pr.hidden = false; q('.cc-set').textContent = ct.save || 'Save'; q('.cc-stats').focus(); }
      else decide(q('.cc-stats').checked);
    });
    if (withPrefs) q('.cc-set').click();
  };
  if (!consent) setTimeout(function () { showBanner(false); }, 0); else loadAnalytics();
  document.querySelectorAll('[data-consent-open], #open_preferences_center').forEach(function (a) {
    a.addEventListener('click', function (ev) { ev.preventDefault(); showBanner(true); });
  });
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a.btn, button.btn');
    if (a && !a.closest('form') && !a.closest('.cc')) track('cta_click', { cta: (a.getAttribute('data-cta') || a.textContent || '').trim().slice(0, 40), page: location.pathname });
  });

  // ---- Versand: produktiv Web3Forms, in der Testumgebung nichts (nur eine lokale Testdatei wird abgerufen)
  var sendPayload = function (data) {
    if (TEST) {
      window.__mmLastSubmission = data;
      var log = store.get('mm_test_submissions') || []; log.push({ at: new Date().toISOString(), data: data }); store.set('mm_test_submissions', log.slice(-20));
      // Testmodus: Anfrage geht nur an eine statische Testdatei; die Daten stehen zur Prüfung in der Adresse (kein Versand)
      return fetch(cfg.mock + '?t=' + Date.now() + '&d=' + encodeURIComponent(JSON.stringify(data)), { cache: 'no-store' }).then(function (r) {
        if (!r.ok) throw new Error('http'); return r.json();
      }).then(function (j) { if (!j.success) throw new Error('fail'); return j; });
    }
    if (!cfg.key) return Promise.reject(new Error('nokey'));
    var fd = new FormData();
    Object.keys(data).forEach(function (k) { fd.append(k, data[k]); });
    fd.append('access_key', cfg.key);
    return fetch('https://api.web3forms.com/submit', { method: 'POST', body: fd, headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok || !j.success) throw new Error('fail'); return j; }); });
  };
  var recent = function () { return (store.get('mm_sent') || []).filter(function (x) { return Date.now() - x < 36e5; }); };
  var spamCheck = function (form, text, m) {
    var d = new FormData(form);
    if (d.get('website') || d.get('botcheck')) return 'bot';
    if (Date.now() - loadedAt < 4000) return m.e_fast || msg.err_fast;
    if ((text.match(/https?:\/\/|www\./gi) || []).length > 2 || /<a\s|\[url/i.test(text)) return m.e_links || msg.err_links;
    if (recent().length >= 4) return m.e_limit || msg.err_limit;
    return '';
  };
  var markSent = function () { var s = recent(); s.push(Date.now()); store.set('mm_sent', s); };

  // ---- Kontaktformular (Startseite / Kontaktseite)
  document.querySelectorAll('form.js-form').forEach(function (form) {
    var out = form.querySelector('.form-msg');
    var btn = form.querySelector('button[type="submit"]');
    var label = btn.textContent, busy = false;
    var fail = function (text) { out.textContent = text; out.hidden = false; btn.disabled = false; btn.removeAttribute('aria-busy'); btn.textContent = label; busy = false; };
    var started = false;
    form.addEventListener('input', function () { if (!started) { started = true; track('form_start', { form: 'contact' }); } });
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (busy) return;
      out.hidden = true;
      if (!form.checkValidity()) { form.reportValidity(); track('form_error', { form: 'contact' }); return; }
      var d = new FormData(form);
      var sp = spamCheck(form, (d.get('Nachricht') || '') + ' ' + (d.get('Name') || '') + ' ' + (d.get('Firma') || ''), {});
      if (sp === 'bot') { form.reset(); return; }
      if (sp) { fail(sp); return; }
      busy = true; btn.disabled = true; btn.setAttribute('aria-busy', 'true'); btn.textContent = msg.sending || '…';
      var data = {};
      d.forEach(function (v, k) { if (v && k !== 'Einwilligung' && k !== 'website' && k !== 'botcheck') data[k] = v; });
      data.subject = form.dataset.subject + (d.get('Thema') ? ' – ' + d.get('Thema') : '') + (TEST ? ' [TEST]' : '');
      data.from_name = 'Website mayorovmedia.com';
      data.Seite = location.pathname;
      sendPayload(data).then(function () {
        markSent(); track('form_success', { form: 'contact' });
        form.hidden = true;
        var ok = form.parentNode.querySelector('.form-ok');
        if (ok) { ok.hidden = false; if (TEST) { var tp = ok.querySelector('.test-ok'); if (tp) tp.hidden = false; } ok.focus(); ok.scrollIntoView({ block: 'center' }); }
      }).catch(function () { track('form_error', { form: 'contact', type: 'network' }); fail(msg.err); });
    });
  });

  // ---- Anfrageprozess
  var rq = document.querySelector('form.js-rq');
  var rqCfgEl = document.getElementById('mm-rq');
  if (rq && rqCfgEl) (function () {
    var C = JSON.parse(rqCfgEl.textContent), T = C.t, O = C.offer, L = cfg.lang;
    var PK = {}; O.packages.forEach(function (p) { PK[p.key] = p; });
    var SV = {}; O.services.forEach(function (s) { SV[s.key] = s; });
    var EX = {}; O.extras.forEach(function (x) { EX[x.key] = x; });
    var steps = [].slice.call(rq.querySelectorAll('.rq-step'));
    var N = steps.length, cur = 1, maxSeen = 1, busy = false;
    var KEY = 'mm_rq', SS = window.sessionStorage;
    var $ = function (s, r) { return (r || rq).querySelector(s); };
    var $$ = function (s, r) { return [].slice.call((r || rq).querySelectorAll(s)); };
    var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
    var fmt = function (n, cents) {
      var s = cents ? n.toFixed(2) : String(Math.round(n));
      var p = s.split('.'), int = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, L === 'en' ? ',' : '.');
      var out = int + (p[1] ? (L === 'en' ? '.' : ',') + p[1] : '');
      return L === 'en' ? '€' + out : out + ' €';
    };
    var val = function (n) { var el = rq.elements[n]; if (!el) return ''; if (el.length && !el.tagName) { for (var i = 0; i < el.length; i++) if (el[i].checked) return el[i].value; return ''; } if (el.type === 'checkbox') return el.checked ? el.value : ''; return (el.value || '').trim(); };
    var vals = function (n) { return $$('input[name="' + n + '"]:checked').map(function (x) { return x.value; }); };
    // sichtbar innerhalb seines Schritts (der Schritt selbst darf verborgen sein → Endprüfung aller Schritte beim Absenden)
    var active = function (el) { for (var x = el; x && x !== rq && !(x.classList && x.classList.contains('rq-step')); x = x.parentElement) if (x.hidden) return false; return true; };

    // Zustand aus allen Feldern (Werte sind sprachunabhängige Schlüssel → bleiben beim Sprachwechsel gültig)
    var state = function () {
      var s = {};
      $$('input, select, textarea').forEach(function (el) {
        if (!el.name || el.name === 'website' || el.name === 'botcheck') return;
        if (el.type === 'radio') { if (el.checked) s[el.name] = el.value; }
        else if (el.type === 'checkbox') { if (el.name === 'extras' || el.name === 'conf_scope') { s[el.name] = s[el.name] || []; if (el.checked) s[el.name].push(el.value); } else s[el.name] = el.checked; }
        else s[el.name] = el.value;
      });
      return s;
    };
    var apply = function (s) {
      Object.keys(s || {}).forEach(function (k) {
        var v = s[k];
        $$('[name="' + k + '"]').forEach(function (el) {
          if (el.type === 'radio') el.checked = el.value === v;
          else if (el.type === 'checkbox') el.checked = Array.isArray(v) ? v.indexOf(el.value) >= 0 : !!v;
          else if (typeof v === 'string') el.value = v;
        });
      });
    };
    var save = function () { store.set(KEY, { s: state(), step: cur, max: maxSeen }, SS); };

    // Berechnung ausschließlich aus offer.py-Daten + Schlüsseln (nie aus DOM-Preisen oder Formularwerten)
    var calc = function (s) {
      var sv = SV[s.service], pk = PK[s.package];
      var extras = (s.extras || []).filter(function (k) { return EX[k] && EX[k].for.indexOf(s.service) >= 0; });
      var r = { priced: false, net: null, vat: null, gross: null, open: [], extras: extras, photos: false, travel: s.ev_area && s.ev_area !== 'rm', multi: !!s.ev_multi };
      if (sv && sv.photos_included) r.photos = true;
      if (extras.indexOf('photos') >= 0) r.photos = true;
      extras.forEach(function (k) { if (!EX[k].net) r.open.push(k); });
      if (sv && sv.priced && pk && !r.multi) {
        r.priced = true;
        r.net = pk.net + (r.photos ? O.photos : 0);
        r.vat = Math.round(r.net * O.vat * 100) / 100;
        r.gross = Math.round((r.net + r.vat) * 100) / 100;
      }
      return r;
    };
    var duration = function (s) {
      if (!s.ev_start || !s.ev_end) return null;
      var a = s.ev_start.split(':'), b = s.ev_end.split(':');
      var m = (+b[0] * 60 + +b[1]) - (+a[0] * 60 + +a[1]);
      var over = m <= 0; if (over) m += 1440;
      return { h: Math.round(m / 6) / 10, over: over };
    };
    var today = function () { var d = new Date(); d.setHours(0, 0, 0, 0); return d; };
    var parseD = function (v) { var p = /^(\d{4})-(\d{2})-(\d{2})$/.exec(v || ''); return p ? new Date(+p[1], +p[2] - 1, +p[3]) : null; };
    var dateTxt = function (v) { var d = parseD(v); return d ? d.toLocaleDateString(L === 'en' ? 'en-GB' : (L === 'es' ? 'es-ES' : 'de-DE'), { day: 'numeric', month: 'long', year: 'numeric' }) : ''; };

    // Sichtbarkeit je Leistung
    var sync = function () {
      var s = state(), svc = s.service || '';
      $$('[data-for]').forEach(function (el) { el.hidden = !svc || el.getAttribute('data-for').split(' ').indexOf(svc) < 0; });
      // unpassende Extras abwählen (TC-30), Paket nur bei Paket-Leistungen
      $$('input[name="extras"]').forEach(function (x) { if (x.closest('[data-for]').hidden) x.checked = false; });
      if (!(SV[svc] && SV[svc].priced)) $$('input[name="package"]').forEach(function (x) { x.checked = false; });
      var anyEx = $$('.extras > label').some(function (l) { return !l.hidden; });
      $('[data-noextras]').hidden = anyEx;
      var multi = !!s.ev_multi; $$('[data-show="multi"]').forEach(function (x) { x.hidden = !multi; });
      $$('[data-show="away"]').forEach(function (x) { x.hidden = !(s.ev_area && s.ev_area !== 'rm'); });
      $$('[data-show="loc"]').forEach(function (x) { x.hidden = !!s.ev_loc_unknown; });
      // Datum ist bei Produktionen ohne festen Eventtermin optional
      var dateOpt = ['imagefilm', 'individuell', 'unsicher'].indexOf(svc) >= 0;
      var dIn = rq.elements.ev_date; dIn.required = !dateOpt;
      var dl = $('label[for="rq-ev_date"]'); if (dl) dl.innerHTML = esc(T.ev_date) + (dateOpt ? ' <span class="optl">(' + esc(T.opt) + ')</span>' : ' <abbr class="req" title="' + esc(T.req) + '">*</abbr>');
      // Hinweise Dauer / Mitternacht / kurzfristig
      var out = [], du = duration(s), pk = PK[s.package];
      if (du) { out.push(T.ev_duration.replace('{d}', String(du.h).replace('.', L === 'en' ? '.' : ','))); if (du.over) out.push(T.ev_midnight); if (pk && !multi && du.h > pk.hours) out.push(T.ev_longer.replace('{h}', pk.hours)); }
      var d = parseD(s.ev_date); if (d && d >= today() && (d - today()) / 864e5 <= 7) out.push(T.ev_short);
      $('[data-out="duration"]').textContent = out.join(' ');
      renderAside(s);
    };
    var extrasTxt = function (r, names) { return r.extras.map(function (k) { return names[k]; }).join(', '); };
    var lines = function (s, r) {
      var rows = [];
      rows.push([T.sum_service, s.service ? T.services[s.service][0] : '', 1]);
      if (SV[s.service] && SV[s.service].priced) {
        rows.push([T.sum_pkg, PK[s.package] ? C.names.packages[s.package] + ' · ' + T.pkg_shoot.replace('{h}', PK[s.package].hours) + (r.multi ? ' (' + T.ev_multi + ')' : '') : (s.package === 'custom' ? C.t.pkg_custom : T.sum_tbd), 2]);
      }
      var ex = r.extras.map(function (k) { return T.extras[k][0] + (EX[k].net ? ' (+ ' + fmt(EX[k].net) + ')' : ' (' + T.on_request + ')'); });
      if (SV[s.service] && SV[s.service].photos_included) ex.unshift(T.extras.photos[0] + ' (' + T.included + ')');
      rows.push([T.sum_extras, ex.join(', ') || T.sum_none, 3]);
      var dt = s.ev_date ? dateTxt(s.ev_date) + (s.ev_multi && s.ev_end_date ? ' – ' + dateTxt(s.ev_end_date) : '') : T.sum_tbd;
      var du = duration(s); if (s.ev_start) dt += ', ' + s.ev_start + (s.ev_end ? '–' + s.ev_end : '') + (du && du.over ? ' (+1)' : '');
      rows.push([T.sum_date, dt, 4]);
      var place = s.ev_loc_unknown ? T.ev_loc_unknown : [s.ev_venue, s.ev_city].filter(Boolean).join(', ');
      if (s.ev_area) place += (place ? ' · ' : '') + T.ev_areas[s.ev_area];
      rows.push([T.sum_place, place || T.sum_tbd, 4]);
      return rows;
    };
    var priceHtml = function (r) {
      if (!r.priced) return '<p class="total"><span>' + esc(T.sum_net) + '</span> <strong>' + esc(T.on_request) + '</strong></p><p class="note left">' + esc(T.sum_price_req) + '</p>';
      var h = '<dl class="money"><dt>' + esc(T.sum_net) + '</dt><dd data-sum="net">' + fmt(r.net) + '</dd><dt>' + esc(T.sum_vat) + '</dt><dd data-sum="vat">' + fmt(r.vat, true) + '</dd><dt class="g">' + esc(T.sum_gross) + '</dt><dd class="g" data-sum="gross">' + fmt(r.gross, true) + '</dd></dl>';
      if (r.open.length || r.travel) h += '<p class="note left">' + esc(T.sum_open) + ': ' + esc(r.open.map(function (k) { return T.extras[k][0]; }).concat(r.travel ? [T.sum_travel] : []).join(', ')) + '</p>';
      return h;
    };
    var renderAside = function (s) {
      var r = calc(s), box = document.querySelector('[data-out="aside"]');
      if (!s.service) { box.innerHTML = '<p class="muted">' + esc(T.aside_empty) + '</p>'; return; }
      box.innerHTML = '<dl>' + lines(s, r).map(function (x) { return '<dt>' + esc(x[0]) + '</dt><dd>' + esc(x[1]) + '</dd>'; }).join('') + '</dl>' + priceHtml(r);
    };
    var renderReview = function () {
      var s = state(), r = calc(s);
      var rows = lines(s, r);
      var contact = [[s.first, s.last].join(' ').trim(), s.company, s.email, s.phone].filter(Boolean).join(' · ');
      rows.push([T.sum_contact, contact, 5]);
      rows.push([T.sum_status, T.sum_status_v, 0]);
      var h = '<dl class="review">' + rows.map(function (x) {
        return '<dt>' + esc(x[0]) + '</dt><dd>' + esc(x[1]) + (x[2] ? ' <button type="button" class="linkbtn" data-goto="' + x[2] + '">' + esc(T.edit) + '<span class="sr"> ' + esc(x[0]) + '</span></button>' : '') + '</dd>';
      }).join('') + '</dl>' + priceHtml(r);
      $('[data-out="review"]').innerHTML = h;
      return h;
    };

    // Fehleranzeige
    var setErr = function (el, text) {
      var f = el.closest('.fld, .grp'); if (!f) return;
      var p = f.querySelector('.ferr');
      if (p) { p.textContent = text || ''; p.hidden = !text; }
      $$('input, select, textarea', f).forEach(function (i) { if (text) i.setAttribute('aria-invalid', 'true'); else i.removeAttribute('aria-invalid'); });
      f.classList.toggle('bad', !!text);
    };
    var labelOf = function (el) { var f = el.closest('.fld, .grp'); var l = f && f.querySelector('label, legend'); return l ? l.textContent.replace(/\s*[*(].*$/, '').trim() : el.name; };
    var validate = function (n) {
      var errs = [], sec = steps[n - 1], s = state();
      var add = function (el, t) { setErr(el, t); errs.push([el, t]); };
      $$('.fld, .grp', sec).forEach(function (f) { var p = f.querySelector('.ferr'); if (p) { p.hidden = true; } f.classList.remove('bad'); $$('[aria-invalid]', f).forEach(function (i) { i.removeAttribute('aria-invalid'); }); });
      $$('fieldset.grp[data-group]', sec).forEach(function (g) {
        if (!active(g)) return;
        var name = g.getAttribute('data-group');
        if (name === 'service' || name === 'package' || name === 'ev_area') { if (!val(name)) add(g.querySelector('input'), T.e_choose); }
        if (name === 'conf_scope' && !vals('conf_scope').length) add(g.querySelector('input'), T.e_choose);
      });
      $$('input, select, textarea', sec).forEach(function (el) {
        if (!active(el) || el.type === 'radio' || el.type === 'checkbox' || el.name === 'website') return;
        var v = (el.value || '').trim();
        if (el.required && !v) return add(el, T.e_required);
        if (!v) return;
        if (el.type === 'email' && !/^[^\s@<>()]+@[^\s@<>()]+\.[^\s@<>()]{2,}$/.test(v)) return add(el, T.e_email);
        if (el.type === 'tel' && !/^[+()\d][\d\s()+\-\/.]{4,}$/.test(v)) return add(el, T.e_phone);
        if (el.type === 'number' && (isNaN(+v) || +v < +(el.min || 0) || (el.max && +v > +el.max))) return add(el, T.e_required);
        if (el.type === 'date') {
          var d = parseD(v); if (!d) return add(el, T.e_required);
          if (d < today()) return add(el, T.e_past);
          if ((d - today()) / 864e5 > 3 * 366) return add(el, T.e_far);
          if (el.name === 'ev_end_date') { var d0 = parseD(s.ev_date); if (d0 && d <= d0) return add(el, T.e_enddate); }
        }
      });
      if (n === N && !rq.elements.consent.checked) add(rq.elements.consent, T.e_consent);
      var box = $('.rq-err');
      if (errs.length) {
        box.innerHTML = '<p>' + esc(T.e_summary) + '</p><ul>' + errs.map(function (x) { return '<li><a href="#' + (x[0].id || '') + '" data-focus="' + esc(x[0].name) + '">' + esc(labelOf(x[0])) + ': ' + esc(x[1]) + '</a></li>'; }).join('') + '</ul>';
        box.hidden = false; box.focus();
        track('form_error', { form: 'request', step: n, fields: errs.length });
      } else { box.hidden = true; box.innerHTML = ''; }
      return !errs.length;
    };
    $('.rq-err').addEventListener('click', function (ev) {
      var a = ev.target.closest('a[data-focus]'); if (!a) return;
      ev.preventDefault(); var el = rq.querySelector('[name="' + a.getAttribute('data-focus') + '"]'); if (el) { el.focus(); el.scrollIntoView({ block: 'center' }); }
    });

    var show = function (n, opts) {
      opts = opts || {};
      n = Math.max(1, Math.min(N, n));
      cur = n; maxSeen = Math.max(maxSeen, n);
      steps.forEach(function (sec, i) { sec.hidden = i + 1 !== n; });
      $$('.rq-prog li').forEach(function (li, i) {
        li.classList.toggle('on', i + 1 === n); li.classList.toggle('done', i + 1 < n);
        if (i + 1 === n) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
      });
      $('.rq-stepinfo').textContent = T.step_of.replace('{n}', n).replace('{t}', N) + ': ' + T.steps[n - 1];
      $('[data-act="back"]').hidden = n === 1;
      $('[data-act="next"]').hidden = n === N;
      $('[data-act="send"]').hidden = n !== N;
      $('[data-act="share"]').hidden = !(n === 2 || n === 3) || !(SV[val('service')] && SV[val('service')].priced);
      if (n === N) renderReview();
      if (!opts.noHistory) { try { history[opts.replace ? 'replaceState' : 'pushState']({ rq: n }, '', location.pathname + location.search + '#schritt-' + n); } catch (e) {} }
      if (!opts.noFocus) { var h = steps[n - 1].querySelector('h2'); if (h) { h.focus({ preventScroll: true }); rq.scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' }); } }
      save();
      track('form_step', { step: n, service: val('service') || null });
    };
    var firstInvalid = function (upto) { for (var i = 1; i < upto; i++) if (!validate(i)) return i; $('.rq-err').hidden = true; return 0; };
    rq.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-act], [data-goto]'); if (!b) return;
      if (b.hasAttribute('data-goto')) { show(+b.getAttribute('data-goto')); return; }
      var a = b.getAttribute('data-act');
      if (a === 'next') { if (validate(cur)) show(cur + 1); }
      else if (a === 'back') { $('.rq-err').hidden = true; show(cur - 1); }
      else if (a === 'share') {
        var s = state(), q = '?leistung=' + encodeURIComponent(s.service || '') + (s.package ? '&paket=' + s.package : '') + ((s.extras || []).indexOf('photos') >= 0 ? '&fotos=1' : '');
        var url = location.origin + location.pathname + q;
        var done = function () { var m = $('.form-msg'); m.textContent = T.share_done + ' ' + url; m.hidden = false; };
        if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, done); else done();
      }
    });
    window.addEventListener('popstate', function (ev) {
      var n = (ev.state && ev.state.rq) || +((/#schritt-(\d)/.exec(location.hash) || [])[1]) || 1;
      var okBox = document.querySelector('.rq-ok'); if (okBox && !okBox.hidden) return;
      show(n, { noHistory: true });
    });
    // Konferenz gewählt → Art des Events vorbelegen, wenn noch leer
    var presetType = function () { var t = rq.elements.ev_type; if (t && !t.value && val('service') === 'konferenz') t.value = 'konferenz'; };
    var started = false;
    rq.addEventListener('input', function () { if (!started) { started = true; track('form_start', { form: 'request' }); } sync(); save(); });
    rq.addEventListener('change', function (ev) {
      if (ev.target.name === 'service') { track('form_service', { service: ev.target.value }); presetType(); }
      if (ev.target.name === 'package') track('form_package', { package: ev.target.value });
      if (ev.target.name === 'extras') track('form_extras', { extra: ev.target.value, on: ev.target.checked });
      sync(); save();
    });
    window.addEventListener('pagehide', function () { var okBox = document.querySelector('.rq-ok'); if ((!okBox || okBox.hidden) && started) track('form_abandon', { step: cur }); });

    // Start: gespeicherter Stand (auch aus einer anderen Sprachfassung), dann Adressparameter (Einstieg von Leistungsseite/Teilen-Link)
    var saved = store.get(KEY, SS);
    if (saved && saved.s) { apply(saved.s); maxSeen = saved.max || 1; }
    var qs = new URLSearchParams(location.search);
    var qSvc = qs.get('leistung'), qPk = qs.get('paket');
    if (qPk && !qSvc && PK[qPk]) qSvc = 'eventfilm';            // alte Links ?paket=4h
    if (qSvc && SV[qSvc]) apply({ service: qSvc });
    sync();
    if (qPk && (PK[qPk] || qPk === 'custom') && SV[val('service')] && SV[val('service')].priced) apply({ package: qPk });
    presetType();
    if (qs.get('fotos') === '1' && val('service') === 'eventfilm') { var ph = $('input[name="extras"][value="photos"]'); if (ph) ph.checked = true; }
    sync();
    var startStep = 1;
    var hs = +((/#schritt-(\d)/.exec(location.hash) || [])[1]) || (saved && !qSvc ? saved.step : 0) || 1;
    if (qSvc && SV[qSvc]) hs = Math.max(hs, 2);                  // Leistung schon gewählt → direkt zum Umfang
    if (hs > 1) { var bad = firstInvalid(hs); startStep = bad || hs; }
    $('.rq-err').hidden = true;
    $$('.fld.bad, .grp.bad').forEach(function (f) { f.classList.remove('bad'); var p = f.querySelector('.ferr'); if (p) p.hidden = true; });
    $$('[aria-invalid]').forEach(function (i) { i.removeAttribute('aria-invalid'); });
    show(startStep, { replace: true, noFocus: true });

    // Absenden
    rq.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (busy) return;                                        // Doppelklick / mehrfaches Absenden
      var m = $('.form-msg'); m.hidden = true;
      for (var i = 1; i <= N; i++) if (!validate(i)) { show(i); validate(i); return; }
      var s = state(), r = calc(s);
      var text = [s.message, s.ev_desc, s.ev_req, s.img_desc, s.ind_desc, s.photo_scope, s.first, s.last, s.company, s.ev_venue].join(' ');
      var sp = spamCheck(rq, text, T);
      if (sp === 'bot') { return; }
      if (sp) { m.textContent = sp; m.hidden = false; return; }
      busy = true;
      var btn = $('[data-act="send"]'), lab = btn.textContent;
      btn.disabled = true; btn.setAttribute('aria-busy', 'true'); btn.textContent = T.sending;
      var ref = 'MM-' + new Date().toISOString().slice(2, 10).replace(/-/g, '') + '-' + Math.random().toString(36).slice(2, 6).toUpperCase();
      var D = C.de, du = duration(s);
      var data = {
        subject: 'Projektanfrage: ' + (D.services[s.service] || '') + (PK[s.package] ? ' – ' + C.names.packages_de[s.package] : '') + ' (' + ref + ')' + (TEST ? ' [TEST]' : ''),
        from_name: 'Website mayorovmedia.com',
        'Vorgangsnummer': ref,
        'Leistung': (D.services[s.service] || '') + ' [' + s.service + ']',
        'Paket': PK[s.package] ? C.names.packages_de[s.package] + ' [' + s.package + '], ' + PK[s.package].hours + ' Std. Drehzeit' : (s.package === 'custom' ? 'Individuelle Drehdauer [custom]' : '–'),
        'Zusatzleistungen': r.extras.map(function (k) { return D.extras[k] + ' [' + k + ']'; }).join(', ') + (SV[s.service] && SV[s.service].photos_included ? ' (40 Fotos im Paket enthalten)' : '') || '–',
        'Summe netto laut Formular': r.priced ? r.net + ' EUR' : 'auf Anfrage',
        'Summe brutto laut Formular': r.priced ? r.gross.toFixed(2) + ' EUR (inkl. 19 % MwSt.)' : '',
        'Preishinweis': r.priced ? 'Im Browser berechnet, nicht verbindlich – Preis anhand der Paketkennung prüfen.' : '',
        'Offene Kostenpunkte': r.open.map(function (k) { return D.extras[k]; }).concat(r.travel ? ['Fahrt-/Reisekosten'] : []).concat(r.multi ? ['Mehrtägiges Event'] : []).join(', ') || '–',
        'Konferenz': s.service === 'konferenz' ? (s.conf_scope || []).map(function (k) { return D.conf_scopes[k]; }).join(', ') + ' · Bühnen: ' + (s.conf_stages || '–') + ' · Vorträge: ' + (s.conf_talks || '–') : '',
        'Foto-Umfang': s.service === 'fotografie' ? s.photo_scope : '',
        'Projekt': s.service === 'imagefilm' ? [s.img_desc, 'Ergebnis: ' + (s.img_goal || '–'), 'Zeitraum: ' + (s.img_time || '–'), 'Budget: ' + (s.img_budget || '–')].join('\n') : (s.ind_desc || ''),
        'Event': [s.ev_name, D.ev_types[s.ev_type] || s.ev_type].filter(Boolean).join(' · '),
        'Datum': (s.ev_date || 'offen') + (s.ev_multi ? ' bis ' + (s.ev_end_date || '?') + ' (mehrtägig)' : ''),
        'Zeit': s.ev_start ? s.ev_start + '–' + (s.ev_end || '?') + (du ? ' (' + du.h + ' Std.' + (du.over ? ', endet am Folgetag' : '') + ')' : '') : '–',
        'Einsatzort': (D.ev_areas[s.ev_area] || '') + ' · ' + (s.ev_loc_unknown ? 'Location steht noch nicht fest' : [s.ev_venue, s.ev_address, s.ev_city].filter(Boolean).join(', ')),
        'Teilnehmer': s.ev_people || '–', 'Beschreibung': s.ev_desc || '', 'Anforderungen': s.ev_req || '',
        'Name': (s.first + ' ' + s.last).trim(), 'Firma': s.company || '–', 'email': s.email, 'Telefon': s.phone || '–', 'Nachricht': s.message || '',
        'Sprache': L, 'Seite': location.pathname, 'Hinweis': 'Unverbindliche Anfrage (V2-Prozess). Verfügbarkeit prüfen, Angebot senden.'
      };
      Object.keys(data).forEach(function (k) { if (data[k] === '') delete data[k]; });
      sendPayload(data).then(function () {
        markSent(); track('form_success', { form: 'request', service: s.service, package: s.package || null });
        store.del(KEY, SS);
        var ok = document.querySelector('.rq-ok');
        ok.querySelector('[data-out="oksum"]').innerHTML = renderReview().replace(/<button[^>]*>.*?<\/button>/g, '');
        ok.querySelector('[data-out="ref"]').textContent = ref; ok.querySelector('.ref').hidden = false;
        if (TEST) ok.querySelector('.test-ok').hidden = false;
        document.querySelector('.rq-wrap').hidden = true;
        ok.hidden = false; ok.focus(); ok.scrollIntoView({ block: 'start' });
        try { history.replaceState({ rq: 'ok' }, '', location.pathname + '#gesendet'); } catch (e) {}
      }).catch(function () {
        busy = false; btn.disabled = false; btn.removeAttribute('aria-busy'); btn.textContent = lab;
        m.textContent = T.e_net; m.hidden = false; m.focus && m.focus();
        track('form_error', { form: 'request', type: 'network' });
      });
    });
  })();
})();

/* V2: Projektfilter (Briefing Abschnitt 7) – ohne JS bleibt die Liste vollständig */
(function () {
  var box = document.querySelector('.proj-filter');
  if (!box) return;
  var cards = [].slice.call(document.querySelectorAll('.proj-card[data-cat]'));
  var out = document.querySelector('.proj-count');
  var tpl = box.getAttribute('data-count') || '{n} / {t}';
  box.hidden = false; if (out) out.hidden = false;
  function run(cat) {
    var n = 0;
    cards.forEach(function (c) { var on = cat === 'all' || c.getAttribute('data-cat') === cat; c.hidden = !on; if (on) n++; });
    [].forEach.call(box.querySelectorAll('[data-filter]'), function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-filter') === cat)); });
    if (out) out.textContent = tpl.replace('{n}', n).replace('{t}', cards.length);
  }
  box.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-filter]'); if (!b) return;
    run(b.getAttribute('data-filter'));
    if (window.mmTrack) window.mmTrack('project_filter', { category: b.getAttribute('data-filter') });
  });
  run('all');
})();

/* V2: Seitenübergänge (CSS @view-transition) – abgebrochene Übergänge bei schnellen Klicks nicht als Fehler melden */
['pageswap', 'pagereveal'].forEach(function (t) {
  window.addEventListener(t, function (e) {
    var vt = e.viewTransition; if (!vt) return;
    [vt.ready, vt.finished, vt.updateCallbackDone].forEach(function (p) { if (p && p.catch) p.catch(function () {}); });
  });
});

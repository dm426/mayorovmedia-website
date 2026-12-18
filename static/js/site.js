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
  if (bar && !document.querySelector('form.book')) {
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

  // ---- Buchung: Paket vorwählen (?paket=2h|4h|8h), Summe berechnen
  var book = document.querySelector('form.book');
  if (book) {
    var m = /[?&]paket=(2h|4h|8h)/.exec(location.search);
    if (m) { var r0 = book.querySelector('input[data-key="' + m[1] + '"]'); if (r0) r0.checked = true; }
    if (/[?&]fotos=1/.test(location.search)) book.querySelector('input[name="Fotos"]').checked = true;
    var date = book.querySelector('input[name="Datum"]');
    if (date) { var t = new Date(); date.min = t.getFullYear() + '-' + ('0' + (t.getMonth() + 1)).slice(-2) + '-' + ('0' + t.getDate()).slice(-2); }
    var fmt = function (n) { return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g, cfg.lang === 'en' ? ',' : '.'); };
    var cur = function (n) { return cfg.lang === 'en' ? '€' + fmt(n) : fmt(n) + ' €'; };
    var sum = function () {
      var p = book.querySelector('input[name="Paket"]:checked');
      var ph = book.querySelector('input[name="Fotos"]');
      var total = (p ? +p.dataset.price : 0) + (ph.checked ? +ph.dataset.price : 0);
      book.querySelector('[data-sum="pkg"]').textContent = p ? p.dataset.label + ' · ' + cur(+p.dataset.price) : '–';
      book.querySelector('[data-sum="photos"]').textContent = ph.checked ? cur(+ph.dataset.price) : (msg.sum_none || '–');
      book.querySelector('[data-sum="total"]').textContent = p ? cur(total) : '–';
      book.querySelector('input[name="Summe netto"]').value = p ? fmt(total) + ' EUR' : '';
    };
    var sbar = document.querySelector('.bookbar');
    if (sbar) {
      sbar.hidden = false;
      var sTxt = sbar.querySelector('span'), sBtn = sbar.querySelector('a'), submit = book.querySelector('button[type="submit"]');
      sBtn.textContent = cfg.to_submit || sBtn.textContent;
      sBtn.setAttribute('href', '#');
      sBtn.addEventListener('click', function (ev) { ev.preventDefault(); submit.scrollIntoView({ block: 'center', behavior: 'smooth' }); });
      var sync = function () {
        sTxt.textContent = book.querySelector('[data-sum="total"]').textContent;
        var r = submit.getBoundingClientRect();
        sbar.classList.toggle('on', !(r.top < window.innerHeight && r.bottom > 0));
      };
      book.addEventListener('change', function () { setTimeout(sync, 0); });
      window.addEventListener('scroll', sync, { passive: true });
      setTimeout(sync, 0);
    }
    book.addEventListener('change', sum);
    sum();
  }

  // ---- Formulare (Kontakt + Buchung) mit Spamschutz
  // 1) zwei unsichtbare Felder  2) Mindestzeit vor dem Absenden  3) Versand nur mit JavaScript
  // 4) höchstens zwei Links in der Nachricht  5) höchstens 4 Anfragen pro Stunde je Browser  6) Spamprüfung beim Formular-Dienst
  var recent = function () {
    try {
      var a = JSON.parse(localStorage.getItem('mm_sent') || '[]').filter(function (x) { return Date.now() - x < 36e5; });
      return a;
    } catch (e) { return []; }
  };
  document.querySelectorAll('form.js-form').forEach(function (form) {
    var out = form.querySelector('.form-msg');
    var btn = form.querySelector('button[type="submit"]');
    var label = btn.textContent;
    var fail = function (text) { out.textContent = text; out.hidden = false; btn.disabled = false; btn.textContent = label; };
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      out.hidden = true;
      var d = new FormData(form);
      if (d.get('website') || d.get('botcheck')) { form.reset(); return; }           // Bot: still verwerfen
      if (Date.now() - loadedAt < 4000) { fail(msg.err_fast); return; }
      var text = (d.get('Nachricht') || '') + ' ' + (d.get('Ort') || '') + ' ' + (d.get('Name') || '') + ' ' + (d.get('Firma') || '');
      if ((text.match(/https?:\/\/|www\./gi) || []).length > 2 || /<a\s|\[url/i.test(text)) { fail(msg.err_links); return; }
      var sent = recent();
      if (sent.length >= 4) { fail(msg.err_limit); return; }
      d.delete('website'); d.delete('botcheck');
      var lines = [];
      d.forEach(function (v, k) { if (v && k !== 'Einwilligung') lines.push(k + ': ' + v); });
      var subject = form.dataset.subject + (d.get('Paket') ? ' – ' + d.get('Paket') : (d.get('Thema') ? ' – ' + d.get('Thema') : ''));
      var done = function () {
        try { sent.push(Date.now()); localStorage.setItem('mm_sent', JSON.stringify(sent)); } catch (e) {}
        form.hidden = true;
        var ok = form.parentNode.querySelector('.form-ok');
        if (ok) { ok.hidden = false; ok.focus(); ok.scrollIntoView({ block: 'center' }); }
      };
      if (!cfg.key) {
        // Ohne Formular-Dienst: Nachricht im Mailprogramm öffnen
        location.href = 'mailto:' + cfg.mail + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
        out.textContent = msg.mail_hint || ''; out.classList.add('info'); out.hidden = false;
        return;
      }
      btn.disabled = true; btn.textContent = msg.sending || '…';
      d.append('access_key', cfg.key);
      d.append('subject', subject);
      d.append('from_name', 'Website mayorovmedia.com');
      d.append('Seite', location.pathname);
      fetch('https://api.web3forms.com/submit', { method: 'POST', body: d, headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok || !j.success) throw 0; done(); }); })
        .catch(function () { fail(msg.err); });
    });
  });
})();

// Mayorov Media – Videos, Formulare, Buchung. Keine externen Bibliotheken.
(function () {
  'use strict';
  var cfg = {};
  try { cfg = JSON.parse(document.getElementById('mm-cfg').textContent); } catch (e) {}
  var msg = cfg.msg || {};
  var loadedAt = Date.now();

  // ---- Hintergrundvideo: erst nach dem Seitenaufbau laden; am Handy die kleine Fassung, im Datensparmodus gar nicht
  var bg = document.querySelector('.hero-bg');
  if (bg && bg.dataset.src) {
    window.addEventListener('load', function () {
      var c = navigator.connection || {};
      if (c.saveData || /(^|-)2g$/.test(c.effectiveType || '')) return;
      if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      bg.src = window.innerWidth < 760 ? bg.dataset.srcS : bg.dataset.src;
      var p = bg.play(); if (p && p.catch) p.catch(function () {});
    });
  }

  // ---- Videos: erst beim Klick von Vimeo laden (Datenschutz + Ladezeit)
  document.querySelectorAll('.vid').forEach(function (b) {
    b.addEventListener('click', function () {
      if (b.querySelector('iframe')) return;
      var f = document.createElement('iframe');
      f.src = 'https://player.vimeo.com/video/' + b.dataset.vimeo + '?dnt=1&autoplay=1' + (b.dataset.h ? '&h=' + b.dataset.h : '');
      f.allow = 'autoplay; fullscreen; picture-in-picture';
      f.allowFullscreen = true;
      f.title = b.getAttribute('aria-label') || 'Video';
      b.appendChild(f);
    });
  });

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

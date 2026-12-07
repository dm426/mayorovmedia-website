// Videos: erst beim Klick von Vimeo laden (Datenschutz + Ladezeit)
document.querySelectorAll('.vid').forEach(function (b) {
  b.addEventListener('click', function () {
    if (b.querySelector('iframe')) return;
    var src = 'https://player.vimeo.com/video/' + b.dataset.vimeo + '?dnt=1&autoplay=1' + (b.dataset.h ? '&h=' + b.dataset.h : '');
    var f = document.createElement('iframe');
    f.src = src;
    f.allow = 'autoplay; fullscreen; picture-in-picture';
    f.allowFullscreen = true;
    f.title = b.getAttribute('aria-label') || 'Video';
    b.appendChild(f);
  });
});

// Kontaktformular
var form = document.querySelector('.form');
if (form) {
  form.addEventListener('submit', function (ev) {
    var d = new FormData(form);
    if (d.get('_gotcha')) { ev.preventDefault(); return; }
    var msg = form.querySelector('.form-msg');
    if (form.dataset.mailto !== undefined) {
      // Ohne Formulardienst: Nachricht im Mailprogramm der Besucherin / des Besuchers öffnen
      ev.preventDefault();
      var body = 'Name: ' + d.get('name') + '\nE-Mail: ' + d.get('email') + '\nTelefon: ' + (d.get('telefon') || '-') + '\n\n' + d.get('nachricht');
      location.href = 'mailto:' + form.dataset.mailto + '?subject=' + encodeURIComponent('Anfrage Eventfilm') + '&body=' + encodeURIComponent(body);
      return;
    }
    ev.preventDefault();
    fetch(form.action, { method: 'POST', body: d, headers: { Accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw 0; form.reset(); msg.hidden = false; })
      .catch(function () { msg.textContent = 'Das hat leider nicht geklappt. Bitte rufen Sie uns an oder schreiben Sie eine E-Mail.'; msg.hidden = false; });
  });
}

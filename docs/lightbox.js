// Zvětšení obrázků: klik otevře, Esc zavře, šipky vlevo a vpravo listují.
// Bez JavaScriptu odkaz otevře obrázek samotný.
(function () {
  var triggers = Array.prototype.slice.call(document.querySelectorAll('a[data-lb]'));
  if (!triggers.length || typeof HTMLDialogElement === 'undefined') return;

  var words = document.documentElement.lang === 'en'
    ? { label: 'Enlarged screen', prev: 'Previous', next: 'Next', close: 'Close', of: ' of ' }
    : { label: 'Zvětšená obrazovka', prev: 'Předchozí', next: 'Další', close: 'Zavřít', of: ' z ' };

  var dlg = document.createElement('dialog');
  dlg.className = 'lb';
  dlg.setAttribute('aria-label', words.label);
  dlg.innerHTML =
    '<div class="lb-in"><figure><img alt=""><figcaption></figcaption></figure>' +
    '<div class="lb-bar">' +
    '<button type="button" data-act="prev">' + words.prev + '</button>' +
    '<span class="lb-count" aria-live="polite"></span>' +
    '<button type="button" data-act="next">' + words.next + '</button>' +
    '<button type="button" data-act="close">' + words.close + '</button>' +
    '</div></div>';
  document.body.appendChild(dlg);

  var img = dlg.querySelector('img');
  var cap = dlg.querySelector('figcaption');
  var cnt = dlg.querySelector('.lb-count');
  var index = 0;
  var opener = null;

  function show(n) {
    index = (n + triggers.length) % triggers.length;
    var t = triggers[index];
    var thumb = t.querySelector('img');
    img.src = t.getAttribute('href');
    img.alt = thumb ? thumb.alt : '';
    cap.textContent = t.getAttribute('data-caption') || '';
    cnt.textContent = (index + 1) + words.of + triggers.length;
  }

  triggers.forEach(function (t, n) {
    t.addEventListener('click', function (e) {
      e.preventDefault();
      opener = t;
      show(n);
      dlg.showModal();
      dlg.querySelector('[data-act="close"]').focus();
    });
  });

  dlg.addEventListener('click', function (e) {
    var act = e.target.closest('[data-act]');
    if (act) {
      var a = act.getAttribute('data-act');
      if (a === 'prev') show(index - 1);
      else if (a === 'next') show(index + 1);
      else dlg.close();
    } else if (e.target === dlg) {
      dlg.close();
    }
  });

  dlg.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { show(index + 1); e.preventDefault(); }
    else if (e.key === 'ArrowLeft') { show(index - 1); e.preventDefault(); }
  });

  dlg.addEventListener('close', function () {
    if (opener) opener.focus();
  });
})();

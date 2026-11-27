// Filtro portfolio
(function () {
  var chips = document.querySelectorAll('.chip');
  var cards = document.querySelectorAll('.card');
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var f = chip.getAttribute('data-filter');
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'); });
      cards.forEach(function (card) {
        card.hidden = !(f === 'all' || card.getAttribute('data-cat') === f);
      });
    });
  });
})();

// Articoli: letti da data/articoli.json (lo aggiornerà l'agente di pubblicazione)
(function () {
  var box = document.querySelector('.articles');
  if (!box) return;
  var lang = box.getAttribute('data-lang');
  function empty() {
    var p = document.createElement('p');
    p.className = 'empty';
    p.textContent = box.getAttribute('data-empty');
    box.appendChild(p);
  }
  fetch(box.getAttribute('data-src'), { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.json() : []; })
    .then(function (items) {
      items = (items || []).filter(function (a) { return !a.lang || a.lang === lang; }).slice(0, 6);
      if (!items.length) return empty();
      items.forEach(function (a) {
        var art = document.createElement('article');
        art.className = 'article';
        var t = document.createElement('time');
        t.dateTime = a.date || '';
        t.textContent = a.date ? new Date(a.date).toLocaleDateString(lang === 'en' ? 'en-GB' : 'it-IT') : '';
        var h = document.createElement('h3');
        h.textContent = a.title || '';
        var p = document.createElement('p');
        p.textContent = a.summary || '';
        art.append(t, h, p);
        if (a.url) {
          var l = document.createElement('a');
          l.href = a.url; l.target = '_blank'; l.rel = 'noopener';
          l.textContent = lang === 'en' ? 'Read more →' : 'Leggi →';
          art.appendChild(l);
        }
        box.appendChild(art);
      });
    })
    .catch(empty);
})();

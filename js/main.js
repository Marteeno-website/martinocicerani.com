(function () {
  var root = document.documentElement;
  var gate = document.querySelector('.gate');
  var outside = document.querySelectorAll('.site-header, main, .footer, .skip');
  var chips = document.querySelectorAll('.chip');
  var cards = document.querySelectorAll('.card');

  // ---- Filtro portfolio ----
  function filter(f) {
    var view = root.getAttribute('data-view');
    chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-filter') === f ? 'true' : 'false'); });
    cards.forEach(function (card) {
      var show = f === 'all' ||
        (f === 'feat' ? (card.getAttribute('data-feat') || '').indexOf(view) > -1 : card.getAttribute('data-cat') === f);
      card.hidden = !show;
    });
    var grid = document.querySelector('.grid');
    if (grid) grid.scrollLeft = 0;
  }
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () { filter(chip.getAttribute('data-filter')); });
  });

  // ---- Vista (cliente / recruiter / tutto) ----
  function applyView(v, fromUser) {
    root.setAttribute('data-view', v);
    try { localStorage.setItem('mc-view', v); } catch (x) {}
    document.querySelectorAll('.view-btn').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-set-view') === v ? 'true' : 'false');
    });
    // "In evidenza" non esiste nella vista Tutto
    var feat = document.querySelector('.chip[data-filter="feat"]');
    if (feat) feat.hidden = (v === 't');
    filter(v === 't' ? 'all' : 'feat');
    // motivo del contatto preimpostato
    var pre = { c: 'sito', r: 'lavoro', t: 'sito' }[v];
    var radio = document.querySelector('input[name="motivo"][value="' + pre + '"]');
    if (radio) radio.checked = true;
    if (fromUser) window.scrollTo(0, 0);
  }

  function closeGate() {
    root.removeAttribute('data-gate');
    if (gate) gate.hidden = true;
    outside.forEach(function (el) { el.removeAttribute('inert'); });
  }

  document.querySelectorAll('[data-set-view]').forEach(function (b) {
    b.addEventListener('click', function () {
      applyView(b.getAttribute('data-set-view'), true);
      closeGate();
      var h = document.querySelector('#top');
      if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    });
  });

  applyView(root.getAttribute('data-view') || 't', false);

  if (gate && root.hasAttribute('data-gate')) {
    gate.hidden = false;
    outside.forEach(function (el) { el.setAttribute('inert', ''); });
    var first = gate.querySelector('.gate-btn');
    if (first) first.focus();
    gate.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') { applyView('t', false); closeGate(); }
    });
  }
})();

// ---- Articoli: letti da data/articoli.json (li aggiornerà l'agente di pubblicazione) ----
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

// ---- Animazioni leggere: comparsa all'ingresso, contatori, terminale ----
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      en.target.classList.add('in');
      if (en.target.hasAttribute('data-count')) count(en.target);
      io.unobserve(en.target);
    });
  }, { threshold: 0.15 }) : null;

  function count(el) {
    var end = parseInt(el.getAttribute('data-count'), 10), suf = el.getAttribute('data-suffix') || '';
    if (reduce || isNaN(end)) { el.textContent = end + suf; return; }
    var t0 = null;
    function step(ts) {
      if (!t0) t0 = ts;
      var k = Math.min((ts - t0) / 1200, 1);
      el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))) + suf;
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  document.querySelectorAll('.reveal, [data-count]').forEach(function (el) {
    if (io && !reduce) io.observe(el); else { el.classList.add('in'); }
  });

  // terminale: riscrive le righe della vista attiva, una lettera alla volta
  var timer = null;
  function typeTerm() {
    var view = document.documentElement.getAttribute('data-view');
    var body = document.querySelector('.term-body[data-v="' + view + '"]');
    if (!body || reduce) return;
    var lines = JSON.parse(body.getAttribute('data-lines') || '[]');
    var rows = body.querySelectorAll('.tl');
    rows.forEach(function (r) { r.textContent = ''; r.classList.remove('typing'); });
    var li = 0, ci = 0;
    clearTimeout(timer);
    (function tick() {
      if (li >= rows.length) return;
      var r = rows[li], full = lines[li];
      r.classList.add('typing');
      if (full.charAt(0) === '>') { // i comandi si "digitano"
        ci++; r.textContent = full.slice(0, ci);
        if (ci < full.length) { timer = setTimeout(tick, 38); return; }
      } else { r.textContent = full; }
      r.classList.remove('typing'); li++; ci = 0;
      timer = setTimeout(tick, full.charAt(0) === '>' ? 260 : 420);
    })();
  }
  typeTerm();
  document.querySelectorAll('[data-set-view]').forEach(function (b) { b.addEventListener('click', function () { setTimeout(typeTerm, 30); }); });
})();

/* martinocicerani.com — script del sito, senza librerie.
   Animazioni solo con transform/opacity, video caricati solo quando servono,
   tutto si disattiva con "riduci movimento". */
(function () {
  'use strict';
  var root = document.documentElement;
  var REDUCE = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var HOVER = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var EN = root.lang === 'en';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var store = { set: function (k, v) { try { localStorage.setItem(k, v); } catch (x) {} } };
  var DATA = [];
  try { DATA = JSON.parse(($('#pdata') || {}).textContent || '[]'); } catch (x) {}

  /* ---------- nome in stile matrix: le lettere si "decodificano" ---------- */
  (function () {
    var el = $('.mx-t'); if (!el || REDUCE) return;
    var final = el.getAttribute('data-text'), glyphs = '01アイウエオカキクケコｱｲｳｴｵ#$%&*+<>';
    var busy = false;
    function run() {
      if (busy) return; busy = true;
      var frame = 0, total = 26;
      (function step() {
        var out = '';
        for (var i = 0; i < final.length; i++) {
          var settle = Math.floor(total * (i + 1) / final.length);
          if (frame >= settle || final[i] === '.') out += final[i];
          else out += '<span class="sc">' + glyphs[(Math.random() * glyphs.length) | 0] + '</span>';
        }
        el.innerHTML = out;
        if (frame++ < total) setTimeout(step, 45); else { el.textContent = final; busy = false; }
      })();
    }
    run();
    var brand = $('.brand'); if (brand) brand.addEventListener('mouseenter', run);
  })();

  /* ---------- video: si caricano solo quando servono ---------- */
  function playVideo(v) {
    if (!v || REDUCE) return;
    if (!v.getAttribute('src') && v.getAttribute('data-src')) v.src = v.getAttribute('data-src');
    var p = v.play(); if (p && p.catch) p.catch(function () {});
  }
  function pauseVideo(v) { if (v && !v.paused) v.pause(); }

  /* ---------- anteprima progetto (tendina e mappa) ---------- */
  var ICON = '<svg class="ph" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="5" y="6" width="22" height="20" rx="3"/><path d="M5 11h22"/></svg>';
  function fillPreview(panel, i) {
    var d = DATA[i]; if (!panel || !d) return;
    if (panel.getAttribute('data-p') === String(i)) { playVideo($('video', panel)); return; }
    panel.setAttribute('data-p', i);
    var media = $('.pv-media', panel);
    media.classList.toggle('vert', !!d.v);
    if (d.m && !REDUCE) {
      media.innerHTML = '<video muted loop playsinline preload="none" aria-hidden="true"></video>';
      var v = $('video', media);
      v.setAttribute('poster', '/media/' + d.m + '/poster.webp');
      v.setAttribute('data-src', '/media/' + d.m + '/preview.mp4');
      playVideo(v);
    } else if (d.m) {
      media.innerHTML = '<img src="/media/' + d.m + '/poster.webp" alt="">';
    } else {
      media.innerHTML = ICON;
    }
    $('.pv-cat', panel).textContent = d.cat + ' · ' + d.st;
    $('.pv-t', panel).textContent = d.t;
    $('.pv-d', panel).textContent = d.d;
    $('.pv-s', panel).textContent = d.s;
    var a = $('.pv-open', panel);
    a.textContent = (d.k || (EN ? 'Open' : 'Apri')) + ' →';
    if (d.u) { a.href = d.u; panel.classList.remove('nolink'); } else { a.removeAttribute('href'); panel.classList.add('nolink'); }
  }
  function bindItems(items, panel, onShow) {
    items.forEach(function (it) {
      var i = it.getAttribute('data-p');
      function show() {
        items.forEach(function (x) { x.classList.toggle('on', x === it); });
        fillPreview(panel, i); if (onShow) onShow(it);
      }
      it.addEventListener('mouseenter', show);
      it.addEventListener('focus', show);
      it.addEventListener('click', function (ev) {
        // touch: primo tocco = anteprima, secondo tocco (o "Apri") = vai al sito
        if (!HOVER && !it.classList.contains('on')) { ev.preventDefault(); show(); return; }
        if (it.getAttribute('aria-disabled') === 'true') { ev.preventDefault(); show(); }
      });
    });
  }

  /* ---------- tendina Progetti ---------- */
  (function () {
    var btn = $('.mega-btn'), mega = $('#mega'); if (!btn || !mega) return;
    var panel = $('.mega-pv', mega), closeT = null;
    function open() {
      clearTimeout(closeT);
      if (!mega.hidden) return;
      mega.hidden = false; btn.setAttribute('aria-expanded', 'true');
      var on = $('.pv-item.on', mega) || $('.pv-item', mega);
      if (on) { on.classList.add('on'); fillPreview(panel, on.getAttribute('data-p')); }
    }
    function close() { mega.hidden = true; btn.setAttribute('aria-expanded', 'false'); pauseVideo($('video', panel)); }
    btn.addEventListener('click', function () { if (mega.hidden) open(); else close(); });
    if (HOVER) {
      [btn, mega].forEach(function (el) {
        el.addEventListener('mouseenter', open);
        el.addEventListener('mouseleave', function () { closeT = setTimeout(close, 280); });
      });
    }
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !mega.hidden) { close(); btn.focus(); } });
    document.addEventListener('click', function (e) { if (!mega.hidden && !mega.contains(e.target) && !btn.contains(e.target)) close(); });
    bindItems($$('.pv-item', mega), panel);
  })();

  /* ---------- impostazioni vista su mobile ---------- */
  (function () {
    var t = $('.sub-toggle'), sub = $('#subbar'); if (!t || !sub) return;
    t.addEventListener('click', function () {
      var o = sub.classList.toggle('open'); t.setAttribute('aria-expanded', o ? 'true' : 'false');
    });
  })();

  /* ---------- filtro progetti ---------- */
  var chips = $$('.chip'), cards = $$('.card');
  function filter(f) {
    var view = root.getAttribute('data-view');
    chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-filter') === f ? 'true' : 'false'); });
    cards.forEach(function (card) {
      card.hidden = !(f === 'all' || (f === 'feat' ? (card.getAttribute('data-feat') || '').indexOf(view) > -1 : card.getAttribute('data-cat') === f));
    });
    var g = $('.grid'); if (g) g.scrollLeft = 0;
  }
  chips.forEach(function (c) { c.addEventListener('click', function () { filter(c.getAttribute('data-filter')); }); });

  /* ---------- slider infinito dei casi in evidenza ---------- */
  var Slider = (function () {
    var sl = $('.slider'); if (!sl) return { build: function () {} };
    var view = $('.sl-view', sl), track = $('.sl-track', sl), dotsBox = $('.sl-dots', sl), playBtn = $('.sl-play', sl);
    var all = $$('.feat', track), slides = [], idx = 0, timer = null, resumeT = null, hold = false, inView = false;
    var userPaused = REDUCE, DELAY = parseInt(sl.getAttribute('data-autoplay'), 10) || 6500;
    function cur() { var n = slides.length; return slides[(idx % n + n) % n]; }
    function syncVideos() {
      all.forEach(function (f) { if (f !== cur()) pauseVideo($('video', f)); });
      if (cur() && inView) playVideo($('video', cur()));
    }
    function mark() {
      if (!slides.length) return;
      var n = slides.length, k = (idx % n + n) % n;
      $$('.sl-dot', dotsBox).forEach(function (d, j) { d.setAttribute('aria-current', j === k ? 'true' : 'false'); });
      all.forEach(function (f) { f.classList.toggle('on', f === cur()); });
      syncVideos();
    }
    function move(anim) {
      track.classList.toggle('anim', !!anim && !REDUCE);
      track.style.transform = 'translateX(' + (-idx * 100) + '%)';
    }
    function go(i) {
      if (slides.length < 2) return;
      if (i < 0) { idx = slides.length; move(false); void track.offsetWidth; i = slides.length - 1; }
      idx = i; move(true); mark();
      if (REDUCE && idx >= slides.length) { idx = 0; move(false); mark(); }
    }
    track.addEventListener('transitionend', function (e) {
      if (e.target !== track) return;
      if (idx >= slides.length) { idx = 0; move(false); mark(); } // dalla copia torna al primo senza salto visibile
    });
    function schedule() {
      clearTimeout(timer);
      if (userPaused || hold || !inView || document.hidden || slides.length < 2) return;
      timer = setTimeout(function () { go(idx + 1); schedule(); }, DELAY);
    }
    function nudge() { // dopo un'interazione si ferma un attimo, poi riparte da solo
      hold = true; clearTimeout(timer); clearTimeout(resumeT);
      resumeT = setTimeout(function () { hold = false; schedule(); }, 9000);
    }
    function setPlay(p) {
      userPaused = !p; playBtn.setAttribute('aria-pressed', p ? 'true' : 'false');
      playBtn.setAttribute('aria-label', playBtn.getAttribute(p ? 'data-l-pause' : 'data-l-play'));
      playBtn.firstElementChild.textContent = p ? '❚❚' : '▶';
      hold = false; schedule();
    }
    function build() {
      $$('.feat.clone', track).forEach(function (c) { c.parentNode.removeChild(c); });
      slides = all.filter(function (f) { return getComputedStyle(f).display !== 'none'; });
      slides.forEach(function (f) { track.appendChild(f); });
      if (slides.length > 1) { // copia della prima slide in coda: il giro è continuo
        var c = slides[0].cloneNode(true); c.classList.add('clone', 'in'); c.setAttribute('aria-hidden', 'true');
        $$('a,button', c).forEach(function (a) { a.setAttribute('tabindex', '-1'); });
        var cv = $('video', c); if (cv) cv.removeAttribute('src');
        track.appendChild(c);
      }
      dotsBox.innerHTML = '';
      slides.forEach(function (f, k) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'sl-dot';
        b.setAttribute('aria-label', (EN ? 'Case ' : 'Caso ') + (k + 1));
        b.addEventListener('click', function () { nudge(); go(k); });
        dotsBox.appendChild(b);
      });
      $('.slider-ctrl', sl).hidden = slides.length < 2;
      idx = 0; move(false); mark(); schedule();
    }
    $('.sl-prev', sl).addEventListener('click', function () { nudge(); go(idx - 1); });
    $('.sl-next', sl).addEventListener('click', function () { nudge(); go(idx + 1); });
    playBtn.addEventListener('click', function () { setPlay(userPaused); });
    if (HOVER) {
      view.addEventListener('mouseenter', function () { hold = true; clearTimeout(timer); });
      view.addEventListener('mouseleave', function () { hold = false; schedule(); });
    }
    var x0 = null; // trascinamento con dito o mouse
    view.addEventListener('pointerdown', function (e) { x0 = e.clientX; });
    view.addEventListener('pointerup', function (e) {
      if (x0 === null) return; var dx = e.clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) { nudge(); go(idx + (dx < 0 ? 1 : -1)); }
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { inView = en[0].isIntersecting; syncVideos(); schedule(); }, { threshold: 0.3 }).observe(sl);
    } else { inView = true; }
    document.addEventListener('visibilitychange', schedule);
    setPlay(!userPaused);
    return { build: build };
  })();

  /* ---------- mappa (second brain) ---------- */
  var MapView = (function () {
    var map = $('.map'); if (!map) return { layout: function () {} };
    var svg = $('.map-lines', map), me = $('.me-node', map), panel = $('.map-pv');
    var hubs = $$('.hub', map), nodes = $$('.node', map), hideT = null;
    var ANG = { siti: -140, app: -40, giochi: 40, tool: 140 };
    function layout() {
      if (root.getAttribute('data-layout') !== 'map') return;
      var W = map.clientWidth, H = map.clientHeight, cx = W / 2, cy = H / 2;
      var R1x = W * 0.25, R1y = H * 0.25, lines = '';
      me.style.left = cx + 'px'; me.style.top = cy + 'px';
      hubs.forEach(function (h) {
        var c = h.getAttribute('data-hub'), a = ANG[c] * Math.PI / 180;
        var hx = cx + Math.cos(a) * R1x, hy = cy + Math.sin(a) * R1y;
        h.style.left = hx + 'px'; h.style.top = hy + 'px';
        lines += '<path class="l1" d="M' + cx + ' ' + cy + ' Q' + (cx + hx) / 2 + ' ' + cy + ' ' + hx + ' ' + hy + '"/>';
        var kids = nodes.filter(function (n) { return n.getAttribute('data-cat') === c; });
        var spread = Math.min(160, 32 * kids.length), start = ANG[c] - spread / 2;
        kids.forEach(function (n, k) {
          var aa = (start + (kids.length > 1 ? spread * k / (kids.length - 1) : 0)) * Math.PI / 180;
          var rr = (k % 2 ? 165 : 115) * Math.min(1.2, Math.max(.85, W / 1200));
          var nx = Math.min(W - 105, Math.max(105, hx + Math.cos(aa) * rr * 1.4));
          var ny = Math.min(H - 28, Math.max(28, hy + Math.sin(aa) * rr));
          n.style.left = nx + 'px'; n.style.top = ny + 'px';
          lines += '<path class="l2" data-p="' + n.getAttribute('data-p') + '" d="M' + hx + ' ' + hy + ' L' + nx + ' ' + ny + '"/>';
        });
      });
      relax(W, H);
      lines = '';
      hubs.forEach(function (h) {
        var hx = parseFloat(h.style.left), hy = parseFloat(h.style.top);
        lines += '<path class="l1" d="M' + cx + ' ' + cy + ' Q' + (cx + hx) / 2 + ' ' + cy + ' ' + hx + ' ' + hy + '"/>';
        nodes.filter(function (n) { return n.getAttribute('data-cat') === h.getAttribute('data-hub'); }).forEach(function (n) {
          lines += '<path class="l2" data-p="' + n.getAttribute('data-p') + '" d="M' + hx + ' ' + hy + ' L' + n.style.left.replace('px', '') + ' ' + n.style.top.replace('px', '') + '"/>';
        });
      });
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      svg.innerHTML = lines;
    }
    // allontana i nodi che si sovrappongono (anche a hub e centro), restando dentro la mappa
    function relax(W, H) {
      var fixed = hubs.concat([me]).map(function (h) { return { x: parseFloat(h.style.left), y: parseFloat(h.style.top), w: h.offsetWidth + 16, h: h.offsetHeight + 12 }; });
      var b = nodes.map(function (n) { return { el: n, x: parseFloat(n.style.left), y: parseFloat(n.style.top), w: n.offsetWidth + 14, h: n.offsetHeight + 10 }; });
      for (var it = 0; it < 120; it++) {
        var moved = false;
        for (var i = 0; i < b.length; i++) {
          var others = b.slice(i + 1).concat(fixed);
          for (var j = 0; j < others.length; j++) {
            var a = b[i], o = others[j];
            var ox = (a.w + o.w) / 2 - Math.abs(a.x - o.x), oy = (a.h + o.h) / 2 - Math.abs(a.y - o.y);
            if (ox > 0 && oy > 0) {
              moved = true;
              var isFixed = j >= b.length - i - 1;
              if (oy < ox) { var dy = (a.y < o.y ? -1 : 1) * oy / (isFixed ? 1 : 2); a.y += dy; if (!isFixed) o.y -= dy; }
              else { var dx = (a.x < o.x ? -1 : 1) * ox / (isFixed ? 1 : 2); a.x += dx; if (!isFixed) o.x -= dx; }
            }
          }
          var q = b[i];
          q.x = Math.min(W - q.w / 2, Math.max(q.w / 2, q.x)); q.y = Math.min(H - q.h / 2, Math.max(q.h / 2, q.y));
        }
        if (!moved) break;
      }
      b.forEach(function (q) { q.el.style.left = q.x + 'px'; q.el.style.top = q.y + 'px'; });
    }
    function hot(i) { $$('.l2', svg).forEach(function (l) { l.classList.toggle('hot', l.getAttribute('data-p') === String(i)); }); }
    function hide() { panel.classList.remove('show'); pauseVideo($('video', panel)); hot(-1); nodes.forEach(function (n) { n.classList.remove('on'); }); }
    bindItems(nodes, panel, function (n) {
      clearTimeout(hideT);
      var r = n.getBoundingClientRect();
      panel.classList.toggle('left', r.left + r.width / 2 > window.innerWidth / 2);
      panel.classList.add('show'); hot(n.getAttribute('data-p'));
    });
    nodes.forEach(function (n) { n.addEventListener('mouseleave', function () { hideT = setTimeout(hide, 450); }); });
    panel.addEventListener('mouseenter', function () { clearTimeout(hideT); });
    panel.addEventListener('mouseleave', function () { hideT = setTimeout(hide, 300); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
    var rT; window.addEventListener('resize', function () { clearTimeout(rT); rT = setTimeout(layout, 120); });
    return { layout: layout };
  })();

  /* ---------- terminale nell'hero ---------- */
  var termT = null;
  function typeTerm() {
    var body = $('.term-body[data-v="' + root.getAttribute('data-view') + '"]');
    if (!body || REDUCE) return;
    var lines = JSON.parse(body.getAttribute('data-lines') || '[]'), rows = $$('.tl', body), li = 0, ci = 0;
    rows.forEach(function (r) { r.textContent = ''; r.classList.remove('typing'); });
    clearTimeout(termT);
    (function tick() {
      if (li >= rows.length) return;
      var r = rows[li], full = lines[li]; r.classList.add('typing');
      if (full.charAt(0) === '>') { ci++; r.textContent = full.slice(0, ci); if (ci < full.length) { termT = setTimeout(tick, 38); return; } }
      else r.textContent = full;
      r.classList.remove('typing'); li++; ci = 0;
      termT = setTimeout(tick, full.charAt(0) === '>' ? 260 : 420);
    })();
  }

  /* ---------- vista (cliente / recruiter / tutto) e layout (one page / mappa) ---------- */
  var gate = $('.gate'), outside = $$('.site-header, main, .mapview, .footer, .skip');
  function applyView(v, user) {
    root.setAttribute('data-view', v); store.set('mc-view', v);
    $$('.seg-btn[data-set-view]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set-view') === v ? 'true' : 'false'); });
    var feat = $('.chip[data-filter="feat"]'); if (feat) feat.hidden = (v === 't');
    filter(v === 't' ? 'all' : 'feat');
    var pre = { c: 'sito', r: 'lavoro', t: 'sito' }[v];
    var radio = $('input[name="motivo"][value="' + pre + '"]'); if (radio) radio.checked = true;
    Slider.build();
    if (user) { window.scrollTo(0, 0); typeTerm(); }
  }
  function applyLayout(l, user) {
    root.setAttribute('data-layout', l); store.set('mc-layout', l);
    $$('[data-set-layout]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set-layout') === l ? 'true' : 'false'); });
    if (l === 'map') MapView.layout(); else Slider.build();
    if (user) window.scrollTo(0, 0);
  }
  function closeGate() {
    root.removeAttribute('data-gate'); if (gate) gate.hidden = true;
    outside.forEach(function (el) { el.removeAttribute('inert'); });
  }
  $$('[data-set-view]').forEach(function (b) {
    b.addEventListener('click', function () { applyView(b.getAttribute('data-set-view'), true); closeGate(); });
  });
  $$('[data-set-layout]').forEach(function (b) {
    b.addEventListener('click', function () { applyLayout(b.getAttribute('data-set-layout'), true); });
  });

  /* ---------- comparsa all'ingresso + contatori ---------- */
  var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (en) {
    en.forEach(function (x) {
      if (!x.isIntersecting) return;
      x.target.classList.add('in');
      if (x.target.hasAttribute('data-count')) count(x.target);
      io.unobserve(x.target);
    });
  }, { threshold: 0.15 }) : null;
  function count(el) {
    var end = parseInt(el.getAttribute('data-count'), 10), suf = el.getAttribute('data-suffix') || '';
    if (REDUCE || isNaN(end)) { el.textContent = end + suf; return; }
    var t0 = null;
    function step(ts) {
      if (t0 === null) t0 = ts;
      var k = Math.min((ts - t0) / 1200, 1);
      el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))) + suf;
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  $$('.reveal, [data-count]').forEach(function (el) { if (io && !REDUCE) io.observe(el); else el.classList.add('in'); });

  /* ---------- avvio ---------- */
  applyView(root.getAttribute('data-view') || 't', false);
  applyLayout(root.getAttribute('data-layout') || 'page', false);
  typeTerm();
  if (gate && root.hasAttribute('data-gate')) {
    gate.hidden = false;
    outside.forEach(function (el) { el.setAttribute('inert', ''); });
    var first = $('.gate-btn', gate); if (first) first.focus();
    gate.addEventListener('keydown', function (e) { if (e.key === 'Escape') { applyView('t', false); closeGate(); } });
  }

  /* ---------- articoli (data/articoli.json, li aggiornerà l'agente) ---------- */
  (function () {
    var box = $('.articles'); if (!box) return;
    var lang = box.getAttribute('data-lang');
    function empty() { var p = document.createElement('p'); p.className = 'empty'; p.textContent = box.getAttribute('data-empty'); box.appendChild(p); }
    fetch(box.getAttribute('data-src'), { cache: 'no-cache' })
      .then(function (r) { return r.ok ? r.json() : []; })
      .then(function (items) {
        items = (items || []).filter(function (a) { return !a.lang || a.lang === lang; }).slice(0, 6);
        if (!items.length) return empty();
        items.forEach(function (a) {
          var art = document.createElement('article'); art.className = 'article';
          var t = document.createElement('time'); t.dateTime = a.date || '';
          t.textContent = a.date ? new Date(a.date).toLocaleDateString(lang === 'en' ? 'en-GB' : 'it-IT') : '';
          var h = document.createElement('h3'); h.textContent = a.title || '';
          var p = document.createElement('p'); p.textContent = a.summary || '';
          art.append(t, h, p);
          if (a.url) { var l = document.createElement('a'); l.href = a.url; l.target = '_blank'; l.rel = 'noopener'; l.textContent = lang === 'en' ? 'Read more →' : 'Leggi →'; art.appendChild(l); }
          box.appendChild(art);
        });
      }).catch(empty);
  })();
})();

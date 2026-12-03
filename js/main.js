/* martinocicerani.com — script del sito, senza librerie.
   Animazioni solo con transform/opacity o canvas leggero, video caricati solo quando servono,
   tutto si ferma fuori schermo e con "riduci movimento". */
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

  /* ---------- cronologia: il tasto indietro chiude pannelli e torna alla vista precedente ---------- */
  var OV = {}, skipPop = false, popHandlers = [];
  function ovOpen(name, closeFn) {
    OV[name] = closeFn;
    if (!(history.state && history.state.ov === name)) {
      var st = {}; var cur = history.state || {}; for (var k in cur) st[k] = cur[k];
      st.ov = name; history.pushState(st, '');
    }
  }
  function ovClosed(name) {
    if (!OV[name]) return;
    delete OV[name];
    if (history.state && history.state.ov === name) { skipPop = true; history.back(); }
  }
  window.addEventListener('popstate', function (e) {
    if (skipPop) { skipPop = false; return; }
    var st = e.state || {};
    Object.keys(OV).forEach(function (k) { if (st.ov !== k) { var f = OV[k]; delete OV[k]; f(true); } });
    popHandlers.forEach(function (h) { h(st); });
  });

  /* ---------- nome in stile matrix: si riscrive ogni 5 secondi e al passaggio del mouse ---------- */
  (function () {
    var el = $('.mx-t'); if (!el || REDUCE) return;
    var final = el.getAttribute('data-text'), glyphs = '01#$%&*+<>=/?{}[]';  // solo ASCII: stessa larghezza, la riga non va a capo
    var busy = false;
    function run() {
      if (busy || document.hidden) return; busy = true;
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
    setInterval(run, 5000);
    var brand = $('.brand'); if (brand) brand.addEventListener('mouseenter', run);
  })();

  /* ---------- pioggia matrix dietro foto e descrizione ---------- */
  (function () {
    var CH = 'アイウエオカキクケコサシスセソタチツテトナニヌネノ0123456789ABCDEF<>*+=#';
    function Rain(cv) {
      var ctx = cv.getContext('2d'), box = cv.parentNode, fs = 13, W = 0, H = 0, drops = [], on = false, last = 0, raf = 0;
      function size() {
        var r = box.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
        if (!r.width || !r.height) return false;
        W = r.width; H = r.height;
        cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
        drops = []; for (var i = 0; i < Math.ceil(W / fs); i++) drops.push(-Math.random() * H / fs);
        return true;
      }
      function draw() {
        ctx.fillStyle = 'rgba(0,0,0,.09)'; ctx.fillRect(0, 0, W, H);
        ctx.font = fs + 'px "JetBrains Mono",monospace';
        for (var i = 0; i < drops.length; i++) {
          var y = drops[i] * fs, c = CH.charAt((Math.random() * CH.length) | 0);
          ctx.fillStyle = Math.random() > .93 ? '#C8FFD6' : '#1FD15A';
          ctx.fillText(c, i * fs, y);
          if (y > H && Math.random() > .965) drops[i] = 0; else drops[i] += 1;
        }
      }
      function loop(ts) {
        if (!on) return;
        if (ts - last > 55) { last = ts; draw(); }
        raf = requestAnimationFrame(loop);
      }
      function start() { if (on || REDUCE || document.hidden) return; if (!W && !size()) return; on = true; raf = requestAnimationFrame(loop); }
      function stop() { on = false; cancelAnimationFrame(raf); }
      if (REDUCE) { if (size()) for (var k = 0; k < 40; k++) draw(); }
      return { start: start, stop: stop, resize: function () { if (size() && REDUCE) for (var k = 0; k < 40; k++) draw(); } };
    }
    var rains = $$('canvas.rain').map(function (cv) { var r = Rain(cv); r.cv = cv; r.vis = false; return r; });
    if (!rains.length) return;
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (en) {
        en.forEach(function (x) {
          rains.forEach(function (r) { if (r.cv === x.target) { r.vis = x.isIntersecting; if (r.vis) { r.resize(); r.start(); } else r.stop(); } });
        });
      });
      rains.forEach(function (r) { io.observe(r.cv); });
    } else rains.forEach(function (r) { r.start(); });
    document.addEventListener('visibilitychange', function () { rains.forEach(function (r) { if (document.hidden) r.stop(); else if (r.vis) r.start(); }); });
    var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(function () { rains.forEach(function (r) { r.resize(); }); }, 150); });
    window.__rainRefresh = function () { rains.forEach(function (r) { r.resize(); if (r.vis) r.start(); }); };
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
      it.addEventListener('mouseenter', function () { if (HOVER) show(); });
      // su touch il focus arriva insieme al tocco: non deve aprire l'anteprima, altrimenti il tocco porta subito al sito
      it.addEventListener('focus', function () { if (HOVER || (it.matches && it.matches(':focus-visible'))) show(); });
      it.addEventListener('click', function (ev) {
        // touch: primo tocco = anteprima, secondo tocco sullo stesso progetto (o "Apri") = vai al sito
        if (!HOVER && !it.classList.contains('armed')) {
          ev.preventDefault(); show();
          items.forEach(function (x) { x.classList.toggle('armed', x === it); });
          return;
        }
        if (it.getAttribute('aria-disabled') === 'true') { ev.preventDefault(); show(); }
      });
    });
  }

  /* ---------- tendina Progetti ---------- */
  (function () {
    var btn = $('.mega-btn'), mega = $('#mega'); if (!btn || !mega) return;
    var panel = $('.mega-pv', mega), closeT = null, items = $$('.pv-item', mega), rot = null, still = false;
    function rotate() {
      clearInterval(rot); if (REDUCE) return;
      rot = setInterval(function () {
        if (still || mega.hidden || document.hidden) return;
        var cur = items.indexOf($('.pv-item.on', mega)), nx = items[(cur + 1) % items.length];
        items.forEach(function (x) { x.classList.toggle('on', x === nx); x.classList.remove('armed'); });
        fillPreview(panel, nx.getAttribute('data-p'));
      }, 5000);
    }
    var list = $('.mega-list', mega);
    if (HOVER) {
      list.addEventListener('mouseenter', function () { still = true; });
      list.addEventListener('mouseleave', function () { still = false; rotate(); });
    }
    items.forEach(function (it) { it.addEventListener('click', function () { if (!HOVER) still = true; }); });
    function open() {
      clearTimeout(closeT);
      if (!mega.hidden) return;
      mega.hidden = false; btn.setAttribute('aria-expanded', 'true');
      var on = $('.pv-item.on', mega) || $('.pv-item', mega);
      if (on) { on.classList.add('on'); fillPreview(panel, on.getAttribute('data-p')); }
      still = false; rotate();
      if (!HOVER) ovOpen('mega', close);
    }
    function close(fromPop) {
      if (mega.hidden) return;
      mega.hidden = true; btn.setAttribute('aria-expanded', 'false'); pauseVideo($('video', panel)); clearInterval(rot);
      items.forEach(function (x) { x.classList.remove('armed'); });
      if (fromPop !== true) ovClosed('mega');
    }
    btn.addEventListener('click', function () { if (mega.hidden) open(); else close(); });
    if (HOVER) {
      [btn, mega].forEach(function (el) {
        el.addEventListener('mouseenter', open);
        el.addEventListener('mouseleave', function () { closeT = setTimeout(close, 280); });
      });
    }
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !mega.hidden) { close(); btn.focus(); } });
    document.addEventListener('click', function (e) { if (!mega.hidden && !mega.contains(e.target) && !btn.contains(e.target)) close(); });
    bindItems(items, panel);
  })();

  /* ---------- impostazioni vista su mobile ---------- */
  (function () {
    var t = $('.sub-toggle'), sub = $('#subbar'); if (!t || !sub) return;
    function close(fromPop) {
      if (!sub.classList.contains('open')) return;
      sub.classList.remove('open'); t.setAttribute('aria-expanded', 'false');
      if (fromPop !== true) ovClosed('sub');
    }
    t.addEventListener('click', function () {
      if (sub.classList.contains('open')) return close();
      sub.classList.add('open'); t.setAttribute('aria-expanded', 'true'); ovOpen('sub', close);
    });
    window.__closeSub = close;
  })();

  /* ---------- filtro progetti ---------- */
  var chips = $$('.chip'), cards = $$('.card');
  function filter(f) {
    var view = root.getAttribute('data-view');
    chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-filter') === f ? 'true' : 'false'); });
    cards.forEach(function (card) {
      card.hidden = !(f === 'all' || (f === 'feat' ? (card.getAttribute('data-feat') || '').indexOf(view) > -1 : (' ' + card.getAttribute('data-cat') + ' ').indexOf(' ' + f + ' ') > -1));
    });
    var g = $('.grid'); if (g) g.scrollLeft = 0;
  }
  chips.forEach(function (c) { c.addEventListener('click', function () { filter(c.getAttribute('data-filter')); }); });

  /* ---------- slider dei progetti: scorrimento nativo (anche col dito), giro infinito ---------- */
  var Slider = (function () {
    var sl = $('.slider'); if (!sl) return { build: function () {} };
    var view = $('.sl-view', sl), track = $('.sl-track', sl), dotsBox = $('.sl-dots', sl), countEl = $('.sl-count', sl), playBtn = $('.sl-play', sl);
    var slides = $$('.feat', track), n = slides.length, idx = 0, timer = null, resumeT = null, settleT = null;
    var hold = false, inView = false, userPaused = false, progUntil = 0, DELAY = parseInt(sl.getAttribute('data-autoplay'), 10) || 4000;
    if (n < 2) { $('.slider-ctrl', sl).hidden = true; return { build: function () {} }; }
    // copia della prima slide in coda: dall'ultima si scorre in avanti e si torna al primo senza salto visibile
    var clone = slides[0].cloneNode(true);
    clone.classList.add('clone'); clone.setAttribute('aria-hidden', 'true'); clone.removeAttribute('aria-label');
    $$('a,button', clone).forEach(function (a) { a.setAttribute('tabindex', '-1'); });
    var cv = $('video', clone); if (cv) { cv.removeAttribute('src'); cv.removeAttribute('data-src'); }
    track.appendChild(clone);
    function pad(x) { return (x < 10 ? '0' : '') + x; }
    slides.forEach(function (f, k) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'sl-dot';
      b.setAttribute('aria-label', (EN ? 'Project ' : 'Progetto ') + (k + 1));
      b.addEventListener('click', function () { goTo(k, true); schedule(); });
      dotsBox.appendChild(b);
    });
    var dots = $$('.sl-dot', dotsBox);
    function setBtn(f, on) { var b = $('.vid-play', f); if (b) { b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.firstElementChild.textContent = on ? '❚❚' : '▶'; } }
    function stopVid(f) { var v = $('video', f); if (v && !v.paused) v.pause(); setBtn(f, false); }
    function startVid(f) { var v = $('video', f); if (!v) return; if (!v.getAttribute('src')) v.src = v.getAttribute('data-src'); var p = v.play(); if (p && p.catch) p.catch(function () {}); setBtn(f, true); }
    slides.forEach(function (f) {
      var vis = $('.feat-visual', f), b = $('.vid-play', f); if (!b) return;
      b.addEventListener('click', function () { var v = $('video', f); if (v.paused) startVid(f); else { stopVid(f); schedule(); } });
      if (HOVER) {
        vis.addEventListener('mouseenter', function () { startVid(f); });
        vis.addEventListener('mouseleave', function () { stopVid(f); schedule(); });
      }
    });
    function w() { return view.clientWidth || 1; }
    function jump(k) { // spostamento istantaneo, senza animazione né aggancio
      view.style.scrollSnapType = 'none'; view.scrollLeft = k * w();
      requestAnimationFrame(function () { view.style.scrollSnapType = ''; });
    }
    function goTo(k, smooth) {
      progUntil = Date.now() + 1000; // scorrimento nostro, non dell'utente
      if (smooth && !REDUCE && view.scrollTo) view.scrollTo({ left: k * w(), behavior: 'smooth' });
      else jump(k >= n ? 0 : k);
    }
    function posters(k) { // copertine caricate solo per la slide attuale e le vicine
      [k - 1, k, k + 1, k + 2].forEach(function (j) {
        var f = j >= n ? clone : slides[(j + n) % n], v = f && $('video', f);
        if (v && !v.getAttribute('poster') && v.getAttribute('data-poster')) v.setAttribute('poster', v.getAttribute('data-poster'));
      });
    }
    function mark(k) {
      idx = k; posters(k);
      dots.forEach(function (d, j) { d.setAttribute('aria-current', j === k ? 'true' : 'false'); });
      if (countEl) countEl.textContent = pad(k + 1) + ' / ' + pad(n);
      slides.forEach(function (f, j) { f.classList.toggle('on', j === k); if (j !== k) stopVid(f); });
    }
    function settle() {
      var k = Math.round(view.scrollLeft / w());
      if (k >= n) { jump(0); k = 0; }
      if (k !== idx || !slides[k].classList.contains('on')) mark(k);
    }
    view.addEventListener('scroll', function () { clearTimeout(settleT); settleT = setTimeout(settle, 110); }, { passive: true });
    // gira sempre da solo ogni 4 secondi, anche fuori schermo; si ferma solo col tasto pausa
    // (o mentre il dito è sullo slider), e quando la pagina è in un'altra scheda o nella vista mappa
    function schedule() {
      clearTimeout(timer);
      if (userPaused || document.hidden || root.getAttribute('data-layout') === 'map') return;
      timer = setTimeout(function () {
        var cv = $('video', slides[idx]);
        if (hold || !view.clientWidth || (cv && !cv.paused)) return schedule(); // mentre guardi l'anteprima aspetta
        goTo(idx + 1, true); schedule();
      }, DELAY);
    }
    // swipe dell'utente: il conteggio dei 4 secondi riparte da quando ha finito
    view.addEventListener('scroll', function () { if (Date.now() > progUntil) schedule(); }, { passive: true });
    view.addEventListener('touchstart', function () { hold = true; }, { passive: true });
    ['touchend', 'touchcancel'].forEach(function (ev) { view.addEventListener(ev, function () { hold = false; schedule(); }, { passive: true }); });
    view.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); goTo(idx + 1, true); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); if (idx === 0) jump(n); goTo((idx + n - 1) % n, true); }
    });
    $('.sl-prev', sl).addEventListener('click', function () { schedule(); if (idx === 0) { jump(n); requestAnimationFrame(function () { goTo(n - 1, true); }); } else goTo(idx - 1, true); });
    $('.sl-next', sl).addEventListener('click', function () { goTo(idx + 1, true); schedule(); });
    function setPlay(p) {
      userPaused = !p; playBtn.setAttribute('aria-pressed', p ? 'true' : 'false');
      playBtn.setAttribute('aria-label', playBtn.getAttribute(p ? 'data-l-pause' : 'data-l-play'));
      playBtn.firstElementChild.textContent = p ? '❚❚' : '▶';
      hold = false; schedule();
    }
    playBtn.addEventListener('click', function () { setPlay(userPaused); });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) {
        inView = en[0].isIntersecting;
        if (!inView) stopVid(slides[idx]);
      }, { threshold: 0.2 }).observe(sl);
    } else { inView = true; }
    document.addEventListener('visibilitychange', schedule);
    // su mobile la barra dell'indirizzo cambia l'altezza mentre si scorre: si riallinea solo se cambia la larghezza
    var rT, lastW = window.innerWidth; window.addEventListener('resize', function () { if (window.innerWidth === lastW) return; lastW = window.innerWidth; clearTimeout(rT); rT = setTimeout(function () { jump(idx); }, 120); });
    mark(0); setPlay(!userPaused);
    return { build: function () { jump(idx); schedule(); } };
  })();

  /* ---------- mappa (second brain) ---------- */
  var MapView = (function () {
    var map = $('.map'); if (!map) return { layout: function () {} };
    var svg = $('.map-lines', map), me = $('.me-node', map), panel = $('.map-pv'), head = $('.map-head');
    var hubs = $$('.hub', map), nodes = $$('.node', map), hideT = null;
    var ANG = { siti: -145, giochi: -35, app: 32, marketing: 90, tool: 148 };
    function compact() { return window.innerWidth < 900; } // telefoni e tablet in verticale
    function size() {
      if (!compact()) { map.style.height = ''; return; }
      var hh = ($('.site-header') || {}).offsetHeight || 0, mh = head ? head.offsetHeight : 0;
      map.style.height = Math.max(540, window.innerHeight - hh - mh - 8) + 'px';
    }
    function also(n) { return (n.getAttribute('data-also') || '').split(' ').filter(Boolean); }
    function hubPos(c) { var h = $('.hub[data-hub="' + c + '"]', map); return h ? [parseFloat(h.style.left), parseFloat(h.style.top)] : null; }
    function layout() {
      if (root.getAttribute('data-layout') !== 'map') return;
      size();
      var small = compact();
      map.classList.toggle('compact', small);
      // mobile: sempre 5 colonne di progetti, anche sugli schermi più stretti
      if (small) map.style.setProperty('--nw', Math.min(96, Math.floor(map.clientWidth / 5) - 6) + 'px'); else map.style.removeProperty('--nw');
      var W = map.clientWidth, H = map.clientHeight, cx = W / 2, cy = H / 2;
      me.style.left = cx + 'px'; me.style.top = cy + 'px';
      if (small) {
        for (var tries = 0; tries < 6 && !slots(W, H, cx); tries++) { map.style.height = (H + 70) + 'px'; H = map.clientHeight; }
        H = map.clientHeight; cy = parseFloat(me.style.top); // il centro su mobile non è a metà: i rami partono da lì
      } else {
        var R1x = W * 0.26, R1y = H * 0.29;
        // prima tutti gli hub, poi i progetti (quelli con doppio percorso stanno tra i loro due hub)
        hubs.forEach(function (h) {
          var a = ANG[h.getAttribute('data-hub')] * Math.PI / 180;
          h.style.left = (cx + Math.cos(a) * R1x) + 'px'; h.style.top = (cy + Math.sin(a) * R1y) + 'px';
        });
        hubs.forEach(function (h) {
          var c = h.getAttribute('data-hub'), hp = hubPos(c);
          var kids = nodes.filter(function (n) { return n.getAttribute('data-cat') === c; });
          var spread = Math.min(160, 32 * kids.length), start = ANG[c] - spread / 2;
          kids.forEach(function (n, k) {
            var nx, ny, ex = also(n);
            if (ex.length) { var o = hubPos(ex[0]); nx = hp[0] + (o[0] - hp[0]) * 0.45; ny = hp[1] + (o[1] - hp[1]) * 0.45 - 40; }
            else {
              var aa = (start + (kids.length > 1 ? spread * k / (kids.length - 1) : 0)) * Math.PI / 180;
              var rd = (k % 2 ? 165 : 115) * Math.min(1.2, Math.max(.85, W / 1200));
              nx = hp[0] + Math.cos(aa) * rd * 1.4; ny = hp[1] + Math.sin(aa) * rd;
            }
            n.style.left = Math.min(W - 105, Math.max(105, nx)) + 'px'; n.style.top = Math.min(H - 28, Math.max(28, ny)) + 'px';
          });
        });
        relax(W, H);
      }
      var lines = '';
      hubs.forEach(function (h) {
        var c = h.getAttribute('data-hub'), hx = parseFloat(h.style.left), hy = parseFloat(h.style.top);
        lines += '<path class="l1" d="M' + cx + ' ' + cy + ' Q' + (cx + hx) / 2 + ' ' + cy + ' ' + hx + ' ' + hy + '"/>';
        nodes.filter(function (n) { return (n.getAttribute('data-cat') === c || also(n).indexOf(c) > -1) && !(small && n.getAttribute('data-cat') === 'giochi'); }).forEach(function (n) {
          lines += '<path class="l2' + (n.getAttribute('data-cat') !== c ? ' alt' : '') + '" data-p="' + n.getAttribute('data-p') + '" data-rel="' + (n.getAttribute('data-feat') || '') + '" d="M' + hx + ' ' + hy + ' L' + parseFloat(n.style.left) + ' ' + parseFloat(n.style.top) + '"/>';
        });
      });
      if (small && strip) {
        var g = hubPos('giochi'), st = parseFloat(strip.style.top) + strip.offsetHeight;
        lines += '<path class="l2" d="M' + g[0] + ' ' + g[1] + ' L' + g[0] + ' ' + st + '"/>';
      }
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      svg.innerHTML = lines;
      bar();
      if (window.__rainRefresh) window.__rainRefresh();
    }
    // mobile: griglia di caselle libere, ogni progetto va nella casella libera più vicina alla sua categoria
    // mobile e tablet: dall'alto progetti, riquadro Giochi, hub, centro, hub, progetti.
    // Ogni progetto va nella casella libera più vicina al suo punto di riferimento, dentro la zona della sua categoria.
    function slots(W, H, cx) {
      var vis = nodes.filter(function (n) { return n.getAttribute('data-cat') !== 'giochi'; }); // i giochi sono nel riquadro
      var mw = me.offsetWidth, mh = me.offsetHeight, nw = vis[0].offsetWidth + 4, nh = 0, hh = hubs[0].offsetHeight;
      vis.forEach(function (n) { nh = Math.max(nh, n.offsetHeight); }); nh += 4;
      var sh = strip ? strip.offsetHeight : 0, sw = strip ? strip.offsetWidth : 0;
      // in alto due file di progetti (Siti e App), sotto una fila più i lati del centro (Tool e Marketing)
      var y0 = 16, stripY = y0 + nh * 2 + 4 + sh / 2, hubTop = stripY + sh / 2 + 6 + hh / 2, cy = hubTop + hh / 2 + 12 + mh / 2, hubBot = cy + mh / 2 + 12 + hh / 2;
      var need = Math.ceil(hubBot + hh / 2 + 4 + nh + 10);
      if (H < need) { map.style.height = need + 'px'; H = need; }
      me.style.left = cx + 'px'; me.style.top = cy + 'px';
      var HP = { siti: [W * 0.17, hubTop], giochi: [W * 0.5, hubTop], app: [W * 0.83, hubTop], tool: [W * 0.25, hubBot], marketing: [W * 0.75, hubBot] };
      var row0 = y0 + nh / 2, rowB = hubBot + hh / 2 + 4 + nh / 2;
      var TG = { siti: [0, row0], app: [W, row0], tool: [0, rowB], marketing: [W, rowB] }; // le zone si riempiono dall'esterno
      var boxes = [{ x: cx, y: cy, w: mw + 6, h: mh + 6 }];
      hubs.forEach(function (h) {
        var c = HP[h.getAttribute('data-hub')]; h.style.left = c[0] + 'px'; h.style.top = c[1] + 'px';
        boxes.push({ x: c[0], y: c[1], w: h.offsetWidth + 6, h: h.offsetHeight + 6 });
      });
      if (strip) {
        strip.style.left = (HP.giochi[0] - sw / 2) + 'px'; strip.style.top = (stripY - sh / 2) + 'px';
        boxes.push({ x: HP.giochi[0], y: stripY, w: sw + 6, h: sh + 6 });
      }
      var cols = Math.max(1, Math.floor(W / nw)), rows = Math.floor((H - y0) / nh), ox = (W - cols * nw) / 2, cells = [];
      for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) {
        var x = ox + nw * (c + .5), y = y0 + nh * (r + .5), free = true;
        boxes.forEach(function (b) { if (Math.abs(x - b.x) < (nw + b.w) / 2 - 2 && Math.abs(y - b.y) < (nh + b.h) / 2 - 2) free = false; });
        if (!free) continue;
        cells.push({ x: x, y: y, own: y < hubTop ? 'top' : (Math.abs(x - cx) < 6 ? 'bot' : x < cx ? 'tool' : 'marketing') });
      }
      if (cells.length < vis.length) return false;
      function d2(x, y, p) { return Math.pow(x - p[0], 2) + Math.pow((y - p[1]) * 1.15, 2); }
      var groups = {}; vis.forEach(function (n) { (groups[n.getAttribute('data-cat')] = groups[n.getAttribute('data-cat')] || []).push(n); });
      // prima i progetti con doppio percorso, poi le categorie più numerose
      var dbl = vis.filter(function (n) { return also(n).length; });
      dbl.forEach(function (n) { var g = groups[n.getAttribute('data-cat')]; g.splice(g.indexOf(n), 1); });
      function place(n, cat, target, ok) {
        var best = -1, bd = 1e12;
        cells.forEach(function (cl, k) {
          if (cl.used) return;
          var d = d2(cl.x, cl.y, target) + (ok.indexOf(cl.own) > -1 ? 0 : 1e7);
          if (d < bd) { bd = d; best = k; }
        });
        if (best < 0) return;
        cells[best].used = true; n.style.left = cells[best].x + 'px'; n.style.top = cells[best].y + 'px';
      }
      var OK = { siti: ['top'], app: ['top'], giochi: ['top'], tool: ['tool', 'bot'], marketing: ['marketing', 'bot'] };
      dbl.forEach(function (n) { place(n, n.getAttribute('data-cat'), [W * 0.35, row0], OK[n.getAttribute('data-cat')]); });
      var order = Object.keys(groups).sort(function (a, b) { return groups[b].length - groups[a].length; }), left = true;
      while (left) {
        left = false;
        order.forEach(function (cat) {
          var n = groups[cat].shift(); if (!n) return; left = true;
          place(n, cat, TG[cat] || HP[cat], OK[cat] || [cat]);
        });
      }
      return true;
    }
    // allontana i nodi che si sovrappongono (anche a hub e centro), restando dentro la mappa
    function relax(W, H) {
      var gap = compact() ? 4 : 12;
      var fixed = hubs.concat([me]).map(function (h) { return { x: parseFloat(h.style.left), y: parseFloat(h.style.top), w: h.offsetWidth + gap, h: h.offsetHeight + gap }; });
      var b = nodes.map(function (n) { return { el: n, x: parseFloat(n.style.left), y: parseFloat(n.style.top), w: n.offsetWidth + gap, h: n.offsetHeight + gap }; });
      for (var it = 0; it < 400; it++) {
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
    // riquadro dei giochi (solo mobile e tablet): barra di scorrimento disegnata, così si vede anche dove il browser la nasconde
    var strip = $('.games-strip', map), gTrack = strip && $('.gs-track', strip), gThumb = strip && $('.gs-bar i', strip);
    var gBar = strip && $('.gs-bar', strip), dragging = false;
    function bar() {
      if (!gTrack) return;
      var vw = gTrack.clientWidth, tw = gTrack.scrollWidth || 1, bw = gBar.clientWidth, thw = Math.max(28, bw * vw / tw);
      gThumb.style.width = thw + 'px';
      gThumb.style.transform = 'translateX(' + (tw > vw ? gTrack.scrollLeft / (tw - vw) * (bw - thw) : 0) + 'px)';
      gTrack.classList.toggle('end', gTrack.scrollLeft + vw >= tw - 2); // in fondo: niente sfumatura a destra
    }
    function barTo(clientX) {
      var r = gBar.getBoundingClientRect(), thw = gThumb.offsetWidth;
      var f = Math.min(1, Math.max(0, (clientX - r.left - thw / 2) / Math.max(1, r.width - thw)));
      gTrack.scrollLeft = f * (gTrack.scrollWidth - gTrack.clientWidth);
    }
    if (gBar) {
      gBar.addEventListener('pointerdown', function (e) {
        dragging = true; gTrack.style.scrollSnapType = 'none'; gBar.setPointerCapture(e.pointerId); barTo(e.clientX); e.preventDefault();
      });
      gBar.addEventListener('pointermove', function (e) { if (dragging) barTo(e.clientX); });
      ['pointerup', 'pointercancel'].forEach(function (ev) {
        gBar.addEventListener(ev, function () {
          if (!dragging) return; dragging = false;
          // al rilascio si aggancia al gioco più vicino
          var w = gTrack.querySelector('.gs-item').offsetWidth + 3, k = Math.round(gTrack.scrollLeft / w);
          gTrack.style.scrollSnapType = ''; gTrack.scrollTo({ left: k * w, behavior: REDUCE ? 'auto' : 'smooth' });
        });
      });
    }
    if (gTrack) gTrack.addEventListener('scroll', bar, { passive: true });
    function hot(i) { $$('.l2', svg).forEach(function (l) { l.classList.toggle('hot', l.getAttribute('data-p') === String(i)); }); }
    function hide(fromPop) {
      if (!panel.classList.contains('show')) return;
      panel.classList.remove('show'); pauseVideo($('video', panel)); hot(-1); $$('.node, .gs-item').forEach(function (n) { n.classList.remove('on', 'armed'); });
      if (fromPop !== true) ovClosed('pv');
    }
    function onShow(n) {
      clearTimeout(hideT);
      var r = n.getBoundingClientRect();
      panel.classList.toggle('left', r.left + r.width / 2 > window.innerWidth / 2);
      panel.classList.add('show'); hot(n.getAttribute('data-p'));
      if (!HOVER) ovOpen('pv', hide);
    }
    bindItems(nodes, panel, onShow);
    if (strip) bindItems($$('.gs-item', strip), panel, onShow);
    if (HOVER) {
      nodes.forEach(function (n) { n.addEventListener('mouseleave', function () { hideT = setTimeout(hide, 450); }); });
      panel.addEventListener('mouseenter', function () { clearTimeout(hideT); });
      panel.addEventListener('mouseleave', function () { hideT = setTimeout(hide, 300); });
    }
    var x = $('.pv-x', panel); if (x) x.addEventListener('click', function () { hide(); });
    document.addEventListener('click', function (e) { if (panel.classList.contains('show') && !panel.contains(e.target) && !e.target.closest('.node, .gs-item')) hide(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
    var rT, lastW = window.innerWidth;
    window.addEventListener('resize', function () {
      // su mobile la barra dell'indirizzo cambia l'altezza mentre si scorre: ricalcola solo se cambia la larghezza
      if (compact() && window.innerWidth === lastW) return;
      lastW = window.innerWidth; clearTimeout(rT); rT = setTimeout(layout, 120);
    });
    return { layout: layout, hide: hide };
  })();

  /* ---------- terminale nell'hero (finché non ci sono news) ---------- */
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
  function pushNav(user) {
    var st = { view: root.getAttribute('data-view'), layout: root.getAttribute('data-layout') };
    if (user) history.pushState(st, ''); else history.replaceState(st, '');
  }
  function applyView(v, user, fromPop) {
    if (!/^[crt]$/.test(v)) return;
    root.setAttribute('data-view', v); store.set('mc-view', v);
    $$('.seg-btn[data-set-view]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set-view') === v ? 'true' : 'false'); });
    var feat = $('.chip[data-filter="feat"]'); if (feat) feat.hidden = (v === 't');
    filter(v === 't' ? 'all' : 'feat');
    var pre = { c: 'sito', r: 'lavoro', t: 'sito' }[v];
    var radio = $('input[name="motivo"][value="' + pre + '"]'); if (radio) radio.checked = true;
    if (user || fromPop) { if (root.getAttribute('data-layout') !== 'map') window.scrollTo(0, 0); typeTerm(); }
    if (user && !fromPop) pushNav(true);
  }
  function applyLayout(l, user, fromPop) {
    if (l !== 'map' && l !== 'page') return;
    root.setAttribute('data-layout', l); store.set('mc-layout', l);
    $$('[data-set-layout]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set-layout') === l ? 'true' : 'false'); });
    if (l === 'map') MapView.layout(); else { MapView.hide && MapView.hide(true); Slider.build(); }
    if (window.__rainRefresh) window.__rainRefresh();
    if (user || fromPop) window.scrollTo(0, 0);
    if (user && !fromPop) pushNav(true);
  }
  popHandlers.push(function (st) {
    if (st.layout && st.layout !== root.getAttribute('data-layout')) applyLayout(st.layout, false, true);
    if (st.view && st.view !== root.getAttribute('data-view')) applyView(st.view, false, true);
  });
  function closeGate() {
    root.removeAttribute('data-gate'); if (gate) gate.hidden = true;
    outside.forEach(function (el) { el.removeAttribute('inert'); });
  }
  $$('[data-set-view]').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.getAttribute('data-set-view'), wasGate = root.hasAttribute('data-gate');
      if (v === root.getAttribute('data-view') && !wasGate) return;
      applyView(v, !wasGate); closeGate();
      if (wasGate) pushNav(false);
      if (window.__closeSub) window.__closeSub();
    });
  });
  $$('[data-set-layout]').forEach(function (b) {
    b.addEventListener('click', function () {
      var l = b.getAttribute('data-set-layout');
      if (l !== root.getAttribute('data-layout')) applyLayout(l, true);
      if (window.__closeSub) window.__closeSub();
    });
  });
  // dalla mappa, i link alle sezioni della pagina riportano alla vista one page
  $$('.site-header a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function () { if (root.getAttribute('data-layout') === 'map') applyLayout('page', true); });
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
  if ($('.slider') || $('.map')) {
    applyView(root.getAttribute('data-view') || 't', false);
    applyLayout(root.getAttribute('data-layout') || 'page', false);
    pushNav(false);
    typeTerm();
  }
  if (gate && root.hasAttribute('data-gate')) {
    gate.hidden = false;
    outside.forEach(function (el) { el.setAttribute('inert', ''); });
    var first = $('.gate-btn', gate); if (first) first.focus();
    gate.addEventListener('keydown', function (e) { if (e.key === 'Escape') { applyView('t', false); closeGate(); } });
  }

  /* ---------- news e articoli (feed.json del sito news) ---------- */
  var newsP = null;
  function loadNews(lang) {
    // le news arrivano dal sito news.martinocicerani.com (GitHub Pages); se non risponde, restano le righe del terminale
    if (!newsP) newsP = fetch('https://news.martinocicerani.com/feed.json', { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; });
    return newsP.then(function (items) {
      return (items || []).filter(function (a) { return a && a.title && (!a.lang || a.lang === lang); })
        .sort(function (a, b) { return (b.date || '').localeCompare(a.date || ''); });
    });
  }
  function fmtDate(d, lang) {
    if (!d) return '';
    var x = new Date(d); if (isNaN(x)) return '';
    return x.toLocaleDateString(lang === 'en' ? 'en-GB' : 'it-IT', { day: '2-digit', month: '2-digit' });
  }
  function link(a, text) {
    var el = document.createElement(a.url ? 'a' : 'span');
    if (a.url) { el.href = a.url; el.target = '_blank'; el.rel = 'noopener'; }
    el.textContent = text; return el;
  }
  // riquadro NEWS nell'hero: se c'è almeno una news sostituisce le righe del terminale
  (function () {
    var list = $('.news-list'); if (!list) return;
    var lang = list.getAttribute('data-lang');
    loadNews(lang).then(function (items) {
      if (!items.length) return;
      items.slice(0, 7).forEach(function (a) {
        var li = document.createElement('li'), l = link(a, '');
        var t = document.createElement('time'); t.dateTime = a.date || ''; t.textContent = fmtDate(a.date, lang);
        var s = document.createElement('span'); s.textContent = a.title;
        l.append(t, s); li.appendChild(l); list.appendChild(li);
      });
      list.hidden = false;
      var idle = $('.news-idle'); if (idle) idle.hidden = true;
      clearTimeout(termT);
    });
  })();
  // sezione articoli in home
  (function () {
    var box = $('.articles'); if (!box) return;
    var lang = box.getAttribute('data-lang');
    loadNews(lang).then(function (items) {
      items = items.slice(0, 6);
      if (!items.length) { var p = document.createElement('p'); p.className = 'empty'; p.textContent = box.getAttribute('data-empty'); box.appendChild(p); return; }
      items.forEach(function (a) {
        var art = document.createElement('article'); art.className = 'article';
        var t = document.createElement('time'); t.dateTime = a.date || ''; t.textContent = a.date ? new Date(a.date).toLocaleDateString(lang === 'en' ? 'en-GB' : 'it-IT') : '';
        var h = document.createElement('h3'); h.appendChild(link(a, a.title));
        var p = document.createElement('p'); p.textContent = a.summary || '';
        art.append(t, h, p); box.appendChild(art);
      });
    });
  })();
  // pagina /news/: elenco completo, dalla più recente
  (function () {
    var box = $('.news-all'); if (!box) return;
    var lang = box.getAttribute('data-lang');
    loadNews(lang).then(function (items) {
      if (!items.length) { var e = document.createElement('li'); e.className = 'empty'; e.textContent = box.getAttribute('data-empty'); box.appendChild(e); return; }
      items.forEach(function (a) {
        var li = document.createElement('li'); li.className = 'news-item';
        var t = document.createElement('time'); t.dateTime = a.date || ''; t.textContent = a.date ? new Date(a.date).toLocaleDateString(lang === 'en' ? 'en-GB' : 'it-IT') : '';
        var h = document.createElement('h2'); h.appendChild(link(a, a.title));
        li.append(t, h);
        if (a.summary) { var p = document.createElement('p'); p.textContent = a.summary; li.appendChild(p); }
        if (a.url) { var r = link(a, box.getAttribute('data-read') + ' →'); r.className = 'news-read'; li.appendChild(r); }
        box.appendChild(li);
      });
    });
  })();
})();

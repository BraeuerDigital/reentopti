/* ReEntOpti – schlanke Interaktionen ohne Abhängigkeiten:
   mobiles Menü, Raum-Geschichte (3D-Zimmer leert sich beim Scrollen), geneigter Beleg,
   dezente Einblendung, Vorher/Nachher-Regler, Bildergalerie. */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var raf = window.requestAnimationFrame || function (f) { return setTimeout(f, 16); };

  /* ---------- Kopfzeile: Schatten nach dem ersten Scrollen ---------- */
  var onScrollFns = [];
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    raf(function () { ticking = false; onScrollFns.forEach(function (f) { f(); }); });
  }, { passive: true });
  window.addEventListener('resize', function () { onScrollFns.forEach(function (f) { f(); }); });
  onScrollFns.push(function () { document.body.classList.toggle('scrolled', window.scrollY > 8); });

  /* ---------- Mobiles Menü: Akkordeon, Hintergrund steht still, Fokus zurück zum Knopf ---------- */
  var menuBtn = $('.menu-btn');
  var menu = $('#mobile-menu');
  var lockY = 0;
  var toggles = menu ? $$('.mm-toggle', menu) : [];
  function setGroup(btn, open) {
    var panel = document.getElementById(btn.getAttribute('aria-controls'));
    btn.setAttribute('aria-expanded', String(open));
    if (!panel) return;
    if (open) panel.classList.add('is-open');
    else if (reduce) panel.classList.remove('is-open');
    else setTimeout(function () { if (btn.getAttribute('aria-expanded') === 'false') panel.classList.remove('is-open'); }, 330);
  }
  function setMenu(open, keepFocus) {
    var body = document.body;
    if (open === body.classList.contains('menu-open')) return;
    if (open) {
      lockY = window.scrollY;
      body.style.position = 'fixed'; body.style.top = -lockY + 'px'; body.style.left = '0'; body.style.right = '0';
      toggles.forEach(function (t) { setGroup(t, false); });
    }
    body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    $('.menu-btn-label', menuBtn).textContent = open ? 'Schließen' : 'Menü';
    $$('main, .site-footer, .callfab').forEach(function (el) { el.inert = open; });
    if (open) {
      menu.scrollTop = 0;
      var first = $('a, button', menu); if (first) first.focus({ preventScroll: true });
    } else {
      body.style.position = ''; body.style.top = ''; body.style.left = ''; body.style.right = '';
      window.scrollTo(0, lockY);
      if (!keepFocus) menuBtn.focus({ preventScroll: true });
    }
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function () { setMenu(!document.body.classList.contains('menu-open')); });
    toggles.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var open = btn.getAttribute('aria-expanded') !== 'true';
        toggles.forEach(function (t) { if (t !== btn) setGroup(t, false); });
        setGroup(btn, open);
      });
    });
    $$('a', menu).forEach(function (a) {
      a.addEventListener('click', function () {
        var same = a.getAttribute('href').charAt(0) === '#';
        setMenu(false, !same);
      });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('menu-open')) setMenu(false);
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 980 && document.body.classList.contains('menu-open')) setMenu(false, true);
    });
  }

  /* ---------- Film-Hero: voll → halb → leer ----------
     Desktop: der Abschnitt bleibt stehen, während man ganz normal weiterscrollt (kein Scroll-Kapern).
     Mobil: der Fortschritt folgt der Position des Bildes. Texte und Knöpfe stehen immer sofort vollständig da. */
  var film = $('.cine');
  if (film) {
    var media = $('.cine-media', film);
    var steps = $$('.story-steps li', film);
    var desk = window.matchMedia('(min-width: 981px)');
    var still = window.matchMedia('(prefers-reduced-motion: reduce)');
    film.classList.add('is-film');
    var later = function () {
      $$('img[data-srcset]', film).forEach(function (im) { im.sizes = im.getAttribute('data-sizes'); im.srcset = im.getAttribute('data-srcset'); im.src = im.getAttribute('data-src'); im.removeAttribute('data-srcset'); });
    };
    if (document.readyState === 'complete') setTimeout(later, 300); else window.addEventListener('load', function () { setTimeout(later, 300); });
    var ease = function (t) { t = Math.min(1, Math.max(0, t)); return t * t * (3 - 2 * t); };
    var bump = function (t) { t = Math.min(1, Math.max(0, t)); return Math.sin(t * Math.PI); };
    var last = -1;
    var update = function () {
      var p, vh = window.innerHeight;
      if (desk.matches) {
        var r = film.getBoundingClientRect();
        var pin = film.querySelector('.cine-pin'), top0 = parseFloat(getComputedStyle(pin).top) || 0;
        p = (top0 - r.top) / Math.max(1, film.offsetHeight - pin.offsetHeight);
      } else {
        var m = media.getBoundingClientRect();
        var fr = media.parentNode, tr = fr.parentNode.getBoundingClientRect(), t0 = parseFloat(getComputedStyle(fr).top) || 0;
        p = (t0 - tr.top) / Math.max(1, tr.height - fr.offsetHeight);
      }
      p = Math.min(1, Math.max(0, p));
      // Übergänge: voll→halb zwischen 18 und 46 %, halb→leer zwischen 58 und 88 %
      var t1 = (p - 0.18) / 0.28, t2 = (p - 0.58) / 0.30;
      film.style.setProperty('--p', still.matches ? '0' : p.toFixed(4));
      var r1 = ease(t1) * 175, r2 = ease(t2) * 175;
      film.style.setProperty('--r1', r1.toFixed(2) + '%');
      film.style.setProperty('--r1a', Math.max(0, r1 - 24).toFixed(2) + '%');
      film.style.setProperty('--o1', r1 > 0.5 ? '1' : '0');
      film.style.setProperty('--r2', r2.toFixed(2) + '%');
      film.style.setProperty('--r2a', Math.max(0, r2 - 24).toFixed(2) + '%');
      film.style.setProperty('--o2', r2 > 0.5 ? '1' : '0');
      film.style.setProperty('--glow', (Math.max(bump(t1) * 0.42, bump(t2) * 0.5) + p * 0.08).toFixed(3));
      var st = p < 0.16 ? 0 : p < 0.42 ? 1 : p < 0.7 ? 2 : 3;
      if (st !== last) {
        last = st;
        steps.forEach(function (li) {
          var i = Array.prototype.indexOf.call(li.parentNode.children, li);
          li.classList.toggle('on', i === st);
          if (i === st) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
        });
      }
    };
    onScrollFns.push(update);
    window.addEventListener('resize', update);
    update();
  }

  /* ---------- Beleg: richtet sich beim Hineinscrollen auf ---------- */
  var receipts = $$('.receipt-stage .receipt');
  if (receipts.length && !reduce) {
    onScrollFns.push(function () {
      var vh = window.innerHeight;
      receipts.forEach(function (el) {
        var r = el.getBoundingClientRect();
        var c = (r.top + r.height / 2) / vh;          // 1 = unten, 0.5 = Mitte
        var t = Math.min(1, Math.max(0, (c - 0.45) / 0.5));
        el.style.setProperty('--tilt', t.toFixed(3));
      });
    });
  } else {
    receipts.forEach(function (el) { el.style.setProperty('--tilt', '0'); });
  }

  /* ---------- Dezente Einblendung beim Scrollen ----------
     Nur Elemente unterhalb des sichtbaren Bereichs, nur ohne „Bewegung reduzieren“. */
  var RV = 'main .sec-head, main .sec h2, main .sec-tight h2, main .lead, main .svc li, main .sit li, main .values li, main .flow li, main .refs li, main .inventory li, main .gallery li, main .photo, main .print, main .compare, main .faq details, main .contact-card, main .checks li, main .actions, main .reach-mark, main .notice, main .tags li, main .fund-tags li, main .invite h2';
  if (!reduce && 'IntersectionObserver' in window) {
    var vh = window.innerHeight, marked = [];
    $$(RV).forEach(function (el) {
      if (el.closest('.cine, .page-head, .rv, .print .photo') || el.classList.contains('sr-only')) return;
      if (el.matches('.print .photo')) return;
      if (el.getBoundingClientRect().top < vh * 0.92) return;
      el.classList.add('rv');
      if (el.matches('li, .faq details')) {
        var i = Array.prototype.indexOf.call(el.parentElement.children, el);
        el.style.setProperty('--d', Math.min(i, 6) * 0.07 + 's');
      }
      marked.push(el);
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
    marked.forEach(function (el) { io.observe(el); });
  }
  /* Kompass auch dann einpendeln lassen, wenn er schon sichtbar ist */
  $$('.reach-mark').forEach(function (el) { if (!el.classList.contains('rv')) el.classList.add('in'); });

  /* ---------- Vorher / Nachher (Bedienung per Maus, Touch und Pfeiltasten) ---------- */
  $$('.ba').forEach(function (ba) {
    var input = $('input[type="range"]', ba);
    if (!input) return;
    var set = function () { ba.style.setProperty('--pos', input.value + '%'); };
    input.addEventListener('input', set);
    set();
  });

  /* ---------- Galerie mit Großansicht ---------- */
  var lb = $('#lightbox');
  var triggers = $$('[data-full]');
  if (lb && typeof lb.showModal === 'function' && triggers.length) {
    var lbImg = $('.lb-stage img', lb), lbCount = $('.lb-count', lb);
    var cur = 0, lastFocus = null;
    var show = function (i) {
      cur = (i + triggers.length) % triggers.length;
      var b = triggers[cur], im = $('img', b);
      lbImg.src = b.getAttribute('data-full');
      lbImg.alt = im ? im.alt : '';
      lbCount.textContent = 'Bild ' + (cur + 1) + ' von ' + triggers.length;
    };
    triggers.forEach(function (b, i) {
      b.addEventListener('click', function () { lastFocus = b; show(i); lb.showModal(); });
    });
    $('.lb-close', lb).addEventListener('click', function () { lb.close(); });
    $('.lb-prev', lb).addEventListener('click', function () { show(cur - 1); });
    $('.lb-next', lb).addEventListener('click', function () { show(cur + 1); });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
    });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lb-stage')) lb.close(); });
    lb.addEventListener('close', function () { if (lastFocus) lastFocus.focus(); });
    var sx = null;
    lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      if (sx === null) return;
      var dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
      sx = null;
    });
  }
})();

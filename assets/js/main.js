/* ReEntOpti – schlanke Interaktionen ohne Abhängigkeiten:
   mobiles Menü, dezente Einblendung, Vorher/Nachher-Regler, Bildergalerie (ohne sichtbare Bildbeschreibungen). */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Mobiles Menü ---------- */
  var menuBtn = $('.menu-btn');
  var menu = $('#mobile-menu');
  function setMenu(open) {
    document.body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    $('.menu-btn-label', menuBtn).textContent = open ? 'Schließen' : 'Menü';
    document.documentElement.style.overflow = open ? 'hidden' : '';
    $$('main, .site-footer, .callfab, .topbar').forEach(function (el) { el.inert = open; });
    if (open) { var first = $('a', menu); if (first) first.focus({ preventScroll: true }); }
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function () { setMenu(!document.body.classList.contains('menu-open')); });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('menu-open')) { setMenu(false); menuBtn.focus(); }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 1060 && document.body.classList.contains('menu-open')) setMenu(false);
    });
  }

  /* ---------- Dezente Einblendung beim Scrollen ----------
     Nur Elemente unterhalb des sichtbaren Bereichs, nur ohne „Bewegung reduzieren“. */
  var RV = 'main .sec-head, main .sec h2, main .sec-tight h2, main .lead, main .svc-list li, main .values li, main .flow li, main .refs li, main .inventory li, main .gallery li, main .photo, main .compare, main .receipt, main .path, main .faq details, main .contact-card, main .checks li, main .actions, main .reach-mark, main .notice, main .tags li';
  if (!reduce && 'IntersectionObserver' in window) {
    var vh = window.innerHeight, marked = [];
    $$(RV).forEach(function (el) {
      if (el.closest('.hero, .page-head, .rv') || el.classList.contains('sr-only')) return;
      if (el.getBoundingClientRect().top < vh * .92) return;
      el.classList.add('rv');
      if (el.matches('li, .path, .faq details')) {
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

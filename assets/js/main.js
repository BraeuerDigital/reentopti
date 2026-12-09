/* ReEntOpti – schlanke Interaktionen ohne Abhängigkeiten:
   mobiles Menü, dezente Einblendung, Vorher/Nachher-Regler, Bildergalerie. */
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
    $$('main, .site-footer, .actionbar, .topbar').forEach(function (el) { el.inert = open; });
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

  /* ---------- Dezente Einblendung beim Scrollen ---------- */
  var rv = $$('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
    rv.forEach(function (el) { io.observe(el); });
  } else {
    rv.forEach(function (el) { el.classList.add('in'); });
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
    var lbImg = $('.lb-stage img', lb), lbCap = $('.lb-cap', lb), lbCount = $('.lb-count', lb);
    var cur = 0, lastFocus = null;
    var show = function (i) {
      cur = (i + triggers.length) % triggers.length;
      var b = triggers[cur], im = $('img', b);
      lbImg.src = b.getAttribute('data-full');
      lbImg.alt = im ? im.alt : '';
      lbCap.textContent = b.getAttribute('data-caption') || (im ? im.alt : '');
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

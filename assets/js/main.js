/* ReEntOpti – schlanke Interaktionen ohne Abhängigkeiten:
   mobiles Menü, Bewegung (Einblendung, Tiefe, anhaltbar), Vorher/Nachher-Regler, Bildergalerie. */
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

  /* ---------- Bewegung: Einblendungen, Tiefe beim Scrollen, Licht im Raum ----------
     Nur wenn das System keine reduzierte Bewegung wünscht. Über den Knopf im
     Einstieg lässt sich alles anhalten (WCAG 2.2.2). */
  var root = document.documentElement;
  var motionOn = function () { return !reduce && !root.classList.contains('motion-off'); };

  var toggle = $('.motion-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var off = !root.classList.contains('motion-off');
      root.classList.toggle('motion-off', off);
      toggle.setAttribute('aria-pressed', String(off));
      $('.mt-label', toggle).textContent = off ? 'Bewegung fortsetzen' : 'Bewegung anhalten';
      if (off) { $$('.rv').forEach(function (el) { el.classList.add('in'); }); resetDepth(); }
    });
  }

  /* Einblenden: nur Elemente unterhalb des sichtbaren Bereichs, damit nichts „aufblitzt“. */
  var RV = 'main .sec-head, main .sec h2, main .sec-tight h2, main .lead, main .svc-list li, main .values li, main .flow li, main .refs li, main .inventory li, main .gallery li, main .photo, main .frame, main .compare, main .receipt, main .path, main .faq details, main .contact-card, main .checks li, main .actions, main .reach-mark, main .notice, main .tags li, main .two-col > *, main .brick-wall';
  if (!reduce && 'IntersectionObserver' in window) {
    var vh = window.innerHeight;
    var marked = [];
    $$(RV).forEach(function (el) {
      if (el.closest('.room') || el.closest('.rv') || el.closest('.lightbox') || el.classList.contains('sr-only')) return;
      if (el.getBoundingClientRect().top < vh * .92) return;
      el.classList.add('rv');
      if (el.matches('.photo, .compare')) el.classList.add('rv-img');
      var sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      if (el.matches('li, .path, .faq details, .two-col > *')) el.style.setProperty('--d', Math.min(sib, 6) * 0.08 + 's');
      marked.push(el);
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    marked.forEach(function (el) { io.observe(el); });
  }

  /* Tiefe: Rahmen und Schatten bewegen sich beim Scrollen und mit der Maus leicht unterschiedlich. */
  var depthEls = $$('.room-props .frame, .room-leaves, .frame.hang, .brick-wall .frame');
  var depth = function (el) {
    if (el.classList.contains('room-leaves')) return -0.06;
    if (el.classList.contains('p3')) return 0.11;
    if (el.classList.contains('p2')) return 0.07;
    if (el.classList.contains('p1')) return 0.04;
    return 0.05;
  };
  var mx = 0, my = 0, ticking = false;
  function resetDepth() { depthEls.forEach(function (el) { el.style.removeProperty('--tx'); el.style.removeProperty('--ty'); }); }
  function frameDepth() {
    ticking = false;
    var vhh = window.innerHeight;
    depthEls.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vhh + 200) return;
      var d = depth(el);
      var center = r.top + r.height / 2 - vhh / 2;
      var ty = Math.max(-36, Math.min(36, -center * d * 0.6));
      var tx = el.closest('.hero') ? mx * d * 140 : 0;
      ty += el.closest('.hero') ? my * d * 60 : 0;
      if (el.classList.contains('room-leaves')) { el.style.translate = (tx).toFixed(1) + 'px ' + (ty).toFixed(1) + 'px'; return; }
      el.style.setProperty('--tx', tx.toFixed(1) + 'px');
      el.style.setProperty('--ty', ty.toFixed(1) + 'px');
    });
  }
  var request = function () { if (!ticking && motionOn() && window.innerWidth > 760) { ticking = true; requestAnimationFrame(frameDepth); } };
  if (!reduce && depthEls.length) {
    window.addEventListener('scroll', request, { passive: true });
    window.addEventListener('resize', request);
    var hero = $('.hero');
    if (hero && window.matchMedia('(pointer: fine)').matches) {
      hero.addEventListener('pointermove', function (e) {
        mx = e.clientX / window.innerWidth - 0.5; my = e.clientY / window.innerHeight - 0.5; request();
      });
      hero.addEventListener('pointerleave', function () { mx = 0; my = 0; request(); });
    }
    request();
  }

  /* Kopfbereich bekommt beim Scrollen etwas mehr Schatten */
  var onScroll = function () { document.body.classList.toggle('scrolled', window.scrollY > 12); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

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

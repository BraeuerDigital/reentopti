/* ReEntOpti – Interaktionen */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- Hero-Einblendung ---------- */
  var hero = $('.hero') || $('.page-hero');
  requestAnimationFrame(function () { requestAnimationFrame(function () { $$('.hero, .page-hero').forEach(function (h) { h.classList.add('ready'); }); }); });

  /* ---------- Header & Aktionsleiste ---------- */
  var header = $('.site-header');
  var actionbar = $('.actionbar');
  var lastY = window.scrollY;
  function onScroll() {
    var y = window.scrollY;
    header.classList.toggle('is-solid', y > 24);
    var menuOpen = document.body.classList.contains('menu-open');
    if (!menuOpen) header.classList.toggle('is-hidden', y > 700 && y > lastY + 4);
    if (y < lastY - 4) header.classList.remove('is-hidden');
    if (actionbar) {
      var heroH = hero ? hero.offsetHeight : 600;
      var nearContact = false;
      var contact = $('#kontakt');
      if (contact) { var r = contact.getBoundingClientRect(); nearContact = r.top < window.innerHeight * 0.6 && r.bottom > 0; }
      actionbar.classList.toggle('on', y > heroH * 0.7 && !nearContact);
    }
    lastY = y;
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- Mobiles Menü ---------- */
  var menuBtn = $('.menu-btn');
  var menu = $('#mobile-menu');
  function setMenu(open) {
    document.body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Menü schließen' : 'Menü öffnen');
    document.documentElement.style.overflow = open ? 'hidden' : '';
    var main = $('#main');
    if (main) main.inert = open;
    if (open) { header.classList.remove('is-hidden'); var first = $('a', menu); first && first.focus({ preventScroll: true }); }
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function () { setMenu(!document.body.classList.contains('menu-open')); });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('menu-open')) { setMenu(false); menuBtn.focus(); }
    });
    window.addEventListener('resize', function () { if (window.innerWidth > 1080 && document.body.classList.contains('menu-open')) setMenu(false); });
  }

  /* ---------- Reveal beim Scrollen ---------- */
  var revealEls = $$('.rv, .about-media');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- Aktiver Navigationspunkt ---------- */
  var navLinks = $$('.nav a');
  if ('IntersectionObserver' in window && navLinks.length) {
    var map = {};
    navLinks.forEach(function (a) { var h = a.getAttribute('href'); if (h.charAt(0) === '#') map[h.slice(1)] = a; });
    var navIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var a = map[en.target.id];
        if (!a) return;
        if (en.isIntersecting) { navLinks.forEach(function (l) { l.removeAttribute('aria-current'); }); a.setAttribute('aria-current', 'true'); }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); s && navIO.observe(s); });
  }

  /* ---------- Leistungs-Index: Bildvorschau am Cursor ---------- */
  var rows = $$('.svc-row[data-img]');
  var preview = $('.svc-preview');
  if (preview && rows.length && finePointer && !reduce) {
    var imgs = {};
    var px = 0, py = 0, tx = 0, ty = 0, active = false, rafP = 0;
    var follow = function () {
      px += (tx - px) * 0.16; py += (ty - py) * 0.16;
      preview.style.left = px + 'px'; preview.style.top = py + 'px';
      if (active || Math.abs(tx - px) > 0.5) rafP = requestAnimationFrame(follow);
    };
    rows.forEach(function (row) {
      var key = row.getAttribute('data-img');
      row.addEventListener('mouseenter', function (e) {
        if (!imgs[key]) {
          var im = new Image(); im.alt = ''; im.decoding = 'async'; im.src = 'assets/img/' + key + '-sm.webp';
          preview.appendChild(im); imgs[key] = im;
        }
        Object.keys(imgs).forEach(function (k) { imgs[k].classList.toggle('on', k === key); });
        tx = px = e.clientX + 190; ty = py = e.clientY;
        active = true; preview.classList.add('on');
        cancelAnimationFrame(rafP); follow();
      });
      row.addEventListener('mousemove', function (e) { tx = e.clientX + 190; ty = e.clientY; });
      row.addEventListener('mouseleave', function () { active = false; preview.classList.remove('on'); });
    });
  }

  /* ---------- Leistungs-Karten: leichte 3D-Neigung ---------- */
  if (finePointer && !reduce) {
    $$('.tilt').forEach(function (el) {
      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        el.style.setProperty('--ry', (x * 7).toFixed(2) + 'deg');
        el.style.setProperty('--rx', (y * -7).toFixed(2) + 'deg');
      });
      el.addEventListener('mouseleave', function () { el.style.setProperty('--ry', '0deg'); el.style.setProperty('--rx', '0deg'); });
    });
  }

  /* ---------- Themen-Vorauswahl im Formular (?thema=…) ---------- */
  (function () {
    var form = $('#anfrage');
    if (!form) return;
    var t = null;
    try { t = new URLSearchParams(location.search).get('thema'); } catch (e) {}
    if (!t) return;
    var r = $$('input[name="topic"]', form).filter(function (i) { return i.value === t; })[0];
    if (r) r.checked = true;
  })();

  /* ---------- Vorher / Nachher ---------- */
  $$('.ba').forEach(function (ba) {
    var input = $('input[type="range"]', ba);
    function set(v) { ba.style.setProperty('--pos', v + '%'); }
    input.addEventListener('input', function () { set(input.value); });
    input.addEventListener('pointerdown', function () { ba.classList.add('drag'); });
    window.addEventListener('pointerup', function () { ba.classList.remove('drag'); });
    set(input.value);
    if (!reduce && 'IntersectionObserver' in window) {
      var o = new IntersectionObserver(function (en) {
        if (!en[0].isIntersecting) return;
        o.disconnect();
        var t0 = null, from = 88, to = 50;
        set(from);
        function step(t) {
          if (t0 === null) t0 = t;
          var k = Math.min(1, (t - t0) / 1400);
          var e = 1 - Math.pow(1 - k, 3);
          var v = from + (to - from) * e;
          set(v.toFixed(2)); input.value = Math.round(v);
          if (k < 1) requestAnimationFrame(step);
        }
        setTimeout(function () { requestAnimationFrame(step); }, 300);
      }, { threshold: 0.5 });
      o.observe(ba);
    }
  });

  /* ---------- Scroll-gebundene Effekte: Schritte, Parallax ---------- */
  var steps = $('#steps');
  var stepItems = steps ? $$('li', steps) : [];
  var parallax = reduce ? [] : $$('[data-parallax]');
  var ticking = false;
  function scrollFx() {
    ticking = false;
    var vh = window.innerHeight;
    if (steps) {
      var r = steps.getBoundingClientRect();
      var p = Math.min(1, Math.max(0, (vh * 0.75 - r.top) / (r.height + vh * 0.25)));
      steps.style.setProperty('--progress', p.toFixed(3));
      stepItems.forEach(function (li, i) { li.classList.toggle('done', p >= (i + 0.2) / stepItems.length); });
    }
    parallax.forEach(function (el) {
      var box = el.parentElement.getBoundingClientRect();
      if (box.bottom < 0 || box.top > vh) return;
      var k = parseFloat(el.getAttribute('data-parallax')) || 0.1;
      var c = (box.top + box.height / 2 - vh / 2) / vh;
      el.style.transform = 'translate3d(0,' + (-8 + c * k * -100).toFixed(2) + '%,0)';
    });
  }
  function reqFx() { if (!ticking) { ticking = true; requestAnimationFrame(scrollFx); } }
  window.addEventListener('scroll', reqFx, { passive: true });
  window.addEventListener('resize', reqFx);
  scrollFx();

  /* ---------- Zähler ---------- */
  $$('[data-count]').forEach(function (el) {
    if (reduce || !('IntersectionObserver' in window)) return;
    var end = parseInt(el.getAttribute('data-count'), 10);
    var fmt = function (n) { return n.toLocaleString('de-DE'); };
    var o = new IntersectionObserver(function (en) {
      if (!en[0].isIntersecting) return;
      o.disconnect();
      var t0 = null;
      function step(t) {
        if (t0 === null) t0 = t;
        var k = Math.min(1, (t - t0) / 1600);
        el.textContent = fmt(Math.round(end * (1 - Math.pow(1 - k, 4))));
        if (k < 1) requestAnimationFrame(step);
      }
      el.textContent = '0';
      requestAnimationFrame(step);
    }, { threshold: 0.6 });
    o.observe(el);
  });

  /* ---------- Galerie: Filter, Tilt, Lightbox ---------- */
  var gallery = $('#gallery');
  if (gallery) {
    var items = $$('.g-item', gallery);
    $$('.filters button').forEach(function (b) {
      b.addEventListener('click', function () {
        var f = b.getAttribute('data-filter');
        $$('.filters button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        items.forEach(function (it) { it.classList.toggle('is-out', f !== 'alle' && it.getAttribute('data-cat') !== f); });
        gallery.classList.toggle('filtered', f !== 'alle');
      });
    });

    if (finePointer && !reduce) {
      items.forEach(function (it) {
        var btn = $('button', it);
        btn.addEventListener('mousemove', function (e) {
          var r = btn.getBoundingClientRect();
          var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
          btn.style.setProperty('--ry', (x * 6).toFixed(2) + 'deg');
          btn.style.setProperty('--rx', (y * -6).toFixed(2) + 'deg');
        });
        btn.addEventListener('mouseleave', function () { btn.style.setProperty('--ry', '0deg'); btn.style.setProperty('--rx', '0deg'); });
      });
    }

    var lb = $('#lightbox');
    if (lb && typeof lb.showModal === 'function') {
      var lbImg = $('.lb-stage img', lb), lbCap = $('.lb-cap', lb), lbCount = $('.lb-count', lb);
      var cur = 0, lastFocus = null;
      function visibleItems() { return items.filter(function (i) { return !i.classList.contains('is-out'); }); }
      function show(idx) {
        var list = visibleItems();
        cur = (idx + list.length) % list.length;
        var b = $('button', list[cur]), im = $('img', b);
        lbImg.src = b.getAttribute('data-full');
        lbImg.alt = im.alt;
        lbCap.textContent = im.alt;
        lbCount.textContent = (cur + 1) + ' / ' + list.length;
      }
      items.forEach(function (it) {
        $('button', it).addEventListener('click', function () {
          lastFocus = this;
          show(visibleItems().indexOf(it));
          lb.showModal();
        });
      });
      $('.lb-close', lb).addEventListener('click', function () { lb.close(); });
      $('.lb-prev', lb).addEventListener('click', function () { show(cur - 1); });
      $('.lb-next', lb).addEventListener('click', function () { show(cur + 1); });
      lb.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowLeft') show(cur - 1);
        if (e.key === 'ArrowRight') show(cur + 1);
      });
      lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lb-stage')) lb.close(); });
      lb.addEventListener('close', function () { lastFocus && lastFocus.focus(); });
      var sx = null;
      lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
      lb.addEventListener('touchend', function (e) {
        if (sx === null) return;
        var dx = e.changedTouches[0].clientX - sx;
        if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
        sx = null;
      });
    }
  }

  /* ---------- Anfrageformular (mailto, ohne Drittanbieter) ---------- */
  var form = $('#anfrage');
  if (form) {
    var status = $('.form-status', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.elements.name, phone = form.elements.phone, mail = form.elements.email;
      var bad = [];
      [name, phone].forEach(function (f) { var ok = f.value.trim().length > 1; f.setAttribute('aria-invalid', String(!ok)); if (!ok) bad.push(f); });
      if (mail.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail.value.trim())) { mail.setAttribute('aria-invalid', 'true'); bad.push(mail); } else mail.removeAttribute('aria-invalid');
      if (bad.length) {
        status.className = 'form-status on err';
        status.textContent = bad[0] === mail
          ? 'Bitte prüfen Sie Ihre E-Mail-Adresse.'
          : 'Bitte füllen Sie die markierten Pflichtfelder aus (Name und Telefon).';
        bad[0].focus();
        return;
      }
      var topic = (form.querySelector('input[name="topic"]:checked') || {}).value || 'Anfrage';
      var body = [
        'Anliegen: ' + topic,
        'Name: ' + name.value.trim(),
        'Telefon: ' + phone.value.trim(),
        mail.value.trim() ? 'E-Mail: ' + mail.value.trim() : '',
        form.elements.place.value.trim() ? 'Ort des Objekts: ' + form.elements.place.value.trim() : '',
        '',
        form.elements.message.value.trim()
      ].filter(function (l, i, a) { return l !== '' || (i > 0 && a[i - 1] !== ''); }).join('\n');
      var href = 'mailto:reentopti@web.de?subject=' + encodeURIComponent('Anfrage über die Website: ' + topic) + '&body=' + encodeURIComponent(body);
      status.className = 'form-status on';
      status.innerHTML = 'Ihr E-Mail-Programm öffnet sich mit der vorbereiteten Nachricht – bitte dort nur noch auf „Senden“ klicken. Falls sich nichts öffnet, schreiben Sie direkt an <a href="mailto:reentopti@web.de">reentopti@web.de</a> oder rufen Sie an: <a href="tel:+4975815371070">07581 537 10 70</a>.';
      window.location.href = href;
    });
    $$('input, textarea', form).forEach(function (f) { f.addEventListener('input', function () { f.removeAttribute('aria-invalid'); }); });
  }

  /* ---------- Jahr ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

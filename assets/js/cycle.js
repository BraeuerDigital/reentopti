/* ReEntOpti – "Kreislauf": 3D-Partikelring im Hero (Canvas 2D, ohne Abhängigkeiten).
   Granulat-Partikel fließen auf einem Torus im Kreis – Sinnbild für Recycling.
   Respektiert prefers-reduced-motion, pausiert außerhalb des Viewports. */
(function () {
  'use strict';
  var canvas = document.querySelector('.hero-canvas');
  if (!canvas || !canvas.getContext) return;
  var hero = canvas.closest('.hero');
  var labels = Array.prototype.slice.call(document.querySelectorAll('.hero-orbit span'));
  var ctx = canvas.getContext('2d', { alpha: true });
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  var W = 0, H = 0, DPR = 1, cx = 0, cy = 0, Rpx = 0, mobile = false;
  var parts = [];
  var TAU = Math.PI * 2;
  var palette = [
    [47, 194, 91],   // Grün hell
    [22, 151, 58],   // Logo-Grün
    [241, 240, 235], // Weiß
    [120, 130, 126]  // Anthrazit-Grau
  ];
  var LEVELS = 12;
  var styles = palette.map(function (c) {
    var arr = [];
    for (var i = 0; i <= LEVELS; i++) arr.push('rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + (i / LEVELS).toFixed(3) + ')');
    return arr;
  });

  function rand(a, b) { return a + Math.random() * (b - a); }

  function build() {
    var n = mobile ? 900 : 2400;
    parts = [];
    for (var i = 0; i < n; i++) {
      var stray = Math.random() < 0.07;
      var p = Math.random();
      parts.push({
        u: rand(0, TAU),
        v: rand(0, TAU),
        r: stray ? rand(0.25, 0.7) : Math.pow(Math.random(), 1.6) * 0.17,
        sp: rand(0.05, 0.16) * (stray ? 0.5 : 1),
        vs: rand(-0.25, 0.25),
        s: rand(1.2, 3) * (stray ? 0.8 : 1),
        c: p < 0.45 ? 0 : p < 0.72 ? 1 : p < 0.9 ? 2 : 3,
        a: stray ? rand(0.25, 0.6) : rand(0.55, 1)
      });
    }
  }

  function resize() {
    var rect = hero.getBoundingClientRect();
    W = Math.round(rect.width); H = Math.round(rect.height);
    DPR = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = W * DPR; canvas.height = H * DPR;
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    var wasMobile = mobile;
    mobile = W < 720;
    if (W >= 1080) { cx = W * 0.775; cy = H * 0.4; Rpx = Math.min(W * 0.14, H * 0.25); }
    else if (!mobile) { cx = W * 0.8; cy = H * 0.22; Rpx = Math.min(W * 0.24, H * 0.2); }
    else { cx = W * 0.86; cy = H * 0.17; Rpx = W * 0.36; }
    if (!parts.length || wasMobile !== mobile) build();
  }

  // Interaktion
  var rotY = 0, rotX = 0, tRotY = 0, tRotX = 0, scrollP = 0;
  window.addEventListener('pointermove', function (e) {
    if (e.pointerType !== 'mouse') return;
    tRotY = (e.clientX / window.innerWidth - 0.5) * 0.7;
    tRotX = (e.clientY / window.innerHeight - 0.5) * 0.35;
  }, { passive: true });
  window.addEventListener('scroll', function () {
    scrollP = Math.min(1, Math.max(0, window.scrollY / (H || 1)));
  }, { passive: true });

  var BASE_TILT = 1.08; // ~62° gekippt
  var time = 0;

  function frame(dt) {
    time += dt;
    rotY += (tRotY - rotY) * 0.05;
    rotX += (tRotX - rotX) * 0.05;
    var tilt = BASE_TILT + rotX;
    var spin = rotY + time * 0.05;
    var cosT = Math.cos(tilt), sinT = Math.sin(tilt);
    var cosS = Math.cos(spin), sinS = Math.sin(spin);
    var grow = 1 + scrollP * 0.5;
    var R = Rpx * grow;
    var fade = 1 - scrollP * 0.9;
    var f = 3.4;
    var breathe = 1 + Math.sin(time * 0.6) * 0.04;

    ctx.clearRect(0, 0, W, H);
    if (fade <= 0.02) return;

    // Leitbahn des Kreislaufs + weicher Glow
    var g = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 1.5);
    g.addColorStop(0, 'rgba(22,151,58,' + (0.16 * fade).toFixed(3) + ')');
    g.addColorStop(1, 'rgba(22,151,58,0)');
    ctx.fillStyle = g;
    ctx.fillRect(cx - R * 1.6, cy - R * 1.6, R * 3.2, R * 3.2);
    ctx.lineWidth = 1;
    for (var ringK = 0; ringK < 2; ringK++) {
      var rad = ringK ? 1.22 : 1;
      ctx.strokeStyle = 'rgba(241,240,235,' + ((ringK ? 0.07 : 0.14) * fade).toFixed(3) + ')';
      ctx.beginPath();
      for (var a = 0; a <= 64; a++) {
        var ua = a / 64 * TAU;
        var gx = Math.cos(ua) * rad, gy = Math.sin(ua) * rad;
        var gx1 = gx * cosS - gy * sinS, gy1 = gx * sinS + gy * cosS;
        var gsc = f / (f + gy1 * sinT);
        var X = cx + gx1 * R * gsc, Y = cy + gy1 * cosT * R * gsc;
        a ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y);
      }
      ctx.stroke();
    }

    for (var i = 0; i < parts.length; i++) {
      var p = parts[i];
      p.u += p.sp * dt;
      p.v += p.vs * dt;
      var rr = p.r * breathe;
      var ring = 1 + rr * Math.cos(p.v);
      var x = ring * Math.cos(p.u);
      var y = ring * Math.sin(p.u);
      var z = rr * Math.sin(p.v);
      // Drehung um Z (Spin)
      var x1 = x * cosS - y * sinS;
      var y1 = x * sinS + y * cosS;
      // Kippen um X
      var y2 = y1 * cosT - z * sinT;
      var z2 = y1 * sinT + z * cosT;
      var sc = f / (f + z2);
      var sx = cx + x1 * R * sc;
      var sy = cy + y2 * R * sc;
      var depth = (1 - z2) * 0.5; // 0 hinten .. 1 vorne (ungefähr)
      var alpha = p.a * fade * Math.max(0.12, Math.min(1, 0.25 + depth * 0.85));
      if (mobile) alpha *= 0.55;
      var lv = Math.max(0, Math.min(LEVELS, Math.round(alpha * LEVELS)));
      if (!lv) continue;
      ctx.fillStyle = styles[p.c][lv];
      var s = p.s * sc;
      ctx.fillRect(sx - s / 2, sy - s / 2, s, s);
    }

    // Orbit-Labels (DOM, 3D-projiziert)
    if (W >= 1080) {
      for (var k = 0; k < labels.length; k++) {
        var u = time * 0.11 + k * TAU / 3 + 0.6;
        var lx = Math.cos(u) * 1.22, ly = Math.sin(u) * 1.22;
        var lx1 = lx * cosS - ly * sinS, ly1 = lx * sinS + ly * cosS;
        var ly2 = ly1 * cosT, lz2 = ly1 * sinT;
        var lsc = f / (f + lz2);
        var px = cx + lx1 * R * lsc, py = cy + ly2 * R * lsc;
        var front = (1 - lz2) * 0.5;
        var el = labels[k];
        el.style.transform = 'translate(' + px.toFixed(1) + 'px,' + py.toFixed(1) + 'px) translate(-50%,-50%) scale(' + (0.8 + front * 0.3).toFixed(3) + ')';
        el.style.opacity = (fade * (0.25 + front * 0.75)).toFixed(3);
        el.style.zIndex = front > 0.5 ? 2 : 0;
      }
    }
  }

  var running = false, last = 0, visible = true, raf = 0;
  function loop(t) {
    if (!running) return;
    var dt = Math.min(0.05, (t - last) / 1000 || 0.016);
    last = t;
    frame(dt);
    raf = requestAnimationFrame(loop);
  }
  function start() {
    if (running || reduce.matches || !visible || document.hidden) return;
    running = true; last = performance.now(); raf = requestAnimationFrame(loop);
  }
  function stop() { running = false; cancelAnimationFrame(raf); }
  function staticFrame() { time = 4; frame(0); }

  resize();
  if (reduce.matches) staticFrame(); else start();

  var rt;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () { resize(); if (!running) staticFrame(); }, 120);
  });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      visible = entries[0].isIntersecting;
      visible ? start() : stop();
    }).observe(hero);
  }
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
  (reduce.addEventListener ? reduce.addEventListener.bind(reduce, 'change') : reduce.addListener.bind(reduce))(function () {
    if (reduce.matches) { stop(); staticFrame(); } else start();
  });
})();

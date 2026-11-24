// AutoNEX 3D hub (prototip): merkezden kutulara ışıklı çizgiler, fareyle eğilme, tıklama efekti.
// Kütüphane yok. Mobilde çizgiler CSS ile gizlenir, dokunmatikte eğilme çalışmaz.
(() => {
  const NS = 'http://www.w3.org/2000/svg';
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)');

  function el(name, attrs) {
    const n = document.createElementNS(NS, name);
    for (const k in attrs) n.setAttribute(k, attrs[k]);
    return n;
  }

  function draw(hub, idx) {
    const svg = hub.querySelector('.hub-lines');
    const core = hub.querySelector('.hub-core');
    if (!svg || !core || getComputedStyle(svg).display === 'none') return;
    const H = hub.getBoundingClientRect();
    const C = core.getBoundingClientRect();
    const cx = C.left + C.width / 2 - H.left, cy = C.top + C.height / 2 - H.top, R = C.width / 2 - 2;
    svg.setAttribute('viewBox', `0 0 ${H.width} ${H.height}`);
    svg.textContent = '';
    const mid = 'hubArrow' + idx;
    const defs = el('defs', {});
    const marker = el('marker', { id: mid, viewBox: '0 0 10 10', refX: '8', refY: '5', markerWidth: '7', markerHeight: '7', orient: 'auto-start-reverse' });
    marker.appendChild(el('path', { d: 'M0 0 L10 5 L0 10 z' }));
    defs.appendChild(marker);
    svg.appendChild(defs);
    hub.querySelectorAll('.hub-node').forEach((node, i) => {
      const r = node.getBoundingClientRect();
      const rx = r.left + r.width / 2 - H.left, ry = r.top + r.height / 2 - H.top;
      const dx = cx - rx, dy = cy - ry;
      let ex, ey, nx = 0, ny = 0;
      if (Math.abs(dx) / (r.width / 2) > Math.abs(dy) / (r.height / 2)) {
        nx = dx > 0 ? 1 : -1; ex = rx + nx * (r.width / 2 + 8); ey = ry;
      } else {
        ny = dy > 0 ? 1 : -1; ey = ry + ny * (r.height / 2 + 8); ex = rx;
      }
      const vx = ex - cx, vy = ey - cy, len = Math.hypot(vx, vy) || 1;
      if (len < R + 12) return;
      const sx = cx + (vx / len) * R, sy = cy + (vy / len) * R;
      const k = Math.min(len * 0.45, 140);
      const d = `M${sx.toFixed(1)} ${sy.toFixed(1)} C${(sx + (vx / len) * k * 0.6).toFixed(1)} ${(sy + (vy / len) * k * 0.6).toFixed(1)} ${(ex + nx * k).toFixed(1)} ${(ey + ny * k).toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}`;
      const delay = `${(i * 0.43).toFixed(2)}s`;
      svg.appendChild(el('path', { d, class: 'base', 'marker-end': `url(#${mid})` }));
      svg.appendChild(el('path', { d, class: 'glow', pathLength: '100', style: `--d:${delay}` }));
      svg.appendChild(el('path', { d, class: 'flow', pathLength: '100', style: `--d:${delay}` }));
    });
  }

  function tilt(card) {
    let raf = 0;
    card.addEventListener('pointermove', (e) => {
      if (e.pointerType !== 'mouse' || !finePointer.matches || reduce.matches) return;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const r = card.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
        card.style.setProperty('--ry', `${((px - 0.5) * 16).toFixed(2)}deg`);
        card.style.setProperty('--rx', `${((0.5 - py) * 14).toFixed(2)}deg`);
        card.style.setProperty('--mx', `${(px * 100).toFixed(1)}%`);
        card.style.setProperty('--my', `${(py * 100).toFixed(1)}%`);
      });
    });
    card.addEventListener('pointerleave', () => {
      cancelAnimationFrame(raf);
      card.style.removeProperty('--rx'); card.style.removeProperty('--ry');
    });
  }

  function press(card) {
    card.addEventListener('click', (e) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || reduce.matches) return;
      const href = card.getAttribute('href');
      if (!href) return;
      e.preventDefault();
      card.classList.add('is-pressed');
      setTimeout(() => { card.classList.remove('is-pressed'); card.classList.add('is-go'); }, 110);
      setTimeout(() => { window.location.href = href; }, 300);
    });
  }

  function init() {
    const hubs = [...document.querySelectorAll('[data-hub]')];
    const redraw = () => hubs.forEach(draw);
    redraw();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(redraw);
    if ('ResizeObserver' in window) {
      let t = 0;
      const ro = new ResizeObserver(() => { cancelAnimationFrame(t); t = requestAnimationFrame(redraw); });
      hubs.forEach(h => ro.observe(h));
    } else {
      window.addEventListener('resize', redraw);
    }
    document.querySelectorAll('a.hub-card').forEach(c => { tilt(c); press(c); });
    window.addEventListener('pageshow', () => document.querySelectorAll('.hub-card').forEach(c => c.classList.remove('is-pressed', 'is-go')));
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

// Çekirdek animasyonu (Barlas paneli çekirdeğinin görsel dili). Canvas, requestAnimationFrame, cihaz piksel oranı,
// sekme gizliyken ve ekran dışındayken duraklar, reduced-motion'da tek kare.
(() => {
  const cv = document.querySelector('.rx-cv');
  if (!cv) return;
  const cx = cv.getContext('2d');
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const BLUE = [95, 175, 255], VIOLET = [160, 120, 255];
  const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
  let S = 0, D = 1, visible = true, raf = 0, t0 = performance.now();
  // sabit (rastgele ama titremeyen) parçacıklar
  const parts = Array.from({ length: 80 }, (_, i) => {
    const s = Math.sin(i * 91.7) * 43758.5453; const f = s - Math.floor(s);
    return { a: f * Math.PI * 2, r: 1.0 + ((i * 37) % 100) / 100 * 0.95, h: ((i * 53) % 100) / 100 * 0.3, hiz: (0.0004 + ((i * 29) % 100) / 100 * 0.0012) * (i % 2 ? -1 : 1), b: 0.6 + ((i * 17) % 100) / 100 * 1.2 };
  });
  const RINGS = [
    { r: 2.02, hiz: 0, parca: 1, bos: 0, kal: 1, c: BLUE, al: 0.22 },        // ince düz halka
    { r: 1.86, hiz: 0.1, parca: 28, bos: 0.5, kal: 1.2, c: BLUE, al: 0.45 },    // kesikli halka
    { r: 1.7, hiz: -0.25, parca: 12, bos: 0.35, kal: 2, c: VIOLET, al: 0.4 },
    { r: 1.45, hiz: 0.5, parca: 2, bos: 0.9, kal: 1.5, c: BLUE, al: 0.55 },
    { r: 1.25, hiz: -0.8, parca: 60, bos: 0.55, kal: 3, c: VIOLET, al: 0.35 }
  ];

  function size() {
    D = Math.min(window.devicePixelRatio || 1, 2);
    S = cv.clientWidth;
    cv.width = Math.round(S * D); cv.height = Math.round(S * D);
    cx.setTransform(D, 0, 0, D, 0, 0);
  }

  function frame(now) {
    const t = reduce.matches ? 2.2 : (now - t0) / 1000;
    const R = S / 2 / 2.42;           // en dış tik çizgisi kutunun içinde kalır
    const en = 0.16 + Math.sin(t * 1.2) * 0.05;   // sakin nefes
    cx.clearRect(0, 0, S, S);
    cx.save(); cx.translate(S / 2, S / 2);

    // halkalar
    for (const hk of RINGS) {
      const rr = R * hk.r * (1 + en * 0.03), aci = t * hk.hiz, dilim = Math.PI * 2 / hk.parca;
      cx.strokeStyle = rgba(hk.c, hk.al + en * 0.4); cx.lineWidth = hk.kal;
      if (hk.parca === 1) { cx.beginPath(); cx.arc(0, 0, rr, 0, Math.PI * 2); cx.stroke(); continue; }
      for (let i = 0; i < hk.parca; i++) {
        cx.beginPath(); cx.arc(0, 0, rr, aci + i * dilim, aci + i * dilim + dilim * (1 - hk.bos)); cx.stroke();
      }
    }
    // tik işaretleri
    cx.strokeStyle = rgba(BLUE, 0.35); cx.lineWidth = 1;
    for (let i = 0; i < 72; i++) {
      const a = i / 72 * Math.PI * 2 + t * 0.05, uz = i % 6 === 0 ? S * 0.025 : S * 0.01, r1 = R * 2.2;
      cx.beginPath(); cx.moveTo(Math.cos(a) * r1, Math.sin(a) * r1); cx.lineTo(Math.cos(a) * (r1 + uz), Math.sin(a) * (r1 + uz)); cx.stroke();
    }
    // yörünge parçacıkları
    for (const p of parts) {
      if (!reduce.matches) p.a += p.hiz;
      const rr = R * p.r * 1.0, x = Math.cos(p.a) * rr, y = Math.sin(p.a) * rr * (0.9 + p.h);
      cx.fillStyle = rgba(BLUE, 0.5); cx.beginPath(); cx.arc(x, y, p.b, 0, 7); cx.fill();
    }
    // yumuşak parlayan merkez (yazıyı boğmasın diye renkli, beyaz değil)
    const ic = cx.createRadialGradient(0, 0, 0, 0, 0, R * 1.15);
    ic.addColorStop(0, rgba([60, 110, 230], 0.8)); ic.addColorStop(0.55, rgba(BLUE, 0.4 + en * 0.4)); ic.addColorStop(1, rgba(BLUE, 0));
    cx.fillStyle = ic; cx.beginPath(); cx.arc(0, 0, R * 1.2, 0, 7); cx.fill();
    // yazının arkası: koyu yumuşak disk
    const dk = cx.createRadialGradient(0, 0, 0, 0, 0, R * 1.02);
    dk.addColorStop(0, 'rgba(3,6,26,0.7)'); dk.addColorStop(0.75, 'rgba(3,6,26,0.5)'); dk.addColorStop(1, 'rgba(3,6,26,0)');
    cx.fillStyle = dk; cx.beginPath(); cx.arc(0, 0, R * 1.05, 0, 7); cx.fill();
    // altıgen çekirdek çizgisi
    cx.shadowBlur = 10; cx.shadowColor = rgba(BLUE, 1); cx.strokeStyle = rgba([150, 215, 255], 0.55); cx.lineWidth = 1.2;
    cx.beginPath();
    for (let i = 0; i <= 6; i++) {
      const a = i / 6 * Math.PI * 2 + t * 0.3, rr = R * 0.93;
      i ? cx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : cx.moveTo(Math.cos(a) * rr, Math.sin(a) * rr);
    }
    cx.stroke();
    // kendi kendine dalgalanan sakin halka
    cx.beginPath();
    for (let i = 0; i <= 180; i++) {
      const a = i / 180 * Math.PI * 2;
      const d = Math.sin(a * 6 + t * 2) * Math.sin(a * 3 - t * 1.4) * en * R * 0.2 + Math.sin(a * 17 + t * 4) * en * R * 0.04;
      const rr = R * 1.08 + d;
      i ? cx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : cx.moveTo(Math.cos(a) * rr, Math.sin(a) * rr);
    }
    cx.strokeStyle = rgba(BLUE, 0.85); cx.lineWidth = 1.5; cx.shadowBlur = 16; cx.stroke(); cx.shadowBlur = 0;
    cx.restore();
  }

  function loop(now) { raf = 0; frame(now); if (visible && !document.hidden && !reduce.matches) raf = requestAnimationFrame(loop); }
  function kick() { if (!raf) raf = requestAnimationFrame(loop); }

  size(); frame(performance.now());
  addEventListener('resize', () => { size(); frame(performance.now()); });
  document.addEventListener('visibilitychange', kick);
  if ('IntersectionObserver' in window) new IntersectionObserver((e) => { visible = e[0].isIntersecting; if (visible) kick(); }).observe(cv);
  reduce.addEventListener && reduce.addEventListener('change', () => { frame(performance.now()); kick(); });
  kick();
})();

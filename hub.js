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

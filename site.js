// AutoNEX ortak site davranışları: menü, açılır listeler, dönen kelime, kaydırıcı, sekmeler.
document.addEventListener('DOMContentLoaded', () => {
  const bar = document.querySelector('.topbar');
  if (bar) {
    const onScroll = () => bar.classList.toggle('scrolled', window.scrollY > 10);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    const menuBtn = bar.querySelector('.menu-btn');
    if (menuBtn) menuBtn.addEventListener('click', () => {
      const open = bar.classList.toggle('menu-open');
      menuBtn.setAttribute('aria-expanded', open);
    });
  }

  // Açılır menüler
  const drops = document.querySelectorAll('.nav > li.has-drop');
  const closeAll = (except) => drops.forEach(li => { if (li !== except) { li.classList.remove('open'); li.querySelector('button')?.setAttribute('aria-expanded', 'false'); } });
  drops.forEach(li => {
    const btn = li.querySelector('button');
    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      const open = !li.classList.contains('open');
      closeAll(li);
      li.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open);
    });
    li.addEventListener('mouseenter', () => { if (window.innerWidth > 1080) { closeAll(li); li.classList.add('open'); } });
    li.addEventListener('mouseleave', () => { if (window.innerWidth > 1080) li.classList.remove('open'); });
  });
  document.addEventListener('click', (e) => { if (!e.target.closest('.nav')) closeAll(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeAll(); });

  // Dönen kelime
  const rot = document.querySelector('.rotator');
  if (rot && rot.dataset.words && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const words = rot.dataset.words.split('|');
    let i = 0;
    setInterval(() => {
      rot.classList.add('out');
      setTimeout(() => { i = (i + 1) % words.length; rot.textContent = words[i]; rot.classList.remove('out'); }, 350);
    }, 2600);
  }

  // Kaydırıcı
  document.querySelectorAll('.slider').forEach(sl => {
    const track = sl.querySelector('.track');
    const cards = track.children;
    const dots = sl.querySelector('.dots');
    if (dots) for (let k = 0; k < cards.length; k++) dots.appendChild(document.createElement('i'));
    const step = () => cards[0].getBoundingClientRect().width + 24;
    sl.querySelector('.prev')?.addEventListener('click', () => track.scrollBy({ left: -step(), behavior: 'smooth' }));
    sl.querySelector('.next')?.addEventListener('click', () => track.scrollBy({ left: step(), behavior: 'smooth' }));
    const mark = () => {
      if (!dots) return;
      const idx = Math.round(track.scrollLeft / step());
      [...dots.children].forEach((d, k) => d.classList.toggle('on', k === idx));
    };
    track.addEventListener('scroll', () => requestAnimationFrame(mark), { passive: true });
    mark();
  });

  // Sekmeler
  document.querySelectorAll('[data-tabs]').forEach(box => {
    const btns = box.querySelectorAll('.tabs button');
    const panes = box.querySelectorAll('.tab-pane');
    btns.forEach((b, k) => b.addEventListener('click', () => {
      btns.forEach(x => { x.classList.remove('on'); x.setAttribute('aria-selected', 'false'); });
      panes.forEach(p => p.classList.remove('on'));
      b.classList.add('on'); b.setAttribute('aria-selected', 'true');
      panes[k].classList.add('on');
    }));
  });

  // Yıl
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
});

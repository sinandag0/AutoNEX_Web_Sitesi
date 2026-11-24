// AutoNEX bölüm arka plan görselleri: ekrana yaklaşan bölümün görselini yükler (IntersectionObserver).
// Görsel dosyası sayfada data-bg olarak yazılıdır (yoksa hiç yazılmaz, 404 oluşmaz).
(() => {
  const secs = Array.from(document.querySelectorAll('.bgsec[data-bg]'));
  if (!secs.length) return;
  const saveData = navigator.connection && navigator.connection.saveData;
  const yukle = (s) => {
    if (s.dataset.bgDone) return;
    s.dataset.bgDone = '1';
    const u = 'assets/gorseller/' + s.dataset.bg;
    const im = new Image();
    im.decoding = 'async';
    im.onload = () => { s.style.setProperty('--bgimg', 'url("' + u + '")'); s.classList.add('bg-ready'); };
    im.src = u;
  };
  if (saveData) return; // veri tasarrufu açıksa görsel yüklenmez, degrade kalır
  secs.filter(s => s.hasAttribute('data-bg-eager')).forEach(yukle);
  const kalan = secs.filter(s => !s.hasAttribute('data-bg-eager'));
  if (!('IntersectionObserver' in window)) { kalan.forEach(yukle); return; }
  const io = new IntersectionObserver((ents) => {
    ents.forEach(e => { if (e.isIntersecting) { yukle(e.target); io.unobserve(e.target); } });
  }, { rootMargin: '700px 0px' });
  kalan.forEach(s => io.observe(s));
})();
"""3D hub parçaları (prototip, dal: tasarim-3d-hub).
Ana sayfada ortada AutoNEX çekirdeği ve etrafında hizmet kutuları,
hizmet sayfasında ortada hizmet ve etrafında dört kurulum adımı.
Stil: hub.css, davranış: hub.js (sadece DARK_PAGES sayfalarında yüklenir).
"""
import os, re
from veri import SERVICES, SECTORS

HUB_V = '20261124k'
DARK_PAGES = {'index.html', 'hizmet-mesaj-asistani.html'}
HUB_SERVICES = {'mesaj-asistani'}

SVC = {s['slug']: s for s in SERVICES}
def svc_url(slug): return f'hizmet-{slug}.html'

_P = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"'
ICONS = {
    'mesaj-asistani': f'<svg {_P}><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/></svg>',
    'whatsapp-cagri-merkezi': f'<svg {_P}><path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9.2 8.6c.2 2.9 3.3 6 6.2 6.2l.9-1.6-1.9-1-1 1c-1.2-.5-2.3-1.6-2.8-2.8l1-1-1-1.9z"/></svg>',
    'cagri-merkezi': f'<svg {_P}><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/></svg>',
    'crm': f'<svg {_P}><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 9v11"/><path d="M11 13h7M11 16h5"/></svg>',
    'video-icerik': f'<svg {_P}><rect x="3" y="5" width="13" height="14" rx="2"/><path d="M16 10l5-3v10l-5-3"/></svg>',
    'sosyal-medya-yayini': f'<svg {_P}><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M8 14h3v3H8z"/></svg>',
    'yorum-itibar': f'<svg {_P}><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg>',
    'reklam': f'<svg {_P}><path d="M4 4v16h16"/><path d="M7 15l4-4 3 3 5-6"/><path d="M15 8h4v4"/></svg>',
    'satis-musteri-bulma': f'<svg {_P}><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1.2"/></svg>',
    'operasyon-takip': f'<svg {_P}><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/></svg>',
}
# Çekirdeğin etrafındaki 8 hizmet (grid sırasıyla: üst sol, üst orta, üst sağ, sol, sağ, alt sol, alt orta, alt sağ)
HUB_MAIN = ['mesaj-asistani', 'sosyal-medya-yayini', 'video-icerik', 'crm', 'reklam', 'satis-musteri-bulma', 'yorum-itibar', 'cagri-merkezi']
HUB_EXTRA = ['whatsapp-cagri-merkezi', 'operasyon-takip']


def core(big, small):
    return ('<div class="hub-core" aria-hidden="true"><span class="ring r1"></span><span class="ring r2"></span>'
            f'<span class="ring r3"></span><span class="core-in"><b>{big}</b><small>{small}</small></span></div>')


def reactor(big, small):
    """Ana sayfa hub merkezi: ark reaktoru (onden gorunum): 10 bakir bobin, oval delikli halka, 3 kollu braket.
    Saf CSS, dekoratif (aria-hidden). Referans gorsel siteye konmaz, kendi cizimimiz."""
    bob = ''.join(f'<i class="b" style="--a:{36 * k}deg"></i>' for k in range(10))
    hol = ''.join(f'<i class="h" style="--a:{round(360 * k / 22, 2)}deg"></i>' for k in range(22))
    arm = ''.join(f'<i class="a" style="--a:{120 * k}deg"></i>' for k in range(3))
    return ('<div class="hub-core reactor" aria-hidden="true"><div class="rx-flat">'
            '<span class="rx-rim"></span><span class="rx-light"></span><span class="rx-wire"></span>' + bob +
            '<span class="rx-plate"></span>' + hol + '<span class="rx-bed"></span>'
            '<span class="rx-sil s1"></span><span class="rx-sil s2"></span><span class="rx-sil s3"></span><span class="rx-core"></span>' + arm +
            '<span class="rx-glass"></span>'
            f'<span class="rx-in"><b>{big}</b><small>{small}</small></span></div></div>')


def hub_home():
    nodes = ''.join(
        f'<div class="hub-node n{i + 1}"><a class="hub-card" href="{svc_url(k)}"><span class="hub-ic">{ICONS[k]}</span>'
        f'<span class="hub-tx"><b>{SVC[k]["title"]}</b><small>{SVC[k]["menu"]}</small></span>'
        f'<i class="hub-go" aria-hidden="true">→</i></a></div>'
        for i, k in enumerate(HUB_MAIN))
    extra = ''.join(
        f'<a class="hub-mini" href="{svc_url(k)}"><span class="hub-ic">{ICONS[k]}</span>'
        f'<span class="hub-tx"><b>{SVC[k]["title"]}</b><small>{SVC[k]["menu"]}</small></span></a>'
        for k in HUB_EXTRA)
    return f'''<div class="hub-wrap" id="hizmetler">
          <h2 class="hub-title">Tüm otomasyonlar, tek merkezde.</h2>
          <p class="hub-label">Bir hizmete tıklayın, detayına geçin.</p>
          <div class="hub hub-8" data-hub>
            <svg class="hub-lines" aria-hidden="true" focusable="false"></svg>
            <div class="hub-center">{reactor('Auto<em>NEX</em>', 'Yapay zeka otomasyonları')}</div>
            {nodes}
          </div>
          <div class="hub-extra">{extra}<a class="hub-mini all" href="cozumler.html"><span class="hub-tx"><b>Tüm hizmetler</b><small>Hepsini tek sayfada görün</small></span><i aria-hidden="true">→</i></a></div>
        </div>'''


# Ana sayfa hero hologramı (2026-11-24): dönen tel kafes küre, ışık halkaları, yörüngede yazısız
# hizmet ikonları, tarama çizgisi ve projektör ışığı. Tamamen dekoratif (aria-hidden), saf CSS 3D.
HOLO_ICONS = ['mesaj-asistani', 'sosyal-medya-yayini', 'video-icerik', 'reklam', 'cagri-merkezi', 'crm']


def holo_home():
    n = len(HOLO_ICONS)
    orbit = ''.join(
        f'<span class="holo-sat" style="--a:{round(360 * i / n)}deg"><span class="holo-bill"><span class="holo-ic">{ICONS[k]}</span></span></span>'
        for i, k in enumerate(HOLO_ICONS))
    mer = ''.join(f'<i style="--r:{d}deg"></i>' for d in (0, 30, 60, 90, 120, 150))
    lat = ''.join(f'<b style="--z:{z};--k:{round((1 - z * z) ** 0.5, 3)}"></b>' for z in (-0.7, -0.38, 0, 0.38, 0.7))
    dots = ''.join(f'<i style="--x:{x}%;--d:{d}s"></i>' for x, d in ((22, 0), (38, 2.6), (55, 1.2), (70, 3.8), (84, 5.1), (46, 6.3)))
    return f'''<div class="holo" aria-hidden="true">
            <div class="holo-stage">
              <div class="holo-beam"></div>
              <div class="holo-base"><span></span><span></span></div>
              <div class="holo-dust">{dots}</div>
              <div class="holo-scene">
                <div class="holo-ring hr1"></div>
                <div class="holo-ring hr2"></div>
                <div class="holo-ring hr3"></div>
                <div class="holo-orbit">{orbit}</div>
                <div class="holo-globe"><div class="holo-mer">{mer}{lat}</div></div>
                <div class="holo-core"><span class="holo-scan"></span></div>
              </div>
            </div>
          </div>'''


def hub_service(s):
    nodes = ''.join(
        f'<div class="hub-node n{i + 1}"><div class="hub-card static"><span class="hub-num">{i + 1}</span>'
        f'<span class="hub-tx"><b>{t}</b><small>{d}</small></span></div></div>'
        for i, (t, d) in enumerate(s['steps']))
    return f'''    <section class="sec hub-sec">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Nasıl kurulur?</span><h2>Dört adımda çalışmaya başlar</h2><p>Müşterilere açılmadan önce siz deneyip onaylarsınız.</p></div>
        <div class="hub hub-4" data-hub>
          <svg class="hub-lines" aria-hidden="true" focusable="false"></svg>
          <div class="hub-center">{core(ICONS[s["slug"]], s["title"])}</div>
          {nodes}
        </div>
      </div>
    </section>
'''


# Sayfa arka plan görselleri: HER SAYFAYA TEK sabit görsel (Sinan kararı 2026-11-24).
# Dosyalar: assets/gorseller/<ad>.webp (1920 px) ve <ad>-m.webp (900 px, mobil).
# Dosya yoksa sayfa koyu degrade yedekle açılır, 404 oluşmaz.
# Promptlar: assets/gorseller/SAYFA_PROMPTLARI.md
# Eşleme TÜM sayfalar için hazırdır; koyu tema ise sadece DARK_PAGES'te açıktır.
_SABIT_SAYFA = {
    'index.html': 'sayfa-index', 'hakkimizda.html': 'sayfa-hakkimizda', 'neden-autonex.html': 'sayfa-hakkimizda',
    'iletisim.html': 'sayfa-iletisim', 'sss.html': 'sayfa-sss', 'demo.html': 'sayfa-demo',
    'sektorler.html': 'sayfa-sektorler', 'cozumler.html': 'sayfa-hizmetler', 'kvkk.html': 'sayfa-genel',
}


def sayfa_gorsel_adi(name):
    """Sayfa dosya adı -> görsel adı (uzantısız). Örn: hizmet-crm.html -> sayfa-hizmet-crm."""
    if name in _SABIT_SAYFA: return _SABIT_SAYFA[name]
    if name.startswith(('hizmet-', 'sektor-')) and name.endswith('.html'): return 'sayfa-' + name[:-5]
    return None


def tum_sayfa_gorselleri():
    """Üretilmesi gereken benzersiz görsel adları (sıralı)."""
    ad = list(dict.fromkeys(_SABIT_SAYFA.values()))
    ad += ['sayfa-hizmet-' + s['slug'] for s in SERVICES]
    ad += ['sayfa-sektor-' + s['slug'] for s in SECTORS]
    return ad


_GORSEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'gorseller')


def arka_plan_katmani(name):
    """<body> başına konacak sabit arka plan katmanı. Görsel dosyası varsa CSS değişkeni yazılır."""
    ad = sayfa_gorsel_adi(name)
    stil = ''
    if ad:
        d = os.path.join(_GORSEL_DIR, ad + '.webp'); m = os.path.join(_GORSEL_DIR, ad + '-m.webp')
        v = []
        if os.path.exists(d):
            v.append(f'--bg-d:url(assets/gorseller/{ad}.webp?v={os.path.getsize(d)})')
            if os.path.exists(m): v.append(f'--bg-m:url(assets/gorseller/{ad}-m.webp?v={os.path.getsize(m)})')
            else: v.append(f'--bg-m:url(assets/gorseller/{ad}.webp?v={os.path.getsize(d)})')
        if v: stil = f' style="{";".join(v)}"'
    return f'\n  <div class="bg-fixed" aria-hidden="true"{stil}></div>'


def dark(content, name=''):
    """Koyu tema sayfası: hub.css (site.css'ten sonra), body sınıfı, sabit arka plan katmanı, hub.js eklenir."""
    i = content.index('href="site.css')
    j = content.index('>', i) + 1
    content = content[:j] + f'\n  <link rel="stylesheet" href="hub.css?v={HUB_V}">' + content[j:]
    content = content.replace('<body>', '<body class="theme-dark">' + arka_plan_katmani(name), 1)
    content = content.replace('<script src="site.js"></script>', f'<script src="site.js"></script>\n  <script src="hub.js?v={HUB_V}" defer></script>', 1)
    return content

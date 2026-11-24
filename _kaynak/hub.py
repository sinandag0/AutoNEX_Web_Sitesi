"""3D hub parçaları (prototip, dal: tasarim-3d-hub).
Ana sayfada ortada AutoNEX çekirdeği ve etrafında hizmet kutuları,
hizmet sayfasında ortada hizmet ve etrafında dört kurulum adımı.
Stil: hub.css, davranış: hub.js (sadece DARK_PAGES sayfalarında yüklenir).
"""
import os, re
from veri import SERVICES

HUB_V = '20261124d'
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
            <div class="hub-center">{core('Auto<em>NEX</em>', 'Yapay zeka otomasyonları')}</div>
            {nodes}
          </div>
          <div class="hub-extra">{extra}<a class="hub-mini all" href="cozumler.html"><span class="hub-tx"><b>Tüm hizmetler</b><small>Hepsini tek sayfada görün</small></span><i aria-hidden="true">→</i></a></div>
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


# Bölüm arka plan görselleri (sinematik). Sıra = <main> içindeki <section> sırası.
# None = o bölümde görsel yok. Görsel dosyası (assets/gorseller/<ad>.webp) yoksa
# sayfa koyu degrade yedekle açılır, 404 oluşmaz. Promptlar: assets/gorseller/BOLUM_PROMPTLARI.md
BOLUM_GORSEL = {
    'index.html': ['bolum-anasayfa-01', 'bolum-anasayfa-02', 'bolum-anasayfa-03', 'bolum-anasayfa-04',
                   'bolum-anasayfa-05', 'bolum-anasayfa-06', 'bolum-anasayfa-07', 'bolum-anasayfa-08'],
    'hizmet-mesaj-asistani.html': ['bolum-mesaj-01', 'bolum-mesaj-02', 'bolum-mesaj-03', 'bolum-mesaj-04',
                                   'bolum-mesaj-05', None],
}
_GORSEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'gorseller')


def bolum_arka_plan(content, name):
    """<main> içindeki her <section>'a bgsec sınıfı ve (dosya varsa) data-bg verir."""
    liste = BOLUM_GORSEL.get(name)
    if not liste: return content
    bas = content.index('<main>'); son = content.index('</main>')
    ana = content[bas:son]
    sayac = [0]

    def sar(m):
        k = sayac[0]; sayac[0] += 1
        ad = liste[k] if k < len(liste) else None
        if not ad: return m.group(0)
        tag = m.group(0)
        if 'class="' in tag: tag = tag.replace('class="', 'class="bgsec ', 1)
        else: tag = tag[:-1] + ' class="bgsec">'
        yol = os.path.join(_GORSEL_DIR, ad + '.webp')
        ek = f' data-bg-id="{ad}"'
        if os.path.exists(yol):
            ek += f' data-bg="{ad}.webp?v={os.path.getsize(yol)}"'
            if k == 0: ek += ' data-bg-eager'
        return tag[:-1] + ek + '>'
    ana = re.sub(r'<section\b[^>]*>', sar, ana)
    return content[:bas] + ana + content[son:]


def dark(content, name=''):
    """Koyu tema sayfası: hub.css (site.css'ten sonra), body sınıfı, hub.js ve bolum.js eklenir."""
    content = bolum_arka_plan(content, name)
    i = content.index('href="site.css')
    j = content.index('>', i) + 1
    content = content[:j] + f'\n  <link rel="stylesheet" href="hub.css?v={HUB_V}">' + content[j:]
    content = content.replace('<body>', '<body class="theme-dark">', 1)
    content = content.replace('<script src="site.js"></script>', f'<script src="site.js"></script>\n  <script src="hub.js?v={HUB_V}" defer></script>\n  <script src="bolum.js?v={HUB_V}" defer></script>', 1)
    return content
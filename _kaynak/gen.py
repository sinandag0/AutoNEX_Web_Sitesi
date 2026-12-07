"""AutoNEX site üretici.
Kullanım (site klasöründe):  python _kaynak/gen.py .
- pages/*.html  : elle yazılan sayfalar (ana sayfa, demo, hakkımızda, sss, iletişim, yasal metinler)
- veri.py       : hizmet ve sektör sayfalarının içeriği (her kayıt kendi sayfası olur)
Parça dosyasının ilk satırı: <!--meta başlık || açıklama || aktif menü || ek scriptler-->
"""
import os, re, sys, html
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from veri import SERVICES, SECTORS  # noqa: E402
from hub import DARK_PAGES, HUB_SERVICES, hub_home, holo_home, hub_service, dark  # noqa: E402

OUT = sys.argv[1]
WA = 'https://wa.me/905418750288?text=Merhaba%20AutoNEX%2C%20i%C5%9Fletmem%20i%C3%A7in%20%C3%BCcretsiz%20demo%20istiyorum.'
SVC = {s['slug']: s for s in SERVICES}
SEC = {s['slug']: s for s in SECTORS}
def svc_url(slug): return f'hizmet-{slug}.html'
def sec_url(slug): return f'sektor-{slug}.html'
e = html.escape

# ---------- ortak parçalar ----------
def drop(items, url_fn, wide=True):
    links = ''.join(f'<a href="{url_fn(x["slug"])}"><span class="di">{x["icon"]}</span><span><strong>{x["title"]}</strong><span>{x["menu"]}</span></span></a>' for x in items)
    return f'<div class="dropdown{" wide" if wide else ""}">{links}</div>'

def header(active):
    def a(href, label, key):
        cls = ' class="active"' if key == active else ''
        return f'<li><a href="{href}"{cls}>{label}</a></li>'
    def d(key, label, inner):
        st = ' style="color:var(--blue)"' if key == active else ''
        return f'<li class="has-drop"><button type="button" aria-expanded="false"{st}>{label}<i class="chev"></i></button>{inner}</li>'
    res = ('<div class="dropdown">'
           '<a href="sss.html"><span class="di">❓</span><span><strong>Sıkça Sorulan Sorular</strong><span>Kurulum, ücret ve güvenlik</span></span></a>'
           '<a href="hakkimizda.html#surec"><span class="di">🧭</span><span><strong>Nasıl Çalışırız</strong><span>Görüşmeden canlıya adım adım</span></span></a>'
           '</div>')
    hz = drop(SERVICES, svc_url)[:-6] + '<a href="cozumler.html" style="grid-column:1/-1;justify-content:center"><span><strong style="color:var(--blue)">Tüm hizmetleri görün →</strong></span></a></div>'
    sk = drop(SECTORS, sec_url)[:-6] + '<a href="sektorler.html" style="grid-column:1/-1;justify-content:center"><span><strong style="color:var(--blue)">Tüm sektörleri görün →</strong></span></a></div>'
    return f'''  <header class="topbar">
    <div class="wrap">
      <a href="index.html" class="logo" aria-label="AutoNEX ana sayfa"><img src="assets/logo-icon.svg" alt="" width="34" height="34"><span>Auto<b>NEX</b></span></a>
      <ul class="nav" id="nav">
        {d('hizmet', 'Hizmetler', hz)}
        {d('sektor', 'Sektörler', sk)}
        {a('demo.html', 'Ücretsiz Demo', 'demo')}
        {d('kaynak', 'Kaynaklar', res)}
        {a('hakkimizda.html', 'Hakkımızda', 'hakkimizda')}
        {a('iletisim.html', 'İletişim', 'iletisim')}
      </ul>
      <div class="top-actions">
        <a class="btn btn-primary btn-sm" href="iletisim.html">İletişim</a>
      </div>
      <button class="menu-btn" type="button" aria-label="Menüyü aç" aria-expanded="false" aria-controls="nav">☰</button>
    </div>
  </header>
'''

def footer():
    svc = ''.join(f'<li><a href="{svc_url(s["slug"])}">{s["title"]}</a></li>' for s in SERVICES)
    sec = ''.join(f'<li><a href="{sec_url(s["slug"])}">{s["title"]}</a></li>' for s in SECTORS)
    return f'''  <footer class="foot">
    <div class="wrap">
      <div class="foot-grid foot-5">
        <div>
          <a href="index.html" class="logo"><img src="assets/logo-icon.svg" alt="" width="34" height="34"><span>Auto<b>NEX</b></span></a>
          <p>İşletmeler için yapay zeka otomasyonları. Mesaj asistanından çağrı merkezine, kurar ve takip ederiz. Tamamen online hizmet.</p>
          <ul style="margin-top:1rem">
            <li><a href="tel:+905418750288">+90 541 875 02 88</a></li>
            <li><a href="mailto:autonex.n@gmail.com">autonex.n@gmail.com</a></li>
            <li>Her gün 08:00 - 24:00</li>
          </ul>
        </div>
        <div><h4>Hizmetler</h4><ul>{svc}</ul></div>
        <div><h4>Sektörler</h4><ul>{sec}</ul></div>
        <div><h4>Şirket</h4><ul>
          <li><a href="hakkimizda.html">Hakkımızda</a></li>
          <li><a href="demo.html">Ücretsiz Demo</a></li>
          <li><a href="sss.html">Sıkça Sorulan Sorular</a></li>
          <li><a href="iletisim.html">İletişim</a></li>
        </ul></div>
      </div>
      <div class="foot-bottom">
        <span>© <span data-year>2026</span> AutoNEX. Tüm hakları saklıdır.</span>
        <span><a href="kvkk.html">KVKK Aydınlatma Metni</a></span>
      </div>
    </div>
  </footer>
'''

def page(title, desc, active, scripts, body):
    extra = ''.join(f'\n  <script src="{s.strip()}"></script>' for s in scripts.split(',') if s.strip())
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:site_name" content="AutoNEX">
  <link rel="icon" type="image/svg+xml" href="assets/logo-icon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="site.css?v=20261124h">
</head>
<body>
{header(active)}
  <main>
{body}
  </main>
{footer()}
  <script src="site.js"></script>{extra}
</body>
</html>
'''

def cta(title, text):
    return f'''    <section class="sec">
      <div class="wrap">
        <div class="cta">
          <div><h2>{title}</h2><p>{text}</p></div>
          <div class="actions"><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">WhatsApp’tan yazın</a><a class="btn btn-ghost" href="demo.html">Ücretsiz demo isteyin</a></div>
        </div>
      </div>
    </section>
'''

def card(s):
    feats = ''.join(f'<li>{f[0]}</li>' for f in s['features'][:3])
    return f'<article class="card"><div class="card-ic">{s["icon"]}</div><span class="ey">{s["title"]}</span><h3>{s["h1"]}</h3><p>{s["menu"]}.</p><ul>{feats}</ul><a class="more" href="{svc_url(s["slug"])}">Ayrıntılar →</a></article>'

# ---------- görseller ----------
MOCKS = {
    'chat': '''<div class="mock"><div class="mock-h"><span>Instagram · Müşteri</span><span class="tag">Asistan aktif</span></div>
      <div class="msg in">Baza başlığını ne kadara yıkıyorsunuz?</div>
      <div class="msg out">Baza başlığı tek kişilik tam kumaş 150 TL, çift kişilik tam kumaş 300 TL’dir. Fotoğrafını atarsanız net söyleyelim.</div>
      <div class="msg in">Biraz indirim olur mu?</div>
      <div class="msg out">Hemen işletme sahibine iletiyorum, en kısa sürede buradan dönüş yapacaktır.</div>
      <div class="msg sys">Pazarlık algılandı. İşletme sahibine bildirim gönderildi.</div></div>
      <p class="note-sm">Örnek konuşma, kısaltılmıştır.</p>''',
    'inbox': '''<div class="mock"><div class="mock-h"><span>WhatsApp · Ortak gelen kutusu</span><span class="tag">3 temsilci çevrim içi</span></div>
      <div class="mrow"><span><b>Rezervasyon sorusu</b><small>Asistan karşıladı · Ayşe’ye atandı</small></span><span class="tag b">Satış</span></div>
      <div class="mrow"><span><b>Kargo nerede?</b><small>Asistan cevapladı</small></span><span class="tag">Kapandı</span></div>
      <div class="mrow"><span><b>Fatura talebi</b><small>Mehmet’e atandı</small></span><span class="tag v">Muhasebe</span></div>
      <div class="mrow"><span><b>Gece 01:40 · Fiyat sorusu</b><small>Mesai dışı asistan cevapladı</small></span><span class="tag">Kapandı</span></div></div>
      <p class="note-sm">Örnek ekran.</p>''',
    'call': '''<div class="mock"><div class="mock-h"><span>Gelen arama · 21:14</span><span class="tag">Sesli asistan</span></div>
      <div class="msg in">Merhaba, yarın için lazer randevusu almak istiyorum.</div>
      <div class="msg out">Merhaba, ben merkezimizin dijital asistanıyım. Adınızı ve size ulaşabileceğimiz numarayı alabilir miyim?</div>
      <div class="msg sys">Görüşme özeti WhatsApp’tan işletme sahibine gönderildi.</div></div>
      <p class="note-sm">Örnek senaryo.</p>''',
    'website': '''<div class="mock"><div class="mock-h"><span>Site önizlemesi</span><span class="tag b">Taslak</span></div>
      <div class="mrow"><span><b>Ana sayfa</b><small>Slogan, WhatsApp ve arama düğmeleri</small></span><span class="tag">Hazır</span></div>
      <div class="mrow"><span><b>Hizmetler</b><small>Sizin hizmetleriniz, sizin sözlerinizle</small></span><span class="tag">Hazır</span></div>
      <div class="mrow"><span><b>İletişim</b><small>Telefon, WhatsApp, form</small></span><span class="tag">Hazır</span></div>
      <div class="mrow"><span><b>KVKK ve sık sorulanlar</b><small>Hukuki kontrol önerilir</small></span><span class="tag v">Kontrol</span></div></div>
      <p class="note-sm">Örnek ekran.</p>''',
    'crm': '''<div class="mock"><div class="mock-h"><span>Müşteri takibi</span><span class="tag b">Bu hafta</span></div>
      <div class="mrow"><span><b>Yeni talep · Instagram</b><small>Temizlik hizmeti teklifi</small></span><span class="tag b">Yeni</span></div>
      <div class="mrow"><span><b>Teklif verildi · WhatsApp</b><small>Yarın tekrar aranacak</small></span><span class="tag v">Takipte</span></div>
      <div class="mrow"><span><b>Web formu</b><small>Kurumsal temizlik teklifi</small></span><span class="tag b">Yeni</span></div>
      <div class="mrow"><span><b>Telefon</b><small>İş tamamlandı, ödeme alındı</small></span><span class="tag">Kazanıldı</span></div></div>
      <p class="note-sm">Örnek ekran.</p>''',
    'video': '''<div class="mock"><div class="mock-h"><span>Bu haftanın videoları</span><span class="tag b">3 hazır</span></div><div class="vid-grid"><div class="vid"><i></i></div><div class="vid"><i></i></div><div class="vid"><i></i></div></div></div>
      <p class="note-sm">Örnek ekran.</p>''',
    'calendar': '''<div class="mock"><div class="mock-h"><span>Yayın takvimi</span><span class="tag v">Bu hafta</span></div>
      <div class="mrow"><span><b>Pazartesi 10:00 · LinkedIn</b><small>Haftanın yapay zeka haberleri</small></span><span class="tag">Onaylandı</span></div>
      <div class="mrow"><span><b>Çarşamba 10:10 · X</b><small>Kısa ipucu dizisi</small></span><span class="tag b">Onay bekliyor</span></div>
      <div class="mrow"><span><b>Perşembe 16:30 · Instagram</b><small>Kaydırmalı gönderi</small></span><span class="tag">Onaylandı</span></div></div>
      <p class="note-sm">Örnek ekran.</p>''',
    'reviews': '''<div class="mock"><div class="mock-h"><span>Günlük yorum özeti</span><span class="tag v">09:15</span></div>
      <div class="mrow"><span><b>YouTube · Soru</b><small>“Bu yöntem küçük işletmede de olur mu?”</small></span><span class="tag b">Cevap önerisi hazır</span></div>
      <div class="mrow"><span><b>Instagram · Olumsuz</b><small>Teslimat gecikmesi şikayeti</small></span><span class="tag v">Dikkat</span></div>
      <div class="mrow"><span><b>TikTok · Teşekkür</b><small>Olumlu geri bildirim</small></span><span class="tag">Bilgi</span></div></div>
      <p class="note-sm">Örnek ekran.</p>''',
    'leads': '''<div class="mock"><div class="mock-h"><span>Yeni adaylar</span><span class="tag b">Onayınızda</span></div>
      <div class="mrow"><span><b>Kafe</b><small>Web sitesi yok, Google puanı yüksek</small></span><span class="tag">Uygun</span></div>
      <div class="mrow"><span><b>Kuaför</b><small>Instagram aktif, mesajlara geç dönüyor</small></span><span class="tag">Uygun</span></div>
      <div class="mrow"><span><b>Oto servis</b><small>İletişim bilgisi eksik</small></span><span class="tag v">Kontrol</span></div></div>
      <p class="note-sm">Örnek ekran.</p>''',
    'monitor': '''<div class="mock"><div class="mock-h"><span>Kontrol merkezi</span><span class="tag">Tüm sistemler çalışıyor</span></div>
      <div class="mrow"><span><b>Tahsilat özeti</b><small>Pazartesi, Perşembe, Cumartesi</small></span><span class="ok">Gönderildi</span></div>
      <div class="mrow"><span><b>Bekleyen e-postalar</b><small>Bugün cevap bekleyen yazışmalar</small></span><span class="ok">Hazır</span></div>
      <div class="mrow"><span><b>Mesaj asistanı</b><small>Gizli müşteri testi 10:00</small></span><span class="ok">Geçti</span></div></div>
      <p class="note-sm">Örnek ekran.</p>''',
}

def service_page(s):
    feats = ''.join('<div class="feat"><h3>' + (f'<a href="{f[2]}">{f[0]} →</a>' if len(f) > 2 else f[0]) + f'</h3><p>{f[1]}</p></div>' for f in s['features'])
    steps = ''.join(f'<div class="step"><em>{i+1}. ADIM</em><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(s['steps']))
    secs = ''.join(f'<a class="chip" href="{sec_url(k)}">{SEC[k]["icon"]} {SEC[k]["title"]}</a>' for k in s['sectors'])
    faqs = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in s['faqs'])
    others = ''.join(f'<a class="chip" href="{svc_url(o["slug"])}">{o["icon"]} {o["title"]}</a>' for o in SERVICES if o['slug'] != s['slug'])
    visual = MOCKS.get(s['mock']) if s['mock'] else ''
    steps_block = hub_service(s) if s['slug'] in HUB_SERVICES else f'''    <section class="sec soft">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Nasıl kurulur?</span><h2>Dört adımda çalışmaya başlar</h2><p>Müşterilere açılmadan önce siz deneyip onaylarsınız.</p></div>
        <div class="steps">{steps}</div>
      </div>
    </section>
'''
    hero_grid = f'''<div class="svc-hero">
          <div>
            <div class="crumbs"><a href="index.html">Ana Sayfa</a> / <a href="cozumler.html">Hizmetler</a> / {s["title"]}</div>
            <span class="eyebrow" style="margin-top:1rem">{s["icon"]} {s["title"]}</span>
            <h1>{s["h1"]}</h1>
            <p>{s["lead"]}</p>
            <div class="actions"><a class="btn btn-primary" href="demo.html">Ücretsiz demo isteyin →</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp’tan sorun</a></div>
          </div>
          <div>{visual}</div>
        </div>''' if visual else f'''<div class="svc-hero single">
          <div>
            <div class="crumbs"><a href="index.html">Ana Sayfa</a> / <a href="cozumler.html">Hizmetler</a> / {s["title"]}</div>
            <span class="eyebrow" style="margin-top:1rem">{s["icon"]} {s["title"]}</span>
            <h1>{s["h1"]}</h1>
            <p>{s["lead"]}</p>
            <div class="actions"><a class="btn btn-primary" href="demo.html">Ücretsiz demo isteyin →</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp’tan sorun</a></div>
          </div>
        </div>'''
    faq_bottom = s['slug'] == 'web-sitesi'  # sektör bölümü yok, SSS en altta (Sinan, 2026-12-04)
    body = f'''    <section class="page-hero left">
      <div class="wrap">
        {hero_grid}
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Neler yapar?</span><h2>{s["title"]} ile işinize ne katılır</h2></div>
        <div class="feat-grid">{feats}</div>
      </div>
    </section>

{steps_block}
''' + (f'''    <section class="sec">
      <div class="wrap grid2 align-start">
        <div>
          <span class="eyebrow">Kimler için?</span>
          <h2 class="h2">En çok kullanan sektörler</h2>
          <div class="chips left">{secs}</div>
        </div>
        <div>
          <span class="eyebrow">Sık sorulanlar</span>
          <div class="faq tight">{faqs}</div>
        </div>
      </div>
    </section>
''' if not faq_bottom else '') + cta(f'{s["title"]} işletmenizde nasıl çalışır, görün.', 'Bilgilerinizle hazırlanmış ücretsiz bir demo gösterelim. Satın alma zorunluluğu yok.') + f'''
    <section class="sec" style="padding-top:0">
      <div class="wrap" style="text-align:center">
        <span class="eyebrow">Diğer hizmetler</span>
        <div class="chips">{others}</div>
      </div>
    </section>
''' + (f'''    <section class="sec" style="padding-top:0">
      <div class="wrap" style="max-width:820px">
        <div class="head"><span class="eyebrow">Sık sorulanlar</span></div>
        <div class="faq tight">{faqs}</div>
      </div>
    </section>
''' if faq_bottom else '')
    return page(f'{s["title"]} | AutoNEX', s['lead'][:155], 'hizmet', '', body)

def sector_page(s):
    pains = ''.join(f'<div class="box"><h3>{t}</h3><p>{d}</p></div>' for t, d in s['pains'])
    svcs = ''.join(f'<a class="svc-link" href="{svc_url(k)}"><span class="card-ic">{SVC[k]["icon"]}</span><span><b>{SVC[k]["title"]}</b><span>{SVC[k]["menu"]}</span></span><i>→</i></a>' for k in s['services'])
    ex = ''
    if s['example']:
        cap, q, a = s['example']
        ex = f'''    <section class="sec soft">
      <div class="wrap split">
        <div><span class="eyebrow">Gerçek örnek</span><h2 class="h2">{cap}</h2><p>Asistan işletmenin kendi kurallarıyla ve kendi diliyle konuşur. Bu cevap canlı çalışan bir asistandan alınmıştır.</p></div>
        <div class="mock"><div class="mock-h"><span>Instagram</span><span class="tag">Asistan aktif</span></div><div class="msg in">{q}</div><div class="msg out">{a}</div></div>
      </div>
    </section>
'''
    others = ''.join(f'<a class="chip" href="{sec_url(o["slug"])}">{o["icon"]} {o["title"]}</a>' for o in SECTORS if o['slug'] != s['slug'])
    body = f'''    <section class="page-hero">
      <div class="wrap">
        <div class="crumbs"><a href="index.html">Ana Sayfa</a> / <a href="sektorler.html">Sektörler</a> / {s["title"]}</div>
        <span class="eyebrow" style="margin-top:1rem">{s["icon"]} {s["title"]}</span>
        <h1>{s["h1"]}</h1>
        <p>{s["lead"]}</p>
        <div class="actions" style="justify-content:center;margin-top:1.6rem"><a class="btn btn-primary" href="demo.html">Ücretsiz demo isteyin →</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp’tan sorun</a></div>
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Tanıdık geldi mi?</span><h2>Bu sektörde en çok zaman kaybettiren işler</h2></div>
        <div class="grid3">{pains}</div>
      </div>
    </section>
{ex}
    <section class="sec">
      <div class="wrap">
        <div class="head"><span class="eyebrow">Önerdiğimiz otomasyonlar</span><h2>{s["title"]} için kurduklarımız</h2><p>İhtiyacınıza göre birini veya birkaçını seçebilirsiniz.</p></div>
        <div class="svc-links">{svcs}</div>
      </div>
    </section>
''' + cta('Sektörünüze özel ücretsiz demo hazırlayalım.', 'İşletmenizin bilgileriyle çalışan bir örnek gösterelim. Bağlayıcı değil.') + f'''
    <section class="sec" style="padding-top:0">
      <div class="wrap" style="text-align:center"><span class="eyebrow">Diğer sektörler</span><div class="chips">{others}</div></div>
    </section>
'''
    return page(f'{s["title"]} için Yapay Zeka | AutoNEX', s['lead'][:155], 'sektor', '', body)

def overview_services():
    cards = ''.join(f'<a class="ov" href="{svc_url(s["slug"])}"><span class="card-ic">{s["icon"]}</span><h3>{s["title"]}</h3><p>{s["menu"]}.</p><span class="more">İncele →</span></a>' for s in SERVICES)
    body = f'''    <section class="page-hero">
      <div class="wrap">
        <div class="crumbs"><a href="index.html">Ana Sayfa</a> / Hizmetler</div>
        <h1>İşletmenize kurduğumuz otomasyonlar</h1>
        <p>Her hizmet sizin bilgileriniz ve kurallarınızla kurulur, kurulduktan sonra da düzenli olarak takip edilir. Detayları görmek için bir hizmet seçin.</p>
      </div>
    </section>
    <section class="sec" style="padding-top:2rem"><div class="wrap ov-grid">{cards}</div></section>
''' + cta('Hangisinin işinize yarayacağını birlikte belirleyelim.', '15 dakikalık görüşmede ihtiyacınızı dinler, size özel ücretsiz demo hazırlarız.')
    return page('Hizmetler | AutoNEX', 'AutoNEX hizmetleri: mesaj asistanı, WhatsApp çağrı merkezi, yapay zeka çağrı merkezi, CRM, video üretimi, sosyal medya yayını, yorum takibi, reklam, müşteri bulma, operasyon takibi ve web sitesi yapımı.', 'hizmet', '', body)

def overview_sectors():
    cards = ''.join(f'<a class="ov" href="{sec_url(s["slug"])}"><span class="card-ic">{s["icon"]}</span><h3>{s["title"]}</h3><p>{s["menu"]}.</p><span class="more">İncele →</span></a>' for s in SECTORS)
    body = f'''    <section class="page-hero">
      <div class="wrap">
        <div class="crumbs"><a href="index.html">Ana Sayfa</a> / Sektörler</div>
        <h1>Sektörünüzün diliyle konuşan otomasyonlar</h1>
        <p>Her sektörün müşterisi farklı sorar, farklı yerde zaman kaybeder. Sektörünüzü seçin, size uygun otomasyonları görün.</p>
      </div>
    </section>
    <section class="sec" style="padding-top:2rem"><div class="wrap ov-grid">{cards}<a class="ov" href="iletisim.html" style="background:var(--soft)"><span class="card-ic">➕</span><h3>Sektörünüz burada yok mu?</h3><p>Müşteriyle yazışan her işletmeye uyarlanabilir.</p><span class="more">Bize yazın →</span></a></div></section>
''' + cta('Sektörünüze özel ücretsiz demo hazırlayalım.', 'İşletmenizin bilgileriyle çalışan bir örnek gösterelim.')
    return page('Sektörler | AutoNEX', 'Güzellik, temizlik, otel, emlak, e-ticaret, içerik üreticileri ve eğitim için yapay zeka otomasyonları.', 'sektor', '', body)

# ---------- üretim ----------
def write(name, content):
    content = dark(content, name)  # tüm sayfalar koyu tema (2026-11-24)
    open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n').write(content)

LINKMAP = {'cozumler.html#mesaj': svc_url('mesaj-asistani'), 'cozumler.html#icerik': svc_url('video-icerik'), 'cozumler.html#yayin': svc_url('sosyal-medya-yayini'),
           'cozumler.html#itibar': svc_url('yorum-itibar'), 'cozumler.html#reklam': svc_url('reklam'), 'cozumler.html#satis': svc_url('satis-musteri-bulma'),
           'cozumler.html#operasyon': svc_url('operasyon-takip'), 'sektorler.html#guzellik': sec_url('guzellik-klinik'), 'sektorler.html#yerel': sec_url('temizlik-yerel-hizmet'),
           'sektorler.html#turizm': sec_url('otel-turizm'), 'sektorler.html#emlak': sec_url('emlak'), 'sektorler.html#eticaret': sec_url('eticaret'),
           'sektorler.html#icerik-uretici': sec_url('icerik-ureticileri'), 'sektorler.html#egitim': sec_url('egitim-topluluk')}
# Hukuki sayfalar şimdilik yayına alınmaz (Sinan kararı 2026-11-18). Kaynakları pages/ içinde durur.
# Geri açmak için bu kümeyi boşaltıp menü ve footer satırlarını geri ekleyin.
EXCLUDE = {'gizlilik.html', 'hizmet-sozlesmesi.html'}
n = 0
for fn in sorted(os.listdir(os.path.join(HERE, 'pages'))):
    if not fn.endswith('.html') or fn in EXCLUDE: continue
    raw = open(os.path.join(HERE, 'pages', fn), encoding='utf-8').read()
    m = re.match(r'<!--meta (.*?)-->\n', raw, re.S)
    title, desc, active, scripts = [x.strip() for x in m.group(1).split('||')]
    body = raw[m.end():].replace('{{WA}}', WA).replace('{{SERVICE_CARDS}}', ''.join(card(s) for s in SERVICES)).replace('{{HUB}}', hub_home()).replace('{{HOLO}}', holo_home())
    for k, v in LINKMAP.items(): body = body.replace(k, v)
    html = page(title, desc, active, scripts, body)
    if fn == '404.html': html = html.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n  <base href="/">', 1)  # alt dizinlerde de doğru yüklensin
    write(fn, html); n += 1
for s in SERVICES: write(svc_url(s['slug']), service_page(s)); n += 1
for s in SECTORS: write(sec_url(s['slug']), sector_page(s)); n += 1
write('cozumler.html', overview_services()); write('sektorler.html', overview_sectors()); n += 2
print('sayfa:', n)

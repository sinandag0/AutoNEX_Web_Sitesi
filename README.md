# AutoNEX Web Sitesi (autonex.net.tr)

AutoNEX’in kurumsal sitesi. Açık temalı, çok sayfalı statik site. Vercel’de `main` dalından yayınlanır.

## Yapı
- `index.html` kısa ana sayfa, `cozumler.html` hizmetler genel bakış, `hizmet-*.html` 10 hizmet sayfası, `sektorler.html` ve `sektor-*.html` 7 sektör sayfası
- `demo.html` ücretsiz demo talebi, `hakkimizda.html`, `sss.html`, `iletisim.html`
- `kvkk.html`, `gizlilik.html`, `hizmet-sozlesmesi.html` yasal TASLAKLAR (sarı alanlar doldurulmalı, avukat onayı gerekli)
- `neden-autonex.html` eski adres, `hakkimizda.html`’ye yönlenir
- `site.css` tasarım, `site.js` menü/kaydırıcı/sekmeler, `app.js` iletişim ve demo formu (mailto)
- `assets/` logo dosyaları (`logo-icon.svg`, `logo.svg`, `logo-acik-zemin.svg`)

## Sayfaları düzenleme
Kök dizindeki HTML dosyalarını elle düzenleme. Kaynaklar `_kaynak/` içinde:
- `_kaynak/veri.py` hizmet ve sektör sayfalarının içeriği
- `_kaynak/pages/*.html` diğer sayfalar
- `_kaynak/gen.py` ortak menü ve alt bilgi

Değiştirdikten sonra site klasöründe: `python _kaynak/gen.py .`

## Kurallar
- Ölçülmemiş rakam, “resmi iş ortağı” gibi doğrulanmamış iddia yazılmaz.
- Fiyat sitede yazılmaz, “size özel paket + ücretsiz demo” politikası uygulanır.
- Çalışma saatleri: ekip her gün 09:00 - 18:00, WhatsApp yapay zeka asistanı 7/24.

## Yerel önizleme
```
python -m http.server 8089
```

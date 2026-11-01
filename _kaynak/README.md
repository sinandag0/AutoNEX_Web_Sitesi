# Sayfa kaynakları

Sitedeki sayfalar buradan üretilir. Üst menü ve alt bilgi `gen.py` içinde tek yerde tanımlı.

Bir sayfanın içeriğini değiştirmek için `pages/<sayfa>.html` dosyasını düzenle, sonra site klasöründe şunu çalıştır:

```
python _kaynak/gen.py .
```

Kök dizindeki `*.html` dosyalarını elle düzenleme. Bir sonraki üretimde üzerine yazılır.
Stil `site.css`, ortak davranışlar `site.js`, demo simülatörü ve iletişim formu `app.js` içinde.

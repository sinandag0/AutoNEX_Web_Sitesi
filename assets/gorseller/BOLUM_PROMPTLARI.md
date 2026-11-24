# Bölüm arka plan görselleri: Gemini promptları

Sinan, her prompt için Gemini uygulamasında bir görsel üretip `assets/gorseller/ham/` klasörüne
**tabloda yazan adla** koyar (uzantı png, jpg, jfif, webp olabilir; Türkçe karakter ya da "(1)" gelirse
betik düzeltir). Sonra `_kaynak/gorselleri_isle.bat` dosyasına çift tıklar (ya da Barlas'a "görselleri işle" der).
Betik görseli WebP yapar (en çok 1920 px, 250 KB altı) ve sayfaları yeniden üretir. Dosyası olmayan bölüm
şık koyu degrade ile açılır, site bozulmaz. Görsellerin hepsi gelmeden de kısmen yayınlanabilir.

## Gemini'ye nasıl verilir
- Her prompt ayrı bir sohbet/üretim. Önce "ORTAK STİL" bloğunu, sonra bölüm promptunu aynı mesaja yapıştır.
- Oran 16:9 yatay. Gemini oran seçtirmiyorsa mesajın sonuna "Aspect ratio 16:9 landscape." yaz.
- Görselde yazı, harf, logo çıkarsa "Remove all text, letters, numbers and logos from the image" diyerek yeniden iste.
- İyi görsel: koyu, bir tarafta ya da ortada sakin boş alan var (metin oraya gelecek). Çok parlak/beyaz alan varsa tekrar üret.
- Stil referansı `_ornek_tasarim/` klasöründeki 5 görsel (yalnızca ilham, onları siteye koymuyoruz).

## ORTAK STİL (her promptun başına)

```
Cinematic photorealistic photograph, 16:9 wide landscape, ultra high resolution, shot on a full-frame cinema camera, shallow depth of field, symmetrical one-point perspective, volumetric light. Color palette: deep navy blue and dark indigo with electric blue, cyan and violet neon light strips, soft holographic glow. Dark, moody, low-key exposure with calm, uncluttered, low-detail negative space so overlaid website text stays readable. Futuristic AI company environment with holographic screens and abstract glowing interface panels that contain only abstract shapes, charts without labels, light lines and glowing orbs. ABSOLUTELY NO text, NO letters, NO numbers, NO logos, NO brand marks, NO watermarks, NO captions anywhere in the image. No recognizable real people or celebrities; people are generic, seen from behind, from the side or softly blurred.
```

## Görsel listesi (13 adet)

| # | Dosya adı (ham klasörüne) | Sayfa ve bölüm |
|---|---|---|
| 1 | bolum-anasayfa-01.jpg | Ana sayfa, ilk bölüm: "Yapay zeka çalışanınız, işletmeniz için hazır." |
| 2 | bolum-anasayfa-02.jpg | Ana sayfa, "Tüm otomasyonlar, tek merkezde." (3D hub) |
| 3 | bolum-anasayfa-03.jpg | Ana sayfa, "Bu sektörlerde çalışıyoruz" |
| 4 | bolum-anasayfa-04.jpg | Ana sayfa, "Müşteriniz yazar, cevap hemen gider." (üç telefon) |
| 5 | bolum-anasayfa-05.jpg | Ana sayfa, rakamlar bölümü (10 hizmet, 40+ altyapı, 48 saat, her gün izleme) |
| 6 | bolum-anasayfa-06.jpg | Ana sayfa, "Ekibinizin tekrar eden işi, otomatik." (sekmeler) |
| 7 | bolum-anasayfa-07.jpg | Ana sayfa, "Kurduğumuz sistem kendi haline bırakılmaz." (izleme, kontrol listesi) |
| 8 | bolum-anasayfa-08.jpg | Ana sayfa, "İşletmenize özel ücretsiz demo" (çağrı bölümü) |
| 9 | bolum-mesaj-01.jpg | Mesaj Asistanları sayfası, ilk bölüm: "Müşteriniz yazdığı an cevap alsın" |
| 10 | bolum-mesaj-02.jpg | Mesaj Asistanları, "Neler yapar?" |
| 11 | bolum-mesaj-03.jpg | Mesaj Asistanları, "Dört adımda çalışmaya başlar" (hub) |
| 12 | bolum-mesaj-04.jpg | Mesaj Asistanları, "Kimler için?" ve sık sorulanlar |
| 13 | bolum-mesaj-05.jpg | Mesaj Asistanları, "Nasıl çalışır, görün." (demo çağrısı) |

Not: Tüm siteye yayılırken diğer hizmet sayfaları için aynı yapıda yeni promptlar yazılır.

---

### 1. bolum-anasayfa-01.jpg  (Ana sayfa, ilk bölüm)
```
[ORTAK STİL] Wide establishing shot of a vast futuristic AI operations hall at night, seen from the entrance in perfect symmetry. Long rows of desks leading to the far end, where a huge softly glowing holographic brain-like core of light floats above the central aisle. Blue and violet light strips run along the floor and ceiling toward the vanishing point. A few silhouetted professionals work calmly at desks on both sides. The center-left of the frame is dark and quiet, with very little detail.
```

### 2. bolum-anasayfa-02.jpg  (Hub: tüm otomasyonlar)
```
[ORTAK STİL] A dark, spacious control room viewed from above and slightly behind, with a large circular glowing hologram platform in the middle: a pulsing core of light connected by thin luminous data-flow lines to eight floating translucent holographic panels arranged around it in a ring. Fine neon lines stream between the panels and the core. The panels show only abstract glowing shapes. The floor reflects the blue and violet light. The upper third and the edges of the frame are dark and calm.
```

### 3. bolum-anasayfa-03.jpg  (Sektörler)
```
[ORTAK STİL] A cinematic montage-like wide scene of a night city skyline seen through floor-to-ceiling windows from inside a dark futuristic office, with soft out-of-focus warm and neon lights of small businesses in the city (hair salon, restaurant, hotel, cleaning van, shop fronts without any signage or text). Thin glowing blue-violet data lines rise from the city lights and converge into a faint holographic network in the air. Mediterranean coastal town atmosphere. The center of the frame is dark and quiet.
```

### 4. bolum-anasayfa-04.jpg  (WhatsApp / mesajlar)
```
[ORTAK STİL] A dark modern office where abstract messages flow as glowing translucent holographic speech bubbles drifting through the air from the left side toward a calm AI core on the right. The bubbles are empty, with no text inside, only soft shapes and typing-dots-like glowing circles. A small group of Mediterranean-looking professionals is blurred in the background at their desks. Smartphone silhouettes glow faintly on the desks. The center of the frame stays dark and sparse for text.
```

### 5. bolum-anasayfa-05.jpg  (Rakamlar)
```
[ORTAK STİL] A symmetrical futuristic server and data hall with tall glass walls, rows of softly glowing blue racks receding to the vanishing point, thin violet light lines tracing across the floor, a faint holographic ring of unlabeled abstract bar and ring charts hovering far away. Extremely clean, minimal and calm. A single small silhouetted engineer stands far in the distance. The middle band of the frame is dark and nearly empty for large numbers to sit on.
```

### 6. bolum-anasayfa-06.jpg  (Sosyal medya, video, yorum, müşteri bulma)
```
[ORTAK STİL] A creative AI content studio at night: several large floating holographic panels show abstract video timelines, image grids and waveforms (shapes only, no text), as a young Turkish content creator and a small business owner watch from behind, lit by blue and violet glow. Cameras and a ring light stand softly out of focus. Light streams carry content from the panels toward distant glowing publishing nodes. The left side of the frame is dark and calm.
```

### 7. bolum-anasayfa-07.jpg  (İzleme, kontrol)
```
[ORTAK STİL] A quiet night-shift monitoring room: a wide curved wall of dark holographic dashboards with abstract glowing status lights and calm line graphs without any labels, a single professional seen from behind with a coffee cup, watching over everything. Soft cyan light pulses suggest that the system is healthy and continuously checked. A glowing shield-like hologram of light hovers faintly in the center-right distance. The left and center of the frame are dark and uncluttered.
```

### 8. bolum-anasayfa-08.jpg  (Demo çağrısı)
```
[ORTAK STİL] A warm but futuristic welcome scene: a Turkish small business owner (a hairdresser or cafe owner in their forties, face softly turned away or in profile, not identifiable) stands in a stylish shop interior at dusk, holding a tablet that casts a gentle blue-violet holographic AI panel into the air in front of them. Outside the window, neon blue and violet city bokeh. Inviting, hopeful mood, still dark and cinematic. The center-left of the frame is calm and low-detail for a call-to-action box.
```

### 9. bolum-mesaj-01.jpg  (Mesaj Asistanları, ilk bölüm)
```
[ORTAK STİL] A dark futuristic customer-support floor where a river of glowing holographic chat bubbles (empty, no text) flows through the air above desks, instantly turning into answering bubbles that fly back out. Instagram-like and WhatsApp-like rounded shapes only as abstract soft glows, no logos. A couple of professionals chat calmly in the soft-focus background. The left half of the frame is dark and quiet for a headline.
```

### 10. bolum-mesaj-02.jpg  (Neler yapar?)
```
[ORTAK STİL] Close cinematic detail of a glass desk in a dark office: a smartphone lying on it projects a small holographic panel with abstract glowing tiles (price list, clock, location pin drawn only as pure light shapes, no text), next to a steaming tea glass. In the blurred background, an AI core of blue light hums softly. Shallow depth of field, intimate mood. The upper half and the left of the frame are dark and uncluttered.
```

### 11. bolum-mesaj-03.jpg  (Dört adımda kurulum)
```
[ORTAK STİL] A symmetrical futuristic corridor of four glowing arches that become gradually brighter toward the end, like four stages of a journey, with a glowing blue-violet core of light at the far end. Thin data-flow lines run along the floor and connect the arches. A single silhouetted person walks calmly toward the light, seen from behind and small in the frame. The middle and edges are dark and calm.
```

### 12. bolum-mesaj-04.jpg  (Kimler için?)
```
[ORTAK STİL] A triptych-like wide scene inside one dark futuristic space: on the left a salon chair with a faint holographic panel above it, in the middle a restaurant table with a soft glowing table-top hologram, on the right a cleaning team's cart and tablet casting a blue-violet panel. Generic Mediterranean businesses, no signs, no text. Everything is softly lit by blue and violet neon, with large dark negative space in the center and top.
```

### 13. bolum-mesaj-05.jpg  (Demo çağrısı)
```
[ORTAK STİL] A confident, calm closing scene: a Turkish business owner seen from behind in a dark modern shop, looking at a large floating holographic AI assistant panel that shows gentle abstract chat bubbles (no text) and a glowing core. The shop window reflects violet and blue city lights. Hopeful, premium, cinematic mood. The center-left of the frame is dark and low-detail for a call-to-action box.
```
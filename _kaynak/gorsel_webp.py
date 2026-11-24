"""assets/gorseller/ham/* -> assets/gorseller/<ad>.webp (en cok 1920 px, ~250 KB alti).
"sayfa-" ile baslayan gorseller icin ayrica mobil surum <ad>-m.webp (900 px, ~90 KB alti) uretilir.

Desteklenen uzantilar: png, jpg, jpeg, jfif, webp, bmp (ve .png.jfif gibi cift uzantilar).
Ad normallestirilir: kucuk harf, Turkce karakter -> ASCII, bosluk/altcizgi -> tire,
"(1)" gibi kopya eklentileri atilir. Orn: "Sayfa Index (1).png.jfif" -> sayfa-index.webp
Sonunda eksik sayfa gorsellerini listeler ve sayfalari yeniden uretir (gen.py), boylece
sadece dosyasi olan sayfalar gorsele baglanir.

Kullanim (site klasorunden):  python _kaynak/gorsel_webp.py
"""
import os, io, re, sys, subprocess
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(H, '..'))
RAW = os.path.join(SITE, 'assets', 'gorseller', 'ham')
OUT = os.path.join(SITE, 'assets', 'gorseller')
EXTS = ('.png', '.jpg', '.jpeg', '.jfif', '.webp', '.bmp')
LIMIT = 250_000
LIMIT_M = 90_000
TR = str.maketrans('çğıöşüâîûÇĞİÖŞÜÂÎÛ', 'cgiosuaiuCGIOSUAIU')


def normalize(fname):
    n = fname
    # cift uzanti: "ad.png.jfif" -> once sondan uzantilari at
    while True:
        base, ext = os.path.splitext(n)
        if ext.lower() in EXTS or ext.lower() in ('.jpe', '.gif'): n = base
        else: break
    n = n.translate(TR).lower()
    n = re.sub(r'\s*\(\d+\)\s*$', '', n)          # "(1)" kopya eki
    n = re.sub(r'[\s_]+', '-', n)
    n = re.sub(r'[^a-z0-9-]', '', n)
    n = re.sub(r'-{2,}', '-', n).strip('-')
    return n


def main():
    os.makedirs(RAW, exist_ok=True)
    yapilan = []
    for f in sorted(os.listdir(RAW)):
        if os.path.splitext(f)[1].lower() not in EXTS: continue
        ad = normalize(f)
        if not ad: print('ATLANDI (ad bos):', f); continue
        try: im = Image.open(os.path.join(RAW, f)).convert('RGB')
        except Exception as e: print('ATLANDI (acilamadi):', f, e); continue
        for suffix, genislik, limit in (('', 1920, LIMIT), ('-m', 900, LIMIT_M)):
            if suffix and not ad.startswith('sayfa-'): continue
            k = im
            if k.width > genislik: k = k.resize((genislik, round(k.height * genislik / k.width)), Image.LANCZOS)
            for q in (82, 74, 66, 58, 50, 42, 34, 28, 22):
                b = io.BytesIO(); k.save(b, 'WEBP', quality=q, method=6)
                if b.tell() <= limit: break
            open(os.path.join(OUT, ad + suffix + '.webp'), 'wb').write(b.getvalue())
            print(f'{f} -> {ad}{suffix}.webp', k.size, b.tell() // 1024, 'KB (kalite', q, ')')
        yapilan.append(ad)
    sys.path.insert(0, H)
    from hub import tum_sayfa_gorselleri
    beklenen = tum_sayfa_gorselleri()
    eksik = [a for a in beklenen if not os.path.exists(os.path.join(OUT, a + '.webp'))]
    print('\nSayfa gorselleri: %d/%d hazir' % (len(beklenen) - len(eksik), len(beklenen)))
    if eksik: print('Eksik (ham klasorune koyun):', ', '.join(eksik))
    subprocess.run([sys.executable, os.path.join(H, 'gen.py'), '.'], cwd=SITE, check=False)


if __name__ == '__main__': main()
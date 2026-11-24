"""assets/gorseller/ham/* -> assets/gorseller/<ad>.webp (en cok 1920 px, ~250 KB alti).

Desteklenen uzantilar: png, jpg, jpeg, jfif, webp, bmp (ve .png.jfif gibi cift uzantilar).
Ad normallestirilir: kucuk harf, Turkce karakter -> ASCII, bosluk/altcizgi -> tire,
"(1)" gibi kopya eklentileri atilir. Orn: "Bölüm Anasayfa 01 (1).png.jfif" -> bolum-anasayfa-01.webp
Sonunda eksik bolum gorsellerini listeler ve sayfalari yeniden uretir (gen.py), boylece
sadece dosyasi olan bolumler sayfaya baglanir.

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
        if im.width > 1920: im = im.resize((1920, round(im.height * 1920 / im.width)), Image.LANCZOS)
        for q in (82, 74, 66, 58, 50, 42, 34, 28):
            b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6)
            if b.tell() <= LIMIT: break
        open(os.path.join(OUT, ad + '.webp'), 'wb').write(b.getvalue())
        yapilan.append(ad); print(f'{f} -> {ad}.webp', im.size, b.tell() // 1024, 'KB (kalite', q, ')')
    sys.path.insert(0, H)
    from hub import BOLUM_GORSEL
    beklenen = [a for liste in BOLUM_GORSEL.values() for a in liste if a]
    eksik = [a for a in beklenen if not os.path.exists(os.path.join(OUT, a + '.webp'))]
    print('\nBolum gorselleri: %d/%d hazir' % (len(beklenen) - len(eksik), len(beklenen)))
    if eksik: print('Eksik (ham klasorune koyun):', ', '.join(eksik))
    subprocess.run([sys.executable, os.path.join(H, 'gen.py'), '.'], cwd=SITE, check=False)


if __name__ == '__main__': main()
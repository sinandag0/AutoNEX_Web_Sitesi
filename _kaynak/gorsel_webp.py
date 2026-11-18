"""assets/gorseller/ham/*.png|jpg|webp -> assets/gorseller/<ad>.webp (en çok 1920 px, ~200 KB altı)."""
import os, io
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, '..', 'assets', 'gorseller', 'ham'); OUT = os.path.join(H, '..', 'assets', 'gorseller')
for f in sorted(os.listdir(RAW)):
    n, ext = os.path.splitext(f)
    if ext.lower() not in ('.png', '.jpg', '.jpeg', '.webp'): continue
    im = Image.open(os.path.join(RAW, f)).convert('RGB')
    if im.width > 1920: im = im.resize((1920, round(im.height * 1920 / im.width)), Image.LANCZOS)
    for q in (82, 74, 66, 58, 50, 42, 34):
        b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6)
        if b.tell() <= 200_000: break
    open(os.path.join(OUT, n + '.webp'), 'wb').write(b.getvalue()); print(n, im.size, b.tell() // 1024, 'KB')

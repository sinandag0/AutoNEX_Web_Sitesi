"""Hero arka plan görsellerini Gemini ile üretir (anahtar .gemini/.env, asla yazdırılmaz).
Kullanım: python _kaynak/gorsel_uret.py [model]   Ham PNG: assets/gorseller/ham/<ad>.png
Sonra: python _kaynak/gorsel_webp.py  (WebP'ye çevirir)"""
import os, sys, json, base64, urllib.request, urllib.error
from gorsel_promptlar import PROMPTS
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets', 'gorseller', 'ham')
key = ''
for l in open(os.path.join(os.path.expanduser('~'), '.gemini', '.env'), encoding='utf-8'):
    if l.startswith('GEMINI_API_KEY='): key = l.split('=', 1)[1].strip().strip('"')
model = sys.argv[1] if len(sys.argv) > 1 else 'gemini-2.5-flash-image'
os.makedirs(OUT, exist_ok=True)
for name, p in PROMPTS.items():
    dst = os.path.join(OUT, name + '.png')
    if os.path.exists(dst): continue
    body = json.dumps({'contents': [{'parts': [{'text': p}]}], 'generationConfig': {'responseModalities': ['IMAGE']}}).encode()
    req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent', data=body,
                                 headers={'Content-Type': 'application/json', 'x-goog-api-key': key})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=180))
        for part in d['candidates'][0]['content']['parts']:
            if 'inlineData' in part:
                open(dst, 'wb').write(base64.b64decode(part['inlineData']['data'])); print('OK', name); break
        else: print('GORSEL YOK', name)
    except urllib.error.HTTPError as ex:
        print('HATA', name, ex.code, ex.read().decode()[:300].replace(key, '***')); 
        if ex.code in (403, 429, 400): break

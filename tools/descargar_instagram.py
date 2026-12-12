"""Descarga todas las imágenes y vídeos de data/instagram-full.json en assets/ig/{posts,reels,hl}"""
import json, os, re, urllib.request, concurrent.futures as cf
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
d = json.load(open(os.path.join(R, 'data', 'instagram-full.json'), encoding='utf-8'))
T = []
for c, p in d['posts'].items():
    for i, it in enumerate(p['items'], 1):
        if it.get('img'): T.append((it['img'], f'assets/ig/posts/{c}_{i:02d}.jpg'))
        if it.get('vid'): T.append((it['vid'], f'assets/ig/reels/{c}_{i:02d}.mp4'))
for hid, h in d['highlights'].items():
    slug = re.sub(r'[^a-z]+', '-', h['title'].lower().encode('ascii', 'ignore').decode()).strip('-') or 'hl'
    for i, it in enumerate(h['items'], 1):
        if it.get('img'): T.append((it['img'], f'assets/ig/hl/{slug}_{i:02d}.jpg'))
        if it.get('vid'): T.append((it['vid'], f'assets/ig/hl/{slug}_{i:02d}.mp4'))
for u in d['profile'].get('pic', [])[:1]: T.append((u, 'assets/ig/perfil.jpg'))
def bajar(t):
    u, p = t; p = os.path.join(R, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.exists(p) and os.path.getsize(p): return 'ya'
    try:
        b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 Chrome/130'}), timeout=90).read()
        open(p, 'wb').write(b); return 'ok'
    except Exception as e: return 'ERR %s %s' % (p, e)
res = {}
with cf.ThreadPoolExecutor(10) as ex:
    for s in ex.map(bajar, T):
        k = s.split()[0]; res[k] = res.get(k, 0) + 1
        if k == 'ERR': print(s)
print(res, 'de', len(T))

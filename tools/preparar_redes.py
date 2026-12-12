"""Miniaturas de Instagram (primera imagen de cada post) e historias destacadas optimizadas + data/redes.json"""
import json, os, glob, re
from PIL import Image, ImageOps
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); P = lambda *a: os.path.join(R, *a)
d = json.load(open(P('data/instagram-full.json'), encoding='utf-8'))
os.makedirs(P('assets/img/ig'), exist_ok=True); os.makedirs(P('assets/img/hl'), exist_ok=True)
posts = sorted(d['posts'].values(), key=lambda p: -p['t'])
out = {'posts': [], 'hl': []}
for p in posts:
    src = P('assets/ig/posts', p['code'] + '_01.jpg')
    if not os.path.exists(src): continue
    im = ImageOps.fit(Image.open(src).convert('RGB'), (480, 480), Image.LANCZOS, centering=(.5, .4))
    im.save(P('assets/img/ig', p['code'] + '.webp'), 'WEBP', quality=76)
    out['posts'].append({'c': p['code'], 't': p['t'], 'reel': p['product'] == 'clips', 'n': len(p['items']), 'cap': p['cap'][:160]})
orden = ['precios', 'pestaas', 'diseo-de-cejas', 'lifting-diseo', 'labios', 'clientes', 'estudios', 'cuidados-post', 'ubicacin', 'cejas']
titulos = {}
for hid, h in d['highlights'].items():
    slug = re.sub(r'[^a-z]+', '-', h['title'].lower().encode('ascii', 'ignore').decode()).strip('-')
    titulos[slug] = h['title']
for slug in orden:
    fs = sorted(glob.glob(P('assets/ig/hl', slug + '_*.jpg')))
    if slug in ('pestaas', 'diseo-de-cejas', 'lifting-diseo'): fs = fs[:14]
    items = []
    for f in fs:
        b = os.path.basename(f)[:-4]
        im = Image.open(f).convert('RGB'); im.thumbnail((720, 1280))
        im.save(P('assets/img/hl', b + '.webp'), 'WEBP', quality=74); items.append('assets/img/hl/' + b + '.webp')
    out['hl'].append({'id': slug, 't': titulos.get(slug, slug), 'items': items})
json.dump(out, open(P('data/redes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(out['posts']), 'posts;', [(h['t'], len(h['items'])) for h in out['hl']])

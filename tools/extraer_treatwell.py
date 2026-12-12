"""Descarga la ficha pública de Treatwell y guarda carta, reseñas, imágenes en data/treatwell.json"""
import json, re, urllib.request, os, html
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
url = 'https://www.treatwell.es/establecimiento/jen-bustamante-studio/'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130 Safari/537.36', 'Accept-Language': 'es-ES'})
t = urllib.request.urlopen(req, timeout=60).read().decode('utf-8')
m = re.search(r'window\.__state__ = (\{.*?\});?\s*</script>', t, re.S)
st = json.loads(m.group(1))
v = st['venue']['venue']
def clean(s):
    s = html.unescape(s or '').replace("'''", '')
    s = re.sub(r'<br\s*/?>', '\n', s)
    return re.sub(r'[ \t]+', ' ', s).strip()
grupos = []
for g in v['menu']['menuGroups']:
    items = []
    for mi in g['menuItems']:
        d = mi['data']
        pr = d.get('priceRange') or {}
        opts = [{'id': o['id'], 'nombre': o.get('name'), 'precio': (o.get('priceRange') or {}).get('minFullPriceAmount'),
                 'oferta': (o.get('priceRange') or {}).get('minSalePriceAmount'),
                 'min': (o.get('durationRange') or {}).get('minDurationMinutes')}
                for og in d.get('optionGroups', []) for o in og.get('options', [])]
        items.append({'id': d['id'], 'nombre': d['name'], 'desc': clean(d.get('description')),
                      'precio': pr.get('minFullPriceAmount'), 'precio_max': pr.get('maxFullPriceAmount'),
                      'oferta': pr.get('minSalePriceAmount'),
                      'min': d['durationRange']['minDurationMinutes'], 'max': d['durationRange']['maxDurationMinutes'],
                      'opciones': opts})
    grupos.append({'id': g['id'], 'nombre': g['name'], 'items': items})
imgs = [max(i['uris'].items(), key=lambda kv: int(kv[0].split('x')[0]))[1] for i in v.get('images', [])]
port = [max(p['uris'].items(), key=lambda kv: int(kv[0].split('x')[0]))[1] for e in v['employees'] for p in e.get('portfolioImages', [])]
out = {'venueId': v['id'], 'nombre': v['name'], 'telefono': v['contact'], 'direccion': v['location']['address'],
       'rating': v['rating'], 'horario': v.get('openingHours'), 'descripcion': clean(v.get('description')),
       'reviews': v.get('reviews'), 'imagenes': imgs, 'portfolio': port, 'grupos': grupos,
       'marcas': [b.get('name') for b in v.get('productBrands', [])],
       'amenities': v.get('amenityGroups')}
json.dump(out, open(os.path.join(R, 'data', 'treatwell.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(grupos), sum(len(g['items']) for g in grupos), 'servicios;', len(imgs), 'imgs;', len(port), 'portfolio')

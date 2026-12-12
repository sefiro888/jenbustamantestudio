"""Uso: python bajar.py carpeta_destino prefijo url1 url2 ...  (descarga con UA de navegador)"""
import sys, os, urllib.request
d, pre, urls = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(d, exist_ok=True)
for i, u in enumerate(urls, 1):
    p = os.path.join(d, '%s%02d.jpg' % (pre, i))
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0) Chrome/130', 'Referer': 'https://www.treatwell.es/'}), timeout=60).read()
        open(p, 'wb').write(r); print(p, len(r))
    except Exception as e: print('ERR', u, e)

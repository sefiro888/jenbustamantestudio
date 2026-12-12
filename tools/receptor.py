"""Receptor local: guarda en data/ lo que el navegador envía por POST /guardar?f=nombre.json"""
import http.server, os, urllib.parse
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
class H(http.server.BaseHTTPRequestHandler):
    def _c(self):
        self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
    def do_OPTIONS(self):
        self.send_response(204); self._c(); self.end_headers()
    def do_GET(self):
        page = b"""<!doctype html><meta charset=utf-8><title>receptor</title><body style='font:20px sans-serif'><p id=s>esperando datos...</p><script>
window.addEventListener('message', async e => { const {f, data} = e.data || {}; if(!f) return;
 const r = await fetch('/guardar?f=' + encodeURIComponent(f), {method:'POST', body: data});
 document.getElementById('s').textContent += ' | ' + f + ': ' + await r.text(); if(e.source) e.source.postMessage({ok:f}, '*'); });
if (window.opener) window.opener.postMessage({ready:1}, '*');
</script>"""
        self.send_response(200); self.send_header('Content-Type', 'text/html'); self.end_headers(); self.wfile.write(page)
    def do_POST(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        f = os.path.basename(q.get('f', ['x.json'])[0])
        n = int(self.headers.get('Content-Length', 0)); b = self.rfile.read(n)
        open(os.path.join(R, f), 'wb').write(b)
        self.send_response(200); self._c(); self.end_headers(); self.wfile.write(b'ok %d' % n)
http.server.HTTPServer(('127.0.0.1', 8765), H).serve_forever()

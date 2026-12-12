"""Genera las imágenes de vista previa (WhatsApp, Facebook…) en assets/img/og/ con Edge sin ventana."""
import os, subprocess, sys, html
from pathlib import Path
sys.path.insert(0, os.path.dirname(__file__))
from servicios import SERVICIOS
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
OUT = RAIZ / 'assets/img/og'; OUT.mkdir(parents=True, exist_ok=True)
TMP = RAIZ / 'tools/_og_tmp'; TMP.mkdir(exist_ok=True)
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
FUENTES = 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Montserrat:wght@400;500&family=Pinyon+Script&display=block'

def plantilla(foto, titulo, script, linea, pos='50% 20%'):
    a = (RAIZ / 'assets/img').as_uri()
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link href="{FUENTES}" rel="stylesheet"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#0d0b08;font-family:Montserrat,sans-serif;color:#f2e8d5;position:relative}}
.fondo{{position:absolute;inset:0;background:linear-gradient(rgba(12,10,8,.86),rgba(12,10,8,.9)),url({a}/marmol-h.webp) center/cover}}
.foto{{position:absolute;top:0;right:0;width:640px;height:630px;background:url({a}/hero/{foto}) {pos}/cover;-webkit-mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.55) 18%,#000 42%)}}
.foto::after{{content:"";position:absolute;inset:0;display:none}}
.marco{{position:absolute;inset:26px;border:1px solid rgba(239,217,154,.45);z-index:3}}
.txt{{position:absolute;z-index:4;left:78px;top:0;bottom:0;width:640px;display:flex;flex-direction:column;justify-content:center}}
.logo{{width:118px;height:118px;margin-bottom:26px;filter:drop-shadow(0 6px 18px rgba(0,0,0,.6))}}
.oro{{background:linear-gradient(110deg,#a47a32,#f2dc9a 35%,#b8893a 60%,#f6e6b0 85%,#a47a32);-webkit-background-clip:text;background-clip:text;color:transparent}}
.script{{font-family:'Pinyon Script';font-size:60px;line-height:1.15;padding:0 10px 6px 0}}
h1{{font-family:'Cormorant Garamond';font-weight:500;font-size:{68 if len(titulo) < 22 else 56}px;line-height:1.02;margin:2px 0 22px;color:#fbf5e8}}
.linea{{font-size:15px;letter-spacing:.32em;text-transform:uppercase;color:#d9c08a;display:flex;align-items:center;gap:16px}}
.linea::before{{content:"";width:46px;height:1px;background:#c9a24a}}
.pie{{margin-top:34px;font-size:17px;letter-spacing:.08em;color:#cfc5b4}}
.pie b{{color:#efd99a;font-weight:500}}
</style></head><body><div class="fondo"></div><div class="foto"></div><div class="marco"></div>
<div class="txt"><img class="logo" src="{a}/logo-jb.webp"><span class="script oro">{html.escape(script)}</span><h1>{html.escape(titulo)}</h1>
<span class="linea">{html.escape(linea)}</span><p class="pie">★★★★★ <b>4,9</b> Treatwell · <b>5,0</b> Google · Sagrada Família, Barcelona</p></div></body></html>'''

def render(nombre, *args, **kw):
    f = TMP / f'{nombre}.html'; f.write_text(plantilla(*args, **kw), encoding='utf-8')
    png = TMP / f'{nombre}.png'
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--virtual-time-budget=6000', '--window-size=1200,630', f'--screenshot={png}', f.as_uri()],
                   check=True, capture_output=True)
    Image.open(png).convert('RGB').crop((0, 0, 1200, 630)).save(OUT / f'{nombre}.jpg', quality=84, optimize=True, progressive=True)
    print('✓', nombre, (OUT / f'{nombre}.jpg').stat().st_size // 1024, 'KB')

if __name__ == '__main__':
    render('inicio', 'jen.webp', 'Jen Bustamante Studio', 'Resalta tu esencia', 'Cejas · Pestañas · Micropigmentación', '50% 12%')
    for s in SERVICIOS:
        render(s['slug'], s['hero'].split('/')[-1], s['nombre'], 'Jen Bustamante Studio', 'Reserva online · Barcelona')
    for f in TMP.iterdir(): f.unlink()
    TMP.rmdir()

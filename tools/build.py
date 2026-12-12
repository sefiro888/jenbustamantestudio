"""Generador estático de la web de Jen Bustamante Studio.
Uso: python -X utf8 tools/build.py   → escribe los .html en la raíz del proyecto."""
import json, os, re, html, datetime
from carta import CARTA, POR_K
from servicios import SERVICIOS, POR_SLUG

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = lambda *a: os.path.join(R, *a)
e = lambda s: html.escape(str(s), quote=True)
existe = lambda rel: os.path.exists(P(rel))
import time
V = str(int(time.time()))

# ---------------------------------------------------------------- datos del negocio
WA = '34635891097'
TEL = '635 89 10 97'
DIR = 'Carrer dels Castillejos, 265 · 08013 Barcelona'
IG = 'https://www.instagram.com/jenbustamantestudio/'
FB = 'https://www.facebook.com/jenbustamantestudio/'
TK = 'https://www.tiktok.com/@jenbustamantestudio'
TW = 'https://www.treatwell.es/establecimiento/jen-bustamante-studio/'
GM = 'https://www.google.com/maps/search/?api=1&query=Jen+Bustamante+Studio+Carrer+dels+Castillejos+265+Barcelona'
MAPA = 'https://maps.google.com/maps?q=Carrer%20dels%20Castillejos%20265%2C%2008013%20Barcelona&z=16&output=embed'
def wa(txt='¡Hola Jen! 👋 Me gustaría información para reservar una cita.'):
    from urllib.parse import quote
    return f'https://wa.me/{WA}?text={quote(txt)}'
HORARIO = [(1, 'Lunes', '11:00 – 19:00'), (2, 'Martes', '10:00 – 19:00'), (3, 'Miércoles', '10:00 – 19:00'), (4, 'Jueves', '10:00 – 19:00'),
           (5, 'Viernes', '10:00 – 19:00'), (6, 'Sábado', '11:00 – 15:00'), (0, 'Domingo', 'Cerrado')]

RESENAS = [
 ('Ana', 'Diseño de cejas', 'Me encanta cómo te deja las cejas Jennifer, además de su amabilidad y profesionalidad.'),
 ('Luz', 'Limpieza facial y lifting', 'La limpieza facial me encantó y el lifting de pestañas, espectacular. Recomendada al máximo.'),
 ('Clienta verificada', 'Diseño de cejas con hilo', 'Jennifer me hizo un diseño de cejas perfecto y adaptado a mis facciones.'),
 ('Clienta verificada', 'Lifting coreano', 'Estoy encantadísima con el lifting de pestañas coreano. He encontrado mi nuevo sitio de confianza.'),
 ('Clienta verificada', 'Extensiones', 'Jen es una profesional muy detallista. Un servicio totalmente personalizado.'),
 ('Clienta verificada', 'Extensiones de pestañas', 'Me deja las pestañas como nunca nadie lo había conseguido.'),
 ('Clienta verificada', 'Facial con Dermapen', 'Jennifer es la mejor en tratamientos faciales con Dermapen y depilación con hilo.'),
 ('Clienta verificada', 'Micropigmentación', 'Me hizo una micropigmentación y es muy detallista. ¡Encantada!'),
 ('Clienta verificada', 'Extensiones', 'Quedé encantada con mis extensiones.'),
 ('Clienta verificada', 'Lifting de pestañas', 'Todo genial. Lugar acogedor y limpio, y un trato maravilloso.'),
 ('Clienta verificada', 'Tratamiento facial', 'Con casi 8 meses de embarazo me trató con un cuidado y una delicadeza increíbles.'),
 ('Clienta verificada', 'Ubicación', 'La ubicación del centro es de 10, al lado de la Sagrada Família.'),
]

PACKS = [('Lifting de pestañas<br>+ laminado de cejas', 79, 'lifting-laminado'), ('Pestañas clásicas<br>+ laminado de cejas', 89, None),
         ('Pestañas 2D o 3D<br>+ laminado de cejas', 99, None), ('Full volumen<br>+ diseño de cejas + henna', 99, None)]

AD = {  # antes/después reales publicados por Jen
 'labios1': ('Micropigmentación de labios', 'Color y definición', 'micropigmentacion-de-labios', 'h'),
 'cejas1': ('Diseño de cejas', 'Forma y armonía', 'diseno-de-cejas-con-hilo', ''),
 'pestanas1': ('Extensiones de pestañas', 'Clásicas pelo a pelo', 'extensiones-de-pestanas', 'h'),
 'powder': ('Powder brows', 'Recién hecho · PhiBrows', 'micropigmentacion-de-cejas', ''),
}

REDES = json.load(open(P('data/redes.json'), encoding='utf-8'))
IGD = json.load(open(P('data/instagram-full.json'), encoding='utf-8'))
CAPS = {p['code']: p['cap'] for p in IGD['posts'].values()}

# ---------------------------------------------------------------- iconos
def ico(n, cls=''):
    paths = {
     'ojo': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
     'pluma': '<path d="M20 4C9 4 5 10 4 20M20 4c0 8-5 12-12 12M14 8l-4 4"/>',
     'escudo': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
     'sol': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/>',
     'gota': '<path d="M12 3s7 7.5 7 12a7 7 0 0 1-14 0c0-4.5 7-12 7-12z"/>',
     'reloj': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
     'compas': '<circle cx="12" cy="5" r="2"/><path d="M11 7L6 21M13 7l5 14M7.5 16h9"/>',
     'hoja': '<path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15z"/><path d="M5 19l8-8"/>',
     'brillo': '<path d="M12 3l1.8 5.4L19 10l-5.2 1.6L12 17l-1.8-5.4L5 10l5.2-1.6L12 3z"/><path d="M19 16l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>',
     'peine': '<path d="M4 8h16v3H4z"/><path d="M6 11v7M9 11v7M12 11v7M15 11v7M18 11v7"/>',
     'lupa': '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
     'medalla': '<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>',
     'beso': '<path d="M3 12c2-3 5-4 7-3 1 .5 1.5.5 2 0 2-1 5 0 7 3-2 3-5 5-8 5s-6-2-8-5z"/><path d="M3 12h18"/>',
     'mano': '<path d="M7 11V5a1.5 1.5 0 0 1 3 0v5M10 10V4a1.5 1.5 0 0 1 3 0v6M13 10V5a1.5 1.5 0 0 1 3 0v6M16 11V8a1.5 1.5 0 0 1 3 0v6c0 4-3 7-7 7s-6-2-8-6l-1-3a1.5 1.5 0 0 1 2.6-1.4L7 13"/>',
     'corazon': '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z"/>',
     'flecha': '<path d="M5 12h14M13 6l6 6-6 6"/>',
     'cesta': '<path d="M5 8h14l-1.2 11.2a2 2 0 0 1-2 1.8H8.2a2 2 0 0 1-2-1.8L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
     'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
     'tel': '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
     'metro': '<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M8 21l2-4M16 21l-2-4M5 11h14"/><circle cx="9" cy="14" r=".5"/><circle cx="15" cy="14" r=".5"/>',
     'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
     'tarjeta': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
     'candado': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    }
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[n]}</svg>'

IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".9" fill="currentColor"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8.5V6.8c0-.8.5-1 1-1h2.3V2.1L14.2 2C10.9 2 10 4.4 10 6.4v2.1H7.5V12H10v10h4V12h3l.5-3.5H14z"/></svg>'
TK_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.3v12.4a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.5a6 6 0 1 0 5.1 5.9V9.1a7.6 7.6 0 0 0 4.5 1.4V7.2a4.4 4.4 0 0 1-3.4-1.4z"/></svg>'
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5 0a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>'
G_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3zM12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22zM6.4 14a6 6 0 0 1 0-3.9V7.5H3.1a10 10 0 0 0 0 9zM12 6c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3.1 7.5L6.4 10C7.2 7.8 9.4 6 12 6z"/></svg>'

def redes_color(cls='redes-color', txt=False):
    items = [('ig', IG, IG_SVG, 'Instagram'), ('fb', FB, FB_SVG, 'Facebook'), ('tk', TK, TK_SVG, 'TikTok'), ('wa', wa(), WA_SVG, 'WhatsApp')]
    return f'<div class="{cls}">' + ''.join(f'<a class="rc {k}" href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">{svg}{"<span>" + n + "</span>" if txt else ""}</a>' for k, u, svg, n in items) + '</div>'

def monograma(cls='', id_=''):
    """Monograma JB dentro de un aro, recreado en vectores a partir del logo."""
    return f'''<svg class="{cls}" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="92" fill="none" stroke="url(#gOro)" stroke-width="2.4"/><circle cx="100" cy="100" r="84" fill="none" stroke="url(#gOro)" stroke-width=".7" opacity=".7"/>
<text x="100" y="128" text-anchor="middle" font-family="Cormorant Garamond, Georgia, serif" font-size="92" font-weight="500" fill="url(#gOro)" letter-spacing="-6">JB</text></svg>'''

DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="gOro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8a6a2e"/><stop offset=".3" stop-color="#ecd38f"/><stop offset=".52" stop-color="#b58b3c"/><stop offset=".76" stop-color="#f4e3a9"/><stop offset="1" stop-color="#9c7a37"/></linearGradient></defs></svg>'''

def veta(estilo, w, h, d):
    return f'<svg class="veta" style="{estilo}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true"><path d="{d}"/></svg>'
VETA1 = 'M0 40 C120 60 180 20 260 70 S420 150 520 120 S700 40 820 90'
VETA2 = 'M0 120 C80 80 160 140 240 100 S380 20 460 60 S600 160 700 110'

def img_g(nombre):
    p = f'assets/img/g/{nombre}.webp'
    return p if existe(p) else None

# ---------------------------------------------------------------- plantilla
FUENTES = 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@300;400;500;600;700&family=Pinyon+Script&display=swap'

# Dirección pública de la web (cambiar si se pasa a dominio propio)
BASE = 'https://sefiro888.github.io/jenbustamantestudio/'

def head(titulo, desc, og='assets/img/og/inicio.jpg', extra='', og_desc=None):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0e0c0a">
<link rel="canonical" href="{BASE}__PAGINA__">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="Jen Bustamante Studio">
<meta property="og:url" content="{BASE}__PAGINA__">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(og_desc or desc)}">
<meta property="og:image" content="{BASE}{og}?v={V}"><meta property="og:image:secure_url" content="{BASE}{og}?v={V}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(titulo)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(titulo)}"><meta name="twitter:description" content="{e(og_desc or desc)}"><meta name="twitter:image" content="{BASE}{og}?v={V}">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FUENTES}">
<link rel="stylesheet" href="assets/css/estilo.css?v={V}">
{extra}
</head>
<body>
{DEFS}'''

def nav(activo=''):
    mega = ''.join(f'<a href="{s["slug"]}.html"><img src="{s["hero"]}" alt="" loading="lazy"><span><b>{e(s["nombre"])}</b><small>{e(s["menu"])}</small></span></a>' for s in SERVICIOS)
    sub = ''.join(f'<a href="{s["slug"]}.html">{e(s["nombre"])}</a>' for s in SERVICIOS)
    A = lambda h, t: f'<a href="{h}" class="{"activo" if activo == h else ""}">{t}</a>'
    return f'''<header class="top">
 <div class="wrap barra">
  <a class="marca" href="index.html" aria-label="Jen Bustamante Studio, inicio"><img src="assets/img/logo-jb-160.webp" alt="Logotipo Jen Bustamante Studio" width="160" height="160"><span><b>JEN BUSTAMANTE</b><small>Studio · Barcelona</small></span></a>
  <nav class="menu" aria-label="Principal">
   <div class="desp"><button aria-haspopup="true">Tratamientos</button><div class="mega">{mega}</div></div>
   {A("antes-y-despues.html", "Antes y después")}{A("sobre-jen.html", "Sobre Jen")}{A("galeria.html", "Galería")}{A("cuidados.html", "Cuidados")}{A("contacto.html", "Contacto")}
  </nav>
  <div class="acciones">
   {redes_color('redes-color nav-redes')}
   <a class="btn btn-oro" href="reservar.html">Reservar</a>
   <button class="cesta-btn" data-abrir-cesta aria-label="Ver tu reserva">{ico("cesta")}<i>0</i></button>
   <button class="hamb" aria-label="Abrir menú"><span></span><span></span><span></span></button>
  </div>
 </div>
</header>
<div class="movil" aria-label="Menú móvil">
 <div class="mv-cab"><img src="assets/img/logo-jb-160.webp" alt="" width="58" height="58"><span class="script">Resalta tu esencia</span></div>
 <nav class="mv-links">
  <a href="index.html"><i>01</i>Inicio</a>
  <details class="mv-trat"><summary><i>02</i>Tratamientos <small>10</small><b class="mv-mas"></b></summary><div class="sub">{sub}<a class="ver-todos" href="servicios.html">Ver todos los tratamientos →</a></div></details>
  <a href="antes-y-despues.html"><i>03</i>Antes y después</a>
  <a href="sobre-jen.html"><i>04</i>Sobre Jen</a>
  <a href="galeria.html"><i>05</i>Galería</a>
  <a href="cuidados.html"><i>06</i>Cuidados</a>
  <a href="contacto.html"><i>07</i>Contacto</a>
 </nav>
 <div class="mv-cta"><a class="mv-reservar" href="reservar.html">{ico("cal")}<span>Reservar mi cita</span></a><a class="mv-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp</span></a></div>
 <div class="mv-pie">
  <p class="mv-dato">{ico("pin")}<span>Carrer dels Castillejos, 265 · Barcelona</span></p>
  <p class="mv-dato"><span class="estrellas">★★★★★</span><span><b>4,9</b> Treatwell · <b>5,0</b> Google</span></p>
  <span class="mv-sig">Síguenos</span>
  {redes_color('redes-color mv-redes')}
 </div>
</div>
<main id="contenido">'''

def pie():
    srv = ''.join(f'<a href="{s["slug"]}.html">{e(s["nombre"])}</a>' for s in SERVICIOS)
    hor = ''.join(f'<tr data-d="{d}"><td>{n}</td><td>{h}</td></tr>' for d, n, h in HORARIO)
    carta_js = json.dumps([{k: s[k] for k in ('k', 'm', 'o', 'n', 'p', 'd', 'g', 'img')} for s in CARTA], ensure_ascii=False)
    hist = json.dumps({h['id']: {'t': re.sub(r'[^\w\s\-áéíóúñÁÉÍÓÚÑ]', '', h['t']).strip(), 'items': h['items']} for h in REDES['hl']}, ensure_ascii=False)
    return f'''</main>
<footer class="piew">
 <div class="wrap">
  <div class="cols">
   <div><img class="logo-pie" src="assets/img/logo-marmol.webp" alt="Logotipo de Jen Bustamante Studio" loading="lazy" width="150" height="150">
    <p>Un espacio para resaltar tu esencia. Cejas, pestañas, micropigmentación y tratamientos faciales en el corazón del Eixample, junto a la Sagrada Família.</p>
    {redes_color('redes-color grande')}</div>
   <div><h4>Tratamientos</h4>{srv}</div>
   <div><h4>Estudio</h4><a href="reservar.html">Reservar cita</a><a href="servicios.html">Todos los servicios</a><a href="antes-y-despues.html">Antes y después</a><a href="sobre-jen.html">Sobre Jen</a><a href="galeria.html">Galería</a><a href="cuidados.html">Cuidados post tratamiento</a><a href="contacto.html">Contacto y ubicación</a></div>
   <div><h4>Visítanos</h4><p style="margin-bottom:.8rem">{DIR}<br><small>Dentro del coworking Jesanu Co Beauty</small></p><a href="tel:+{WA}">{TEL}</a><table class="horario" style="margin-top:.6rem">{hor}</table></div>
  </div>
  <div class="gigante" aria-hidden="true">Resalta tu esencia</div>
  <div class="legal"><span>© {datetime.date.today().year} Jen Bustamante Studio · Barcelona</span><span>Reservas online gestionadas a través de Treatwell · Precios orientativos, confirma el importe al reservar</span></div>
 </div>
</footer>
{redes_color('redes-color carril')}
<div class="flotante"><a class="wa" href="{wa()}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{WA_SVG}</a><button class="btn btn-oro" data-abrir-cesta>{ico("cal")}<span>Reservar cita</span></button></div>
<nav class="barra-movil" aria-label="Accesos rápidos">
 <a href="servicios.html">{ico("brillo")}<span>Tratamientos</span></a>
 <a href="{IG}" target="_blank" rel="noopener">{IG_SVG}<span>Instagram</span></a>
 <button class="bm-reservar" data-abrir-cesta aria-label="Reservar cita"><span class="bm-aro">{ico("cal")}<i class="bm-num"></i></span><span>Reservar</span></button>
 <a href="{wa()}" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp</span></a>
 <button class="bm-info" aria-label="Información del estudio">{ico("pin")}<span>Info</span></button>
</nav>
<div class="hoja-info" aria-hidden="true" role="dialog" aria-label="Información del estudio">
 <span class="tirador-hoja"></span>
 <div class="hi-cab"><img src="assets/img/logo-jb-160.webp" alt="" width="54" height="54"><div><b>Jen Bustamante Studio</b><span class="hi-estado"></span></div><button class="hi-x" aria-label="Cerrar">×</button></div>
 <div class="hi-nota"><span class="estrellas">★★★★★</span> <b>4,9</b> en Treatwell · <b>5,0</b> en Google</div>
 <a class="hi-fila" href="{GM}" target="_blank" rel="noopener">{ico("pin")}<span><b>Carrer dels Castillejos, 265</b><small>Junto a la Sagrada Família · Cómo llegar</small></span></a>
 <a class="hi-fila" href="tel:+{WA}">{ico("tel")}<span><b>{TEL}</b><small>Llamar al estudio</small></span></a>
 <a class="hi-fila" href="cuidados.html">{ico("hoja")}<span><b>Guía de cuidados</b><small>Antes y después de tu cita</small></span></a>
 <a class="hi-fila" href="antes-y-despues.html">{ico("brillo")}<span><b>Antes y después</b><small>Resultados reales</small></span></a>
 {redes_color('redes-color grande', True)}
 <p class="hi-promo"><span class="script">Asesoramiento gratuito</span>Escríbenos y te recomendamos el tratamiento ideal para ti.</p>
</div>
<div class="velo"></div>
<aside class="cajon" aria-hidden="true" aria-label="Tu reserva" role="dialog">
 <div class="c-cab"><div><small>Reserva online</small><h3>Tu cita con Jen</h3></div><button class="x" aria-label="Cerrar">×</button></div>
 <div class="c-cuerpo">
  <div class="invitacion"><span class="script">Tu momento te espera</span><p>Reserva un espacio pensado solo para ti: diseño a tu medida, productos profesionales y la atención detallista de Jen. Elige tus tratamientos y escoge día y hora en un instante.</p></div>
  <div class="pasos"><span>1 · Tratamientos</span><span>2 · Día y hora</span><span>3 · Confirmación</span></div>
  <div class="c-lista"></div>
  <input class="buscador" type="search" placeholder="Añadir otro tratamiento… (p. ej. cejas, lifting)" aria-label="Buscar tratamiento">
  <div class="sugerencias"></div>
 </div>
 <div class="c-pie">
  <div class="totales"><span class="t-dur">Total</span><b>0 €</b></div>
  <button class="btn btn-oro ir-horas">{ico("cal")} Ver horas disponibles</button>
  <a class="btn btn-wa ir-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} Prefiero reservar por WhatsApp</a>
  <p class="garantia">{ico("candado")} Agenda online oficial del estudio, gestionada con Treatwell. Eliges día y hora y recibes la confirmación al instante. Allí puedes encontrar además descuentos de última hora.</p>
 </div>
</aside>
<div class="puente" aria-live="polite"><div><div class="aro-carga"><img src="assets/img/logo-jb-160.webp" alt=""></div><p>Abriendo la agenda de Jen…</p><small>Se abre en una pestaña nueva · tus tratamientos ya están seleccionados</small><div class="puente-alt"><a class="btn btn-oro puente-link" target="_blank" rel="noopener">Abrir la agenda</a><button class="btn btn-linea puente-volver">Volver a la web</button></div></div></div>
<div class="aviso-toast" role="status"></div>
<div class="lightbox" aria-modal="true" role="dialog"><img alt=""><button class="cerrar" aria-label="Cerrar">×</button><button class="ant" aria-label="Anterior">‹</button><button class="sig" aria-label="Siguiente">›</button></div>
<div class="visor" aria-modal="true" role="dialog"><div class="caja"><div class="barras"></div><div class="titulo-h"></div><button class="cerrar" aria-label="Cerrar">×</button><div class="zona izq"></div><div class="zona der"></div></div></div>
<script>window.CARTA={carta_js};window.HISTORIAS={hist};</script>
<script src="assets/js/main.js?v={V}" defer></script>
</body>
</html>'''

def cta_final(titulo='¿Lista para <em>resaltar tu esencia</em>?', texto='Reserva online en menos de un minuto o escríbenos por WhatsApp: te asesoramos sin compromiso.', video='assets/video/estudio.mp4'):
    return f'''<section class="cta-final">
 <video src="{video}" poster="{video[:-4]}.jpg" muted loop playsinline data-auto preload="none"></video>
 <div class="wrap rv"><span class="eyebrow">Tu momento</span><h2 class="titulo" style="color:#fff">{titulo}</h2><p class="lead" style="margin-inline:auto;color:#e8dcc6">{texto}</p>
 <div class="botones"><a class="btn btn-oro" href="reservar.html">{ico("cal")} Reservar mi cita</a><a class="btn btn-linea" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a></div></div>
</section>'''

def marquesina(palabras, cls=''):
    sp = ''.join(f'<span>{p}</span>' for p in palabras)
    return f'<div class="marquesina {cls}" aria-hidden="true"><div class="pista">{sp}{sp}</div></div>'

def cinta(imgs):
    t = ''.join(f'<img src="{i}" alt="" loading="lazy">' for i in imgs)
    return f'<div class="cinta-fotos" aria-hidden="true"><div class="pista">{t}{t}</div></div>'

def ad_html(clave, extra_cls=''):
    t, sub, slug, h = AD[clave]
    return f'''<div><div class="ad {h} {extra_cls}"><img class="despues" src="assets/img/ad/{clave}-despues.webp" alt="{e(t)}: después" loading="lazy"><img class="antes" src="assets/img/ad/{clave}-antes.webp" alt="{e(t)}: antes" loading="lazy">
<span class="linea"></span><span class="tirador">⟷</span><span class="et a">Antes</span><span class="et d">Después</span></div>
<p class="ad-pie">{e(t)}<small>{e(sub)} · <a class="link-oro" style="font-size:.62rem" href="{slug}.html">Ver tratamiento</a></small></p></div>'''

def item_carta(k):
    s = POR_K[k]
    d = s['d']; dur = f'{d // 60} h {d % 60} min'.replace(' 0 min', '') if d >= 60 else f'{d} min'
    return f'''<div class="item-carta"><div><h4>{e(s["n"])}</h4><p>{e(s["txt"])}</p><div class="meta">◷ {dur}</div></div>
<div class="precio">{s["p"]} €<small>precio base</small></div><button class="btn-res" data-reservar="{k}">Reservar</button></div>'''

def resenas_html(fondo=''):
    tarjetas = ''.join(f'<article class="resena"><div class="estrellas">★★★★★</div><p>«{e(t)}»</p><div class="quien"><b>{e(n)}</b> · Treatwell<span class="srv">{e(s)}</span></div></article>' for n, s, t in RESENAS)
    return f'''<section class="sec marmol" id="resenas"><div class="wrap centro cab rv"><span class="eyebrow">Opiniones reales</span><h2 class="titulo">Lo que dicen <em>ellas</em></h2>
 <div class="notas-glob"><div class="nota-glob"><b data-n="4.9">4,9</b><span>Treatwell · 44 opiniones</span></div><div class="nota-glob"><b data-n="4.98">4,98</b><span>Limpieza</span></div><div class="nota-glob"><b data-n="4.97">4,97</b><span>Trato del equipo</span></div><div class="nota-glob"><b data-n="5.0">5,0</b><span>Google · 22 reseñas</span></div></div></div>
 <div data-carrusel><div class="resenas">{tarjetas}</div><div class="flechas"><button class="ant" aria-label="Anterior">‹</button><button class="sig" aria-label="Siguiente">›</button></div></div>
 <p class="centro nota">Reseñas verificadas publicadas en Treatwell. <a class="link-oro" href="{TW}" target="_blank" rel="noopener">Ver todas</a></p>
</section>'''

def historias_html():
    return '<div class="historias">' + ''.join(
        f'<button class="historia" data-historia="{h["id"]}"><div class="aro"><img src="{h["items"][0]}" alt="" loading="lazy"></div><span>{e(re.sub(r"[^\w\s\-áéíóúñÁÉÍÓÚÑ]", "", h["t"]).strip())}</span></button>'
        for h in REDES['hl'] if h['items']) + '</div>'

def instagram_html(n=12, titulo=True):
    posts = REDES['posts'][:n]
    grid = ''.join(f'<a href="https://www.instagram.com/p/{p["c"]}/" target="_blank" rel="noopener" aria-label="Ver publicación en Instagram"><img src="assets/img/ig/{p["c"]}.webp" alt="{e(p["cap"][:90])}" loading="lazy"></a>' for p in posts)
    cab = f'<div class="centro cab rv"><span class="eyebrow">@jenbustamantestudio</span><h2 class="titulo">Síguenos y <em>enamórate</em></h2><p class="lead">Trabajos recién hechos, promociones exclusivas para seguidoras y el día a día del estudio. Toca una historia destacada para verla aquí mismo.</p></div>' if titulo else ''
    return f'''{cab}
<div class="ig-cab rv"><div class="ig-perfil"><div class="avatar"><img src="assets/ig/perfil.jpg" alt="Jen Bustamante" loading="lazy"></div><div><b>jenbustamantestudio</b><small>Jen Bustamante | cejas & pestañas · Barcelona</small><div class="ig-datos"><span><b>76</b> publicaciones</span><span><b>420+</b> seguidoras</span></div></div></div>
<div style="display:flex;gap:.7rem;flex-wrap:wrap"><a class="btn btn-ig" href="{IG}" target="_blank" rel="noopener">{IG_SVG} Seguir en Instagram</a><a class="btn btn-fb" href="{FB}" target="_blank" rel="noopener">{FB_SVG} Facebook</a><a class="btn btn-tk" href="{TK}" target="_blank" rel="noopener">{TK_SVG} TikTok</a></div></div>
{historias_html()}
<div class="ig-grid rv">{grid}</div>'''

def facebook_html():
    from urllib.parse import quote
    src = f'https://www.facebook.com/plugins/page.php?href={quote(FB, safe="")}&tabs=timeline&width=500&height=520&small_header=true&adapt_container_width=true&hide_cover=false&show_facepile=true'
    return f'''<div class="redes-dobles" style="margin-top:3rem">
 <div class="fb-card rv"><span class="eyebrow">Facebook</span><h3 style="font-size:2rem">Únete a la comunidad</h3><p style="color:#bfb39d">Dale a «Me gusta» para enterarte de novedades, huecos libres y sorteos.</p>
  <iframe title="Página de Facebook de Jen Bustamante Studio" src="{src}" loading="lazy" allow="encrypted-media"></iframe></div>
 <div class="fb-card rv d1" style="justify-content:center">
  <span class="eyebrow">Conecta con Jen</span><h3 style="font-size:2rem">Todas sus redes</h3>
  <a class="red-btn ig" href="{IG}" target="_blank" rel="noopener"><i class="rc ig">{IG_SVG}</i><span><b>Instagram · @jenbustamantestudio</b><small>Trabajos, reels y promociones</small></span></a>
  <a class="red-btn fb" href="{FB}" target="_blank" rel="noopener"><i class="rc fb">{FB_SVG}</i><span><b>Facebook · Jen Bustamante Studio</b><small>Novedades y comunidad</small></span></a>
  <a class="red-btn tk" href="{TK}" target="_blank" rel="noopener"><i class="rc tk">{TK_SVG}</i><span><b>TikTok · @jenbustamantestudio</b><small>Procesos en vídeo</small></span></a>
  <a class="red-btn gm" href="{GM}" target="_blank" rel="noopener"><i class="rc gm">{G_SVG}</i><span><b>Google · 5,0 ★</b><small>Deja tu reseña o cómo llegar</small></span></a>
  <a class="red-btn wa" href="{wa()}" target="_blank" rel="noopener"><i class="rc wa">{WA_SVG}</i><span><b>WhatsApp · {TEL}</b><small>Asesoramiento gratuito</small></span></a>
 </div>
</div>'''

def ubicacion_html():
    hor = ''.join(f'<tr data-d="{d}"><td>{n}</td><td>{h}</td></tr>' for d, n, h in HORARIO)
    return f'''<section class="sec noir" id="ubicacion"><div class="wrap grid-2">
 <div class="rv"><span class="eyebrow">Visítanos</span><h2 class="titulo">En el corazón del <em>Eixample</em></h2>
  <p class="lead">A cinco minutos a pie de la Sagrada Família, dentro del coworking de belleza Jesanu Co Beauty: un espacio luminoso, limpio y acogedor pensado para ti.</p>
  <div class="dato">{ico("pin")}<div><b>{DIR}</b><span>Al llegar, pregunta por Jen en el espacio Jesanu Co Beauty.</span></div></div>
  <div class="dato">{ico("metro")}<div><b>Metro Sagrada Família (L2 · L5) y Encants (L2)</b><span>A unos 5 minutos caminando.</span></div></div>
  <div class="dato">{ico("tel")}<div><b><a href="tel:+{WA}" style="color:inherit">{TEL}</a></b><span>Llamadas y WhatsApp</span></div></div>
  <div class="dato">{ico("tarjeta")}<div><b>Efectivo y tarjeta</b><span>Productos profesionales Casmara y cosmética coreana</span></div></div>
  <table class="horario">{hor}</table>
  <div style="display:flex;gap:.8rem;flex-wrap:wrap"><a class="btn btn-oro" href="{GM}" target="_blank" rel="noopener">{ico("pin")} Cómo llegar</a><a class="btn btn-linea" href="reservar.html">Reservar cita</a></div></div>
 <div class="mapa rv d1"><iframe title="Mapa de Jen Bustamante Studio" src="{MAPA}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>'''

def tarjeta(s, i, ancha=False):
    vid = s.get('hero_video')
    v = f'<video src="{vid}" muted loop playsinline preload="none"></video>' if vid else ''
    return f'''<article class="tarjeta {"ancha" if ancha else ""} rv d{i % 3}"><img src="{s["hero"]}" alt="{e(s["nombre"])}" loading="lazy">{v}<span class="num">{i + 1:02d}</span>
<div class="txt"><h3>{e(s["nombre"])}</h3><p>{e(s["card"])}</p><div class="pie"><span class="desde">Desde<b>{s["desde"]} €</b></span><span class="ir">{ico("flecha")}</span></div></div>
<a class="cubre" href="{s["slug"]}.html" aria-label="Descubrir {e(s["nombre"])}"></a></article>'''

def servicios_grid():
    out = []
    for i, s in enumerate(SERVICIOS):
        out.append(tarjeta(s, i, ancha=i in (0, 1, 8, 9)))
    return '<div class="servicios-grid">' + ''.join(out) + '</div>'

def hero_pagina(img, ruta, h1a, h1b, sub, botones, chips='', cls='hero-pagina', lado=False, pos='center 40%'):
    return f'''<section class="hero {cls}"><div class="hero-media {"lado" if lado else ""}"><img src="{img}" alt="" fetchpriority="high" style="object-position:{pos}"></div>
<div class="contenido"><div class="ruta"><a href="index.html">Inicio</a> / <span>{ruta}</span></div>
<h1 class="palabras"><span class="script">{h1a}</span> {h1b}</h1><p class="lead rv d1">{sub}</p><div class="botones rv d2">{botones}</div>{chips}</div></section>'''

def escribir(nombre, contenido):
    contenido = contenido.replace('__PAGINA__', '' if nombre == 'index.html' else nombre)
    open(P(nombre), 'w', encoding='utf-8').write(contenido)
    print('✓', nombre, f'{len(contenido) // 1024} KB')

def portadas():
    BOT = f'<a class="btn btn-oro" href="reservar.html">{ico("cal")} Reservar mi cita</a><a class="btn btn-linea" href="servicios.html">Ver tratamientos</a>'
    CHIPS = '<div class="chips rv d3"><span class="chip"><span class="estrellas">★★★★★</span><b>4,9</b> Treatwell · 44 opiniones</span><span class="chip"><b>5,0</b> en Google</span><span class="chip">Artista <b>PhiContour</b> · <b>AirBrows</b></span></div>'
    LEAD = 'Estudio de belleza junto a la Sagrada Família. Diseños personalizados, técnica certificada PhiAcademy y un trato que hace que vuelvas.'
    vid = lambda v, extra='': f'<video src="assets/video/{v}.mp4" poster="assets/video/{v}.jpg" muted loop playsinline data-auto preload="none" {extra}></video>'
    out = []
    # 1 · Tríptico de vídeo (original)
    out.append(f'''<section class="hero portada p-triptico" data-portada="1" data-nombre="Tríptico de vídeo">
 <div class="triptico"><div>{vid("pestanas", "autoplay")}</div><div>{vid("micro-cejas", "autoplay")}</div><div>{vid("labios", "autoplay")}</div></div>
 <div class="hero-media lado" style="pointer-events:none"></div>
 <div class="contenido"><span class="eyebrow rv">Cejas · Pestañas · Micropigmentación · Faciales</span>
  <h1 class="palabras"><span class="script">Resalta tu esencia</span> Belleza que se nota, naturalidad que enamora</h1>
  <p class="lead rv d1">{LEAD}</p><div class="botones rv d2">{BOT}</div>{CHIPS}</div><span class="scroll-ind"></span></section>''')
    # 2 · Pared de mármol con el logo
    out.append(f'''<section class="hero portada p-marmol" data-portada="2" data-nombre="La pared del estudio" hidden>
 <canvas class="polvo" aria-hidden="true"></canvas>
 <div class="contenido centro"><img class="logo-portada rv" src="assets/img/logo-jb.webp" alt="Jen Bustamante · Resalta tu esencia" width="640" height="640">
  <h1 class="palabras">Un espacio para <em>resaltar tu esencia</em></h1>
  <p class="lead rv d1">Pestañas, cejas, micropigmentación y faciales en el corazón del Eixample. Bienvenida a tu momento.</p>
  <div class="botones rv d2">{BOT}</div>{CHIPS}</div><span class="scroll-ind"></span></section>''')
    # 3 · Editorial con Jen
    out.append(f'''<section class="hero portada p-editorial" data-portada="3" data-nombre="Editorial con Jen" hidden>
 <div class="ed-texto"><span class="eyebrow rv">Jen Bustamante Studio · Barcelona</span>
  <h1 class="palabras"><span class="script">Tu mirada,</span> tu poder</h1>
  <p class="lead rv d1">Soy Jen, lashista y artista certificada PhiContour y AirBrows. Diseño cada mirada como una pieza única, a la medida de tus facciones y de tu estilo.</p>
  <div class="botones rv d2">{BOT}</div>
  <div class="ed-datos rv d3"><div><b>4,9</b><span>Treatwell</span></div><div><b>5,0</b><span>Google</span></div><div><b>{len(CARTA)}</b><span>Servicios</span></div></div></div>
 <div class="ed-foto"><img src="assets/img/hero/jen.webp" alt="Jen Bustamante" fetchpriority="high"><span class="ed-marco"></span>
  <div class="ed-tarjeta rv d2"><span class="estrellas">★★★★★</span><p>«Me hizo un diseño de cejas perfecto y adaptado a mis facciones»</p><small>Clienta verificada · Treatwell</small></div>
  <div class="ed-video">{vid("pestanas2", "autoplay")}</div></div></section>''')
    # 4 · Galería en movimiento
    slides = [('extensiones', 'Extensiones de pestañas', 'extensiones-de-pestanas'), ('micro-cejas', 'Micropigmentación de cejas', 'micropigmentacion-de-cejas'),
              ('labios', 'Micropigmentación de labios', 'micropigmentacion-de-labios'), ('lifting', 'Lifting de pestañas', 'lifting-de-pestanas'), ('laminado', 'Laminado de cejas', 'laminado-de-cejas')]
    sl = ''.join(f'<figure class="slide{" on" if i == 0 else ""}"><img src="assets/img/hero/{im}.webp" alt="{e(t)}" loading="{"eager" if i == 0 else "lazy"}"></figure>' for i, (im, t, _) in enumerate(slides))
    cap = ''.join(f'<a class="sl-cap{" on" if i == 0 else ""}" href="{sl_}.html"><span>{i + 1:02d}</span><b>{e(t)}</b><i>Descubrir →</i></a>' for i, (_, t, sl_) in enumerate(slides))
    dots = ''.join(f'<button class="sl-dot{" on" if i == 0 else ""}" aria-label="Ver {e(t)}"><i></i></button>' for i, (_, t, _) in enumerate(slides))
    out.append(f'''<section class="hero portada p-slides" data-portada="4" data-nombre="Galería en movimiento" hidden>
 <div class="slides">{sl}</div><div class="hero-media lado" style="pointer-events:none"></div>
 <div class="contenido"><span class="eyebrow rv">Trabajos reales del estudio</span>
  <h1 class="palabras"><span class="script">Belleza</span> hecha a tu medida</h1>
  <p class="lead rv d1">{LEAD}</p><div class="botones rv d2">{BOT}</div></div>
 <div class="sl-pie"><div class="sl-caps">{cap}</div><div class="sl-dots">{dots}</div></div></section>''')
    # 5 · Cine
    out.append(f'''<section class="hero portada p-cine" data-portada="5" data-nombre="Vídeo cinematográfico" hidden>
 <div class="cine-fondo">{vid("jen-marca", "autoplay")}</div>
 <div class="cine-grid"><div class="cine-txt"><span class="eyebrow rv">Desde Colombia a Barcelona</span>
  <h1 class="palabras"><span class="script">Nace de</span> una pasión</h1>
  <p class="lead rv d1">Ayudar a cada mujer a sentirse bella, segura y empoderada. Dedicación, detalle y cuidado en cada tratamiento.</p><div class="botones rv d2">{BOT}</div></div>
  <div class="cine-marco rv">{vid("jen-marca", "autoplay")}</div>
  <ul class="cine-lista rv d2">{"".join(f'<li><a href="{s["slug"]}.html"><span>{i + 1:02d}</span>{e(s["nombre"])}</a></li>' for i, s in enumerate(SERVICIOS[:7]))}</ul></div></section>''')
    # 6 · Mosaico
    tiles = [('i', 'DcyyMavjYhg_01'), ('v', 'micro-cejas'), ('i', 'DaxPvxLDSFN_02'), ('i', 'DHGp1_uxMTg_01'), ('i', 'DJzTvbyCeUR_02'), ('i', 'DfcXqdxCEo3_04'), ('v', 'lifting'), ('i', 'DSFYCaHCNcQ_01')]
    tl = ''.join(f'<div class="tesela" style="--i:{i}">' + (f'<img src="assets/img/g/{n}.webp" alt="">' if t == 'i' else vid(n, 'autoplay')) + '</div>' for i, (t, n) in enumerate(tiles))
    out.append(f'''<section class="hero portada p-mosaico" data-portada="6" data-nombre="Mosaico de trabajos" hidden>
 <div class="mosaico-fondo">{tl}</div>
 <div class="cristal rv"><img src="assets/img/logo-jb-160.webp" alt="" width="96" height="96"><span class="eyebrow">Cejas · Pestañas · Labios · Faciales</span>
  <h1 class="palabras">Resalta <em>tu esencia</em></h1><p>{LEAD}</p><div class="botones">{BOT}</div>{CHIPS}</div></section>''')
    sel = '''<div class="selector-portada" aria-label="Elegir portada"><button class="sp-ant" aria-label="Portada anterior">‹</button><span class="sp-txt"><small>Portada</small><b>1/6 · Tríptico de vídeo</b></span><button class="sp-sig" aria-label="Portada siguiente">›</button></div>'''
    return ''.join(out) + sel

def intro_html():
    return '''<div id="intro" aria-hidden="true"><div class="fondo"></div><canvas class="polvo"></canvas>
<div class="escena"><div class="logo-wrap"><span class="halo"></span><svg class="aro-svg" viewBox="0 0 100 100"><circle class="aro" cx="50" cy="50" r="48.5" pathLength="1"/></svg><img class="logo-intro" src="assets/img/logo-jb.webp" alt="" width="640" height="640"><span class="destello"></span></div>
<p class="lema-intro"><span>Cejas</span><i>✦</i><span>Pestañas</span><i>✦</i><span>Micropigmentación</span></p></div>
<button class="saltar">Entrar ›</button></div>'''


# ================================================================ INICIO
def pagina_inicio():
    galeria_cinta = [f'assets/img/g/{n}.webp' for n in ['DcyyMavjYhg_01', 'DfcXqdxCEo3_04', 'DaxPvxLDSFN_02', 'DHGp1_uxMTg_01', 'DJzTvbyCeUR_02', 'DSH9mg9CO1a_01', 'Dcg0VQ-DVFn_03', 'DTiprakjaXx_02', 'C6Em2DfNxdF_01', 'DSFYCaHCNcQ_01', 'C0w9J1ioxWU_02', 'Dd9knDKiL2q_02', 'DCCak8XNBTY_03', 'C6WHyKstY1H_01'] if existe(f'assets/img/g/{n}.webp')]
    packs = ''.join(f'<div class="pack rv d{i % 3}"><small>Pack Mirada perfecta</small><div class="precio">{p}€</div><h3>{t}</h3>'
                    + (f'<button class="btn btn-linea" style="margin-top:1rem" data-reservar="{k}">Reservar</button>' if k else f'<a class="btn btn-linea" style="margin-top:1rem" href="{wa("¡Hola Jen! Me interesa el pack " + re.sub("<.*?>", " ", t) + ". ¿Sigue disponible?")}" target="_blank" rel="noopener">Consultar</a>') + '</div>'
                    for i, (t, p, k) in enumerate(PACKS))
    reels = [('pestanas2', 'Extensiones', 'Mirada de impacto'), ('powder2', 'Powder brows', 'Efecto maquillaje'), ('laminado', 'Laminado', 'Cejas peinadas'), ('labios2', 'Labios', 'Color natural')]
    reels_html = ''.join(f'<div class="reel rv d{i % 3}"><video src="assets/video/{v}.mp4" poster="assets/video/{v}.jpg" muted loop playsinline data-auto preload="none"></video><button class="sonido" aria-label="Activar sonido"><svg viewBox="0 0 24 24" width="18" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M11 5 6 9H2v6h4l5 4V5zM23 9l-6 6M17 9l6 6"/></svg></button><span class="ig">{IG_SVG}</span><div class="rotulo"><b>{t}</b>{s}</div></div>' for i, (v, t, s) in enumerate(reels))
    ld = {"@context": "https://schema.org", "@type": "BeautySalon", "name": "Jen Bustamante Studio", "image": "assets/img/og.jpg", "telephone": "+34635891097",
          "address": {"@type": "PostalAddress", "streetAddress": "Carrer dels Castillejos, 265", "postalCode": "08013", "addressLocality": "Barcelona", "addressCountry": "ES"},
          "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.9", "reviewCount": "44"}, "sameAs": [IG, FB, TK, TW],
          "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": a, "closes": c} for d, a, c in [("Monday", "11:00", "19:00"), ("Tuesday", "10:00", "19:00"), ("Wednesday", "10:00", "19:00"), ("Thursday", "10:00", "19:00"), ("Friday", "10:00", "19:00"), ("Saturday", "11:00", "15:00")]]}
    h = head('Jen Bustamante Studio · Cejas, pestañas y micropigmentación en Barcelona',
             'Estudio de belleza en Barcelona (Sagrada Família): extensiones y lifting de pestañas, diseño de cejas con hilo, laminado, micropigmentación de cejas y labios y faciales. 4,9★ en Treatwell. Reserva online.',
             extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>',
             og_desc='✨ Cejas, pestañas, micropigmentación y faciales junto a la Sagrada Família. Diseños a tu medida, 4,9★ en Treatwell y 5,0★ en Google. Reserva tu cita online en un minuto.')
    cuerpo = f'''{intro_html()}
{portadas()}
{marquesina(["Extensiones de pestañas", "Lifting coreano", "Diseño de cejas con hilo", "Laminado", "Powder brows", "Microblading", "Labios", "Eyeliner", "BB Glow", "Limpieza facial"], "oro")}

<section class="sec marmol manifiesto" id="esencia">
 {veta("top:30px;right:-120px", 820, 160, VETA1)}
 <div class="wrap grid-2">
  <div class="foto rv-img"><img src="assets/img/hero/jen.webp" alt="Jen Bustamante en su estudio" loading="lazy"><div class="sello-flot"><svg viewBox="0 0 200 200"><defs><path id="circ" d="M100 100m-72 0a72 72 0 1 1 144 0a72 72 0 1 1-144 0"/></defs><text font-size="15" letter-spacing="5" fill="#efd99a" font-family="Montserrat"><textPath href="#circ">RESALTA TU ESENCIA · BARCELONA · </textPath></text></svg><img class="logo-sello" src="assets/img/monograma-jb.webp" alt=""></div></div>
  <div class="rv"><span class="eyebrow">Un espacio para resaltar tu esencia</span>
   <h2 class="titulo">Tu belleza, <em>tu mejor versión</em></h2>
   <p class="lead">Jen Bustamante Studio nace de una pasión: ayudar a otras mujeres a sentirse bellas, seguras y empoderadas. Cada tratamiento se realiza con dedicación, detalle y cuidado, buscando siempre un resultado natural y personalizado.</p>
   <p style="margin-top:1rem;color:var(--tinta-2)">Soy Jeniffer Paola, lashista, micropigmentadora y esteticista, artista certificada PhiContour y AirBrows por PhiAcademy. Me encanta escucharte, entender lo que buscas y diseñar contigo una mirada que te represente. Porque tu mirada es tu poder.</p>
   <div class="firma">Jen Bustamante</div>
   <div class="pilares"><div><b>Belleza</b><span>Resultados naturales que realzan lo que ya eres</span></div><div><b>Confianza</b><span>Higiene impecable, técnica certificada y honestidad</span></div><div><b>Empoderamiento</b><span>Salir sintiéndote tu mejor versión</span></div></div>
   <a class="link-oro" style="display:inline-block;margin-top:2rem" href="sobre-jen.html">Conoce a Jen</a></div>
 </div>
</section>

<section class="sec noir" id="tratamientos">
 <div class="wrap"><div class="cab grid-2" style="align-items:end"><div class="rv"><span class="eyebrow">Tratamientos</span><h2 class="titulo">Diseñados para <em>ti</em></h2></div>
 <p class="lead rv d1">Diez especialidades, un mismo propósito: resaltar tu belleza natural. Descubre cada tratamiento en detalle, resuelve tus dudas y reserva el servicio exacto en un clic.</p></div>
 {servicios_grid()}
 <div class="centro" style="margin-top:3rem"><a class="btn btn-linea" href="reservar.html">Ver la carta completa · {len(CARTA)} servicios</a></div></div>
</section>
{cinta(galeria_cinta)}

<section class="sec marmol-oscuro oscuro" id="packs">
 <div class="wrap"><div class="centro cab rv"><span class="eyebrow">Promociones</span><h2 class="titulo">Pack <em>Mirada perfecta</em></h2><p class="lead">Combina pestañas y cejas y transforma tu mirada en una sola cita. Precios especiales publicados por Jen en sus redes.</p></div>
 <div class="packs">{packs}</div>
 <div class="grid-3" style="margin-top:2.4rem">
  <div class="pack rv"><small>Cada semana</small><h3 style="min-height:auto;margin:.6rem 0">Miércoles de pestañas</h3><p style="color:#cfc6b8;font-size:.9rem">Descuento en todos los volúmenes de extensiones.</p></div>
  <div class="pack rv d1"><small>Con cualquier servicio</small><h3 style="min-height:auto;margin:.6rem 0">Diseño de cejas con hilo de regalo</h3><p style="color:#cfc6b8;font-size:.9rem">Tu mirada, completa y perfecta.</p></div>
  <div class="pack rv d2"><small>Primera visita</small><h3 style="min-height:auto;margin:.6rem 0">Asesoramiento gratuito</h3><p style="color:#cfc6b8;font-size:.9rem">Escríbenos y te recomendamos el tratamiento ideal.</p></div>
 </div>
 <p class="nota centro">Promociones publicadas en las redes del estudio. Consulta su vigencia al reservar; en Treatwell pueden aplicarse precios y descuentos distintos.</p></div>
</section>

<section class="sec crema" id="antes-despues">
 <div class="wrap"><div class="grid-2 cab" style="align-items:end"><div class="rv"><span class="eyebrow">Resultados reales</span><h2 class="titulo">Antes <em>&amp;</em> después</h2></div><p class="lead rv d1">Desliza para descubrir la transformación. Trabajos reales de Jen, sin filtros: porque una mirada bonita no los necesita.</p></div>
 <div class="ad-grid">{ad_html("labios1")}{ad_html("cejas1")}{ad_html("pestanas1")}</div>
 <div class="centro" style="margin-top:3rem"><a class="btn btn-linea" href="antes-y-despues.html">Ver más resultados</a></div></div>
</section>

<section class="sec noir" id="jen">
 {veta("bottom:40px;left:-80px", 700, 200, VETA2)}
 <div class="wrap grid-2">
  <div class="rv-img" style="max-width:420px;margin-inline:auto;width:100%"><div class="video-srv" style="display:block"><div class="marco-v"><video src="assets/video/jen-presentacion.mp4" poster="assets/video/jen-presentacion.jpg" controls playsinline preload="none"></video></div></div></div>
  <div class="rv"><span class="eyebrow">Conoce a Jen</span><h2 class="titulo">«Hola, mis bellas, <em>soy Jen</em>»</h2>
   <p class="lead">De Colombia a Barcelona, con una formación constante y una obsesión sana por el detalle. Dale al play y conoce a la artista que hay detrás de cada mirada.</p>
   <div class="cifras"><div class="cifra"><b data-n="4.9">4,9</b><span>Valoración Treatwell</span></div><div class="cifra"><b data-n="44">44</b><span>Opiniones verificadas</span></div><div class="cifra"><b data-n="5.0">5,0</b><span>Valoración Google</span></div><div class="cifra"><b data-n="{len(CARTA)}">{len(CARTA)}</b><span>Servicios en carta</span></div></div>
   <div style="display:flex;gap:1rem;flex-wrap:wrap;margin-top:2.4rem"><a class="btn btn-oro" href="sobre-jen.html">Su historia y formación</a><a class="btn btn-linea" href="{IG}" target="_blank" rel="noopener">{IG_SVG} Síguela</a></div></div>
 </div>
</section>
{resenas_html()}

<section class="sec noir" id="reels">
 <div class="wrap"><div class="grid-2 cab" style="align-items:end"><div class="rv"><span class="eyebrow">En movimiento</span><h2 class="titulo">Reels del <em>estudio</em></h2></div><p class="lead rv d1">Procesos, resultados y pequeños secretos de cabina. Activa el sonido en cualquiera de ellos.</p></div>
 <div class="reels">{reels_html}</div></div>
</section>

<section class="sec crema" id="instagram"><div class="wrap">{instagram_html(12)}{facebook_html()}</div></section>
{marquesina(["Belleza", "Confianza", "Empoderamiento", "Tu mirada, tu poder", "Resalta tu esencia"], "inv")}
{ubicacion_html()}
{cta_final()}'''
    escribir('index.html', h + nav() + cuerpo + pie())

# ================================================================ SERVICIO
def pagina_servicio(s):
    k0 = s['carta'][0]
    chips = '<div class="chips rv d3">' + ''.join(f'<span class="chip"><b>{a}</b> {b}</span>' for a, b in s['chips']) + '</div>'
    botones = f'<a class="btn btn-oro" href="#precios">{ico("cal")} Elegir y reservar</a><a class="btn btn-linea" href="{wa("¡Hola Jen! 👋 Me interesa " + s["nombre"].lower() + ". ¿Me puedes asesorar?")}" target="_blank" rel="noopener">{WA_SVG} Consultar</a>'
    hero = hero_pagina(s['hero'], e(s['nombre']), s['h1'][0], s['h1'][1], e(s['sub']), botones, chips)
    indice = f'''<nav class="indice" aria-label="En esta página"><div class="wrap"><a href="#descubre">Descubre</a><a href="#para-ti">Para ti</a><a href="#proceso">Proceso</a><a href="#precios">Precios</a><a href="#resultados">Resultados</a><a href="#cuidados">Cuidados</a><a href="#dudas">Dudas</a><button class="btn btn-oro" data-reservar="{k0}">Reservar</button></div></nav>'''
    intro = ''.join(f'<p>{e(p)}</p>' for p in s['intro'])
    ficha = ''.join(f'<dt>{e(a)}</dt><dd>{e(b)}</dd>' for a, b in s['ficha'])
    ideal = ''.join(f'<div class="rv d{i}">{ico(ic)}<h4>{e(t)}</h4><p>{e(d)}</p></div>' for i, (ic, t, d) in enumerate(s['ideal']))
    proceso = ''.join(f'<li class="rv d{i % 3}"><h4>{e(t)}</h4><p>{e(d)}</p></li>' for i, (t, d) in enumerate(s['proceso']))
    carta = ''.join(item_carta(k) for k in s['carta'])
    promo = ''
    if s.get('promo'):
        a, b, c = s['promo']
        promo = f'<div class="promo rv"><span class="script">{e(a)}</span><div><h4>{e(b)}</h4><p>{e(c)}</p></div><a class="btn btn-linea" href="{wa("¡Hola Jen! Vi la promoción «" + a + "» en tu web. ¿Sigue vigente?")}" target="_blank" rel="noopener">Consultar</a></div>'
    imgs = [img_g(n) for n in s['galeria']]
    gal = ''.join(f'<a href="{i}"><img src="{i}" alt="{e(s["nombre"])} realizado por Jen Bustamante" loading="lazy"></a>' for i in imgs if i)
    ad = ''
    if s['ad']:
        ad = '<div class="ad-grid" style="margin-top:3rem;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">' + ''.join(ad_html(c) for c, _, _ in s['ad']) + '</div>'
    video = ''
    if s.get('video'):
        src, t, d, lista = s['video']
        li = ''.join(f'<li>{e(x)}</li>' for x in lista)
        video = f'''<section class="sec noir"><div class="wrap video-srv"><div class="marco-v rv-img"><video src="{src}" poster="{src[:-4]}.jpg" muted loop playsinline data-auto preload="none"></video></div>
<div class="rv"><span class="eyebrow">En vídeo</span><h2 class="titulo">{e(t)}</h2><p class="lead">{e(d)}</p><ul class="lista-oro" style="margin:1.6rem 0 2rem">{li}</ul><button class="btn btn-oro" data-reservar="{k0}">{ico("cal")} Reservar {e(s["corto"].lower())}</button></div></div></section>'''
    antes, despues = s['cuidados']
    cuidados = f'''<div class="cuidados"><div class="rv"><h4><span>ANTES</span> Prepárate para tu cita</h4><ul class="lista-oro">{''.join(f"<li>{e(x)}</li>" for x in antes)}</ul></div>
<div class="rv d1"><h4><span>DESPUÉS</span> Para que dure más</h4><ul class="lista-oro">{''.join(f"<li>{e(x)}</li>" for x in despues)}</ul></div></div>'''
    faq = ''.join(f'<details class="rv"><summary>{e(q)}</summary><div class="r"><p>{e(r)}</p></div></details>' for q, r in s['faq'])
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in s['faq']]}
    rel = ''.join(f'<a class="rel rv d{i}" href="{r}.html"><img src="{POR_SLUG[r]["hero"]}" alt="" loading="lazy"><div><small>Desde {POR_SLUG[r]["desde"]} €</small><h3>{e(POR_SLUG[r]["nombre"])}</h3></div></a>' for i, r in enumerate(s['rel']))
    cuerpo = f'''{hero}{indice}
<section class="sec" id="descubre"><div class="wrap intro-srv">
 <div class="texto rv"><span class="eyebrow">{e(s["nombre"])}</span><h2 class="titulo">Todo lo que necesitas <em>saber</em></h2>{intro}</div>
 <aside class="ficha rv d1"><h3>En resumen</h3><dl>{ficha}<dt>Precio</dt><dd>Desde {s["desde"]} €</dd></dl>
  <button class="btn btn-oro" data-reservar="{k0}">{ico("cal")} Reservar ahora</button><a class="btn btn-linea" href="#precios">Ver todas las opciones</a></aside>
</div></section>
<section class="sec-s crema" id="para-ti"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Para ti si buscas</span><h2 class="titulo">¿Por qué te <em>encantará</em>?</h2></div><div class="ideal">{ideal}</div></div></section>
<section class="sec noir" id="proceso"><div class="wrap"><div class="grid-2 cab" style="align-items:end"><div class="rv"><span class="eyebrow">Paso a paso</span><h2 class="titulo">Así es tu <em>sesión</em></h2></div><p class="lead rv d1">Sin prisas y sin sorpresas: te explicamos cada paso para que te relajes y disfrutes de tu momento.</p></div><ol class="proceso">{proceso}</ol></div></section>
<section class="sec" id="precios"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Precios y reserva</span><h2 class="titulo">Elige tu <em>tratamiento</em></h2><p class="lead">Pulsa «Reservar» y elige día y hora al instante. Puedes añadir varios tratamientos a la misma cita.</p></div>
 <div class="carta rv">{carta}</div>{promo}
 <p class="nota">Precios base de la carta del estudio. En la agenda online pueden mostrarse descuentos y ofertas de última hora.</p></div></section>
<section class="sec crema" id="resultados"><div class="wrap"><div class="grid-2 cab" style="align-items:end"><div class="rv"><span class="eyebrow">Resultados reales</span><h2 class="titulo">Trabajos de <em>Jen</em></h2></div><p class="lead rv d1">Fotos reales de clientas del estudio publicadas en las redes de Jen. Toca cualquier imagen para ampliarla.</p></div>
 <div class="galeria-srv" data-lb>{gal}</div>{ad}</div></section>
{video}
<section class="sec marmol" id="cuidados"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Antes y después de tu cita</span><h2 class="titulo">Consejos de <em>cuidado</em></h2></div>{cuidados}
 <p class="centro" style="margin-top:2rem"><a class="link-oro" href="cuidados.html">Guía completa de cuidados</a></p></div></section>
<section class="sec" id="dudas"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Preguntas frecuentes</span><h2 class="titulo">Resolvemos tus <em>dudas</em></h2></div><div class="faq">{faq}</div>
 <div class="centro" style="margin-top:2.6rem"><p style="margin-bottom:1rem;color:var(--tinta-2)">¿Tienes otra pregunta? Jen te responde personalmente.</p><a class="btn btn-wa" href="{wa("¡Hola Jen! Tengo una duda sobre " + s["nombre"].lower() + ":")}" target="_blank" rel="noopener">{WA_SVG} Preguntar por WhatsApp</a></div></div></section>
<section class="sec-s crema"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Combínalo con</span><h2 class="titulo">También te puede <em>gustar</em></h2></div><div class="relacionados">{rel}</div></div></section>
{cta_final(f"Reserva tu <em>{e(s['corto'].lower())}</em>", "Elige tu tratamiento, añade lo que quieras y escoge día y hora en un solo paso.")}'''
    h = head(f'{s["nombre"]} en Barcelona · Jen Bustamante Studio', s['sub'], og=f'assets/img/og/{s["slug"]}.jpg', og_desc=f'✨ {s["sub"]} Reserva online con Jen Bustamante Studio, junto a la Sagrada Família (Barcelona).',
             extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    escribir(f'{s["slug"]}.html', h + nav() + cuerpo + pie())

# ================================================================ PÁGINAS EXTRA
def pagina_servicios():
    cuerpo = hero_pagina('assets/img/hero/galeria.webp', 'Tratamientos', 'Nuestros', 'tratamientos', 'Pestañas, cejas, micropigmentación, faciales y maquillaje. Cada página explica el tratamiento en detalle, con precios, resultados reales y respuestas a tus dudas.',
                         f'<a class="btn btn-oro" href="reservar.html">{ico("cal")} Reservar</a><a class="btn btn-linea" href="#lista">Explorar</a>')
    cuerpo += f'<section class="sec noir" id="lista"><div class="wrap">{servicios_grid()}</div></section>{marquesina(["Resalta tu esencia", "Tu mirada, tu poder", "Belleza natural", "Diseño personalizado"], "oro")}{resenas_html()}{cta_final()}'
    escribir('servicios.html', head('Tratamientos · Jen Bustamante Studio Barcelona', 'Todos los tratamientos de Jen Bustamante Studio: extensiones y lifting de pestañas, cejas con hilo, laminado, micropigmentación, faciales y maquillaje.') + nav() + cuerpo + pie())

def pagina_reservar():
    grupos = []
    for s in CARTA:
        if s['g'] not in grupos: grupos.append(s['g'])
    slug_de = {}
    for sv in SERVICIOS:
        for k in sv['carta']:
            slug_de.setdefault(POR_K[k]['g'], sv['slug'])
    filtros = '<button class="on" data-f="todo">Todo</button>' + ''.join(f'<button data-f="g{i}">{e(g)}</button>' for i, g in enumerate(grupos))
    bloques = ''
    for i, g in enumerate(grupos):
        items = ''.join(item_carta(s['k']) for s in CARTA if s['g'] == g)
        enlace = f'<a class="link-oro" href="{slug_de[g]}.html">Saber más</a>' if g in slug_de else ''
        bloques += f'<div data-cat="g{i}" class="bloque-carta" style="margin-bottom:3.5rem"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:1rem;margin-bottom:.6rem"><h3 style="font-size:2rem">{e(g)}</h3>{enlace}</div><div class="carta">{items}</div></div>'
    pasos = ''.join(f'<li class="rv d{i}"><h4>{t}</h4><p>{d}</p></li>' for i, (t, d) in enumerate([
        ('Elige', 'Pulsa «Reservar» en uno o varios tratamientos. Se guardan en tu cita.'), ('Revisa', 'Abre tu cita para ver el total, la duración y añadir más servicios.'),
        ('Día y hora', 'Pulsa «Ver horas disponibles»: se abre la agenda de Jen con tus tratamientos ya seleccionados.'), ('¡Listo!', 'Confirma y recibe tu reserva al instante. ¡Te esperamos!')]))
    cuerpo = hero_pagina('assets/img/hero/powder.webp', 'Reservar', 'Reserva', 'tu momento', 'Elige uno o varios tratamientos y escoge día y hora en la agenda online del estudio. Sin llamadas, sin esperas y con confirmación inmediata.',
                         f'<a class="btn btn-oro" href="#carta">Ver la carta</a><a class="btn btn-linea" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} Reservar por WhatsApp</a>')
    cuerpo += f'''<section class="sec-s noir"><div class="wrap"><ol class="proceso">{pasos}</ol></div></section>
<section class="sec" id="carta"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Carta completa · {len(CARTA)} servicios</span><h2 class="titulo">¿Qué te <em>apetece</em> hoy?</h2></div>
<div class="filtros" data-objetivo="#bloques">{filtros}</div><div id="bloques">{bloques}</div>
<p class="nota">Precios base. Algunos tratamientos tienen descuento en la agenda online. ¿Dudas sobre qué elegir? La valoración y el asesoramiento por WhatsApp son gratuitos.</p></div></section>
{cta_final("¿No sabes qué <em>elegir</em>?", "Escríbenos y te recomendamos el tratamiento ideal para ti, sin compromiso.")}'''
    css = '<style>.bloque-carta.oculto{display:none}</style>'
    escribir('reservar.html', head('Reservar cita · Jen Bustamante Studio Barcelona', 'Reserva online tu tratamiento de cejas, pestañas, micropigmentación o facial en Jen Bustamante Studio. Carta completa con precios.', extra=css) + nav('reservar.html') + cuerpo + pie())

def pagina_antes():
    extras = ['DfcXqdxCEo3_04', 'DaxPvxLDSFN_02', 'DTiprakjaXx_02', 'DJzTvbyCeUR_02', 'DHGp1_uxMTg_01', 'Dcg0VQ-DVFn_03', 'DcyyMavjYhg_01', 'DCe7qUlIfBv_03', 'DSFYCaHCNcQ_01', 'C6Em2DfNxdF_01', 'DYBwvIEjfua_01', 'C--ttb2twPR_01']
    gal = ''.join(f'<a href="{i}"><img src="{i}" alt="Resultado real del estudio" loading="lazy"></a>' for i in map(img_g, extras) if i)
    cuerpo = hero_pagina('assets/img/hero/antes.webp', 'Antes y después', 'Antes', '&amp; después', 'Transformaciones reales de clientas de Jen Bustamante Studio. Desliza cada imagen para descubrir el cambio.', f'<a class="btn btn-oro" href="#comparar">Ver resultados</a><a class="btn btn-linea" href="reservar.html">Reservar</a>')
    cuerpo += f'''<section class="sec crema" id="comparar"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Desliza</span><h2 class="titulo">La magia de los <em>detalles</em></h2><p class="lead">Arrastra la línea dorada o usa las flechas del teclado.</p></div>
<div class="ad-grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">{ad_html("labios1")}{ad_html("pestanas1")}{ad_html("cejas1")}{ad_html("powder")}</div>
<p class="nota centro">Imágenes publicadas por Jen en sus redes sociales. Los resultados pueden variar según cada piel. En micropigmentación, el color se suaviza tras la cicatrización.</p></div></section>
<section class="sec noir"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Recién hechos</span><h2 class="titulo">Más <em>resultados</em></h2></div><div class="galeria" data-lb>{gal}</div></div></section>
{resenas_html()}{cta_final("Tu <em>transformación</em> empieza aquí")}'''
    escribir('antes-y-despues.html', head('Antes y después · Jen Bustamante Studio', 'Antes y después reales de micropigmentación de labios y cejas, extensiones de pestañas y diseño de cejas en Barcelona.') + nav('antes-y-despues.html') + cuerpo + pie())

def pagina_jen():
    tiempo = ''.join(f'<li class="rv"><small>{a}</small><b>{b}</b><p>{c}</p></li>' for a, b, c in [
        ('Los inicios', 'Desde Colombia, con pasión por la belleza', 'Jeniffer Paola Sierra Bustamante descubre su vocación: ayudar a otras mujeres a verse y sentirse bien.'),
        ('Barcelona', 'Lashes & Brows by Paola Bustamante', 'Empieza su camino en Barcelona como especialista en cejas y pestañas, ganándose la confianza de sus primeras clientas.'),
        ('2024', 'Artista PhiContour y AirBrows · PhiAcademy', 'Se certifica en las técnicas de micropigmentación de PhiAcademy, formada por la Master Marilyn Vildosola en Las Palmas.'),
        ('Hoy', 'Jen Bustamante Studio', 'Su propio estudio en el coworking de belleza Jesanu Co Beauty, junto a la Sagrada Família: un espacio para resaltar tu esencia.'),
        ('Siempre', 'Formación continua', 'Nuevas técnicas, eventos como Vibra Colombia y la misma ilusión del primer día.')])
    mos = ''.join(f'<img class="{c}" src="assets/img/hero/{n}.webp" alt="{a}" loading="lazy">' for n, c, a in [('formacion2', 'g', 'Jen, artista PhiContour certificada'), ('formacion1', 'w', 'Certificado AirBrows con la Master Marilyn Vildosola'), ('formacion3', '', 'Celebración PhiAcademy'), ('formacion4', '', 'Formación PhiAcademy'), ('equipo', 'w', 'Equipo del coworking Jesanu Co Beauty')])
    cuerpo = hero_pagina('assets/img/hero/jen.webp', 'Sobre Jen', 'Hola, soy', 'Jen Bustamante', 'Lashista, micropigmentadora y esteticista. Artista certificada PhiContour y AirBrows. Mi misión: que salgas de cabina sintiéndote tu mejor versión.',
                         f'<a class="btn btn-oro" href="reservar.html">Reserva conmigo</a><a class="btn btn-linea" href="{IG}" target="_blank" rel="noopener">{IG_SVG} Sígueme</a>', lado=True, pos='70% 12%')
    cuerpo += f'''<section class="sec marmol"><div class="wrap grid-2">
 <div class="rv"><span class="eyebrow">Mi historia</span><h2 class="titulo">Belleza, confianza y <em>empoderamiento</em></h2>
 <p class="lead">Jen Bustamante Studio nace de mi pasión por ayudar a otras mujeres a sentirse bellas y seguras. Cada tratamiento está realizado con dedicación, detalle y cuidado para ofrecer resultados naturales y personalizados.</p>
 <p style="margin-top:1rem;color:var(--tinta-2)">Mi negocio puede ser pequeño, pero cada clienta que confía en mí lo hace enorme. Trabajo con amor y dedicación, escuchando lo que necesitas y adaptando cada diseño a tus facciones, tu estilo y tu personalidad. Me formo constantemente porque tú mereces lo mejor.</p>
 <div class="firma">Con amor, Jen</div></div>
 <div class="rv-img" style="max-width:420px;margin-inline:auto;width:100%"><div class="video-srv" style="display:block"><div class="marco-v"><video src="assets/video/jen-presentacion.mp4" poster="assets/video/jen-presentacion.jpg" controls playsinline preload="none"></video></div></div></div>
</div></section>
<section class="sec noir"><div class="wrap grid-2" style="align-items:start"><div class="rv"><span class="eyebrow">Trayectoria</span><h2 class="titulo">Un camino de <em>formación</em></h2><p class="lead">PhiAcademy es una de las academias de micropigmentación más reconocidas del mundo. Ser artista PhiContour y AirBrows significa trabajar con un método preciso, higiene estricta y diseño basado en la proporción del rostro.</p></div>
<ol class="tiempo">{tiempo}</ol></div></section>
<section class="sec-s crema"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Momentos</span><h2 class="titulo">Detrás de <em>cámaras</em></h2></div><div class="mosaico rv">{mos}</div></div></section>
<section class="sec noir"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Especialidades</span><h2 class="titulo">Lo que hago <em>cada día</em></h2></div>{servicios_grid()}</div></section>
{resenas_html()}{cta_final("¿Nos <em>conocemos</em>?", "Reserva tu cita o escríbeme para un asesoramiento gratuito.", "assets/video/gracias.mp4")}'''
    escribir('sobre-jen.html', head('Sobre Jen Bustamante · Artista PhiContour y AirBrows en Barcelona', 'Conoce a Jeniffer Paola Sierra Bustamante: lashista, micropigmentadora y esteticista certificada por PhiAcademy, al frente de Jen Bustamante Studio en Barcelona.') + nav('sobre-jen.html') + cuerpo + pie())

def categoria(nombre):
    if nombre.startswith('tw-local') or nombre.startswith('hl-ubic') or nombre.startswith('hl-estudios') or nombre.startswith('hl-clientes'): return 'estudio'
    if nombre.startswith('hl-labios'): return 'labios'
    if nombre.startswith('hl-'): return None
    man = {'tw-port02': 'pestanas', 'tw-port10': 'pestanas', 'tw-port04': 'labios', 'tw-port08': 'labios', 'tw-port11': 'estudio'}
    if nombre in man: return man[nombre]
    if nombre.startswith('tw-port'): return 'cejas'
    cap = CAPS.get(nombre.rsplit('_', 1)[0], '').lower()
    if 'labio' in cap: return 'labios'
    if 'facial' in cap or 'limpieza' in cap or 'coworking' in cap or 'vibra' in cap or 'espacio' in cap or 'bienvenid' in cap: return 'estudio'
    if any(w in cap for w in ('pestaña', 'lifting', 'lash', 'mirada de impacto', 'miradas')) and not any(w in cap for w in ('cejas perfectas +', 'powder')): return 'pestanas'
    return 'cejas'

def pagina_galeria():
    nombres = sorted(f[:-5] for f in os.listdir(P('assets/img/g')) if f.endswith('.webp'))
    items = [(n, categoria(n)) for n in nombres]
    items = [x for x in items if x[1]]
    # intercalar para que la cuadrícula sea variada
    items.sort(key=lambda x: hash(x[0]) % 997)
    gal = ''.join(f'<a href="assets/img/g/{n}.webp" data-cat="{c}"><img src="assets/img/g/{n}.webp" alt="Trabajo de Jen Bustamante: {c}" loading="lazy"></a>' for n, c in items)
    filtros = ''.join(f'<button data-f="{a}" class="{"on" if a == "todo" else ""}">{b}</button>' for a, b in [('todo', 'Todo'), ('pestanas', 'Pestañas'), ('cejas', 'Cejas'), ('labios', 'Labios'), ('estudio', 'El estudio')])
    vids = ['pestanas', 'micro-cejas', 'labios', 'hilo', 'laminado', 'lifting', 'facial', 'powder', 'extensiones3d', 'micro-curacion', 'diseno-cejas', 'labios-dermapen']
    reels = ''.join(f'<div class="reel rv d{i % 3}"><video src="assets/video/{v}.mp4" poster="assets/video/{v}.jpg" muted loop playsinline data-auto preload="none"></video><button class="sonido" aria-label="Activar sonido"><svg viewBox="0 0 24 24" width="18" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M11 5 6 9H2v6h4l5 4V5zM23 9l-6 6M17 9l6 6"/></svg></button><span class="ig">{IG_SVG}</span></div>' for i, v in enumerate(vids))
    cuerpo = hero_pagina('assets/img/hero/micro-cejas.webp', 'Galería', 'Nuestra', 'galería', f'{len(items)} fotos y {len(vids)} vídeos de trabajos reales del estudio. Filtra por tratamiento y toca cualquier imagen para verla en grande.', f'<a class="btn btn-oro" href="#fotos">Ver fotos</a><a class="btn btn-linea" href="#videos">Ver vídeos</a>')
    cuerpo += f'''<section class="sec crema" id="fotos"><div class="wrap"><div class="filtros" data-objetivo="#gal">{filtros}</div><div class="galeria" id="gal" data-lb>{gal}</div></div></section>
<section class="sec noir" id="videos"><div class="wrap"><div class="centro cab rv"><span class="eyebrow">Reels</span><h2 class="titulo">El estudio en <em>movimiento</em></h2></div><div class="reels">{reels}</div></div></section>
<section class="sec crema"><div class="wrap">{instagram_html(18)}{facebook_html()}</div></section>{cta_final()}'''
    escribir('galeria.html', head('Galería · Jen Bustamante Studio Barcelona', 'Fotos y vídeos reales de extensiones de pestañas, cejas, micropigmentación de labios y del estudio Jen Bustamante en Barcelona.') + nav('galeria.html') + cuerpo + pie())

def pagina_cuidados():
    bloques = ''
    for i, s in enumerate(SERVICIOS):
        a, d = s['cuidados']
        bloques += f'''<details class="rv" {"open" if i == 0 else ""}><summary>{e(s["nombre"])}</summary><div class="r"><div class="cuidados" style="margin-top:.5rem"><div><h4><span>ANTES</span></h4><ul class="lista-oro">{''.join(f"<li>{e(x)}</li>" for x in a)}</ul></div><div><h4><span>DESPUÉS</span></h4><ul class="lista-oro">{''.join(f"<li>{e(x)}</li>" for x in d)}</ul></div></div><p style="margin-top:1rem"><a class="link-oro" href="{s["slug"]}.html">Ver tratamiento</a></p></div></details>'''
    cuerpo = hero_pagina('assets/img/hero/laminado.webp', 'Cuidados', 'Guía de', 'cuidados', 'Los consejos de Jen para preparar tu cita y que tu resultado dure más y luzca perfecto. Guárdala en favoritos.', f'<a class="btn btn-oro" href="#guia">Ver la guía</a><a class="btn btn-linea" href="{wa("¡Hola Jen! Tengo una duda sobre los cuidados de mi tratamiento:")}" target="_blank" rel="noopener">{WA_SVG} Tengo una duda</a>')
    cuerpo += f'''<section class="sec" id="guia"><div class="wrap grid-2" style="align-items:start"><div class="rv" style="position:sticky;top:110px"><span class="eyebrow">Con amor y cuidado</span><h2 class="titulo">Tu resultado, <em>en tus manos</em></h2><p class="lead">Un buen cuidado posterior es la mitad del resultado. Aquí tienes, tratamiento a tratamiento, lo que debes hacer antes y después de tu cita.</p><img src="assets/img/hero/cuidados.webp" alt="Cartel de cuidados posteriores de extensiones de pestañas de Jen Bustamante" loading="lazy" style="margin-top:2rem;max-width:340px;box-shadow:var(--sombra)"></div>
<div class="faq">{bloques}</div></div></section>{cta_final()}'''
    escribir('cuidados.html', head('Cuidados antes y después · Jen Bustamante Studio', 'Guía de cuidados para extensiones y lifting de pestañas, cejas, micropigmentación de cejas y labios, eyeliner y tratamientos faciales.') + nav('cuidados.html') + cuerpo + pie())

def pagina_contacto():
    faq = [('¿Dónde está exactamente el estudio?', f'En {DIR}, dentro del coworking de belleza Jesanu Co Beauty. Al llegar, pregunta por Jen en el espacio.'),
           ('¿Cómo puedo reservar?', 'Online desde esta web (eliges tus tratamientos y luego día y hora en la agenda del estudio) o por WhatsApp al 635 89 10 97.'),
           ('¿Puedo pagar con tarjeta?', 'Sí, se acepta efectivo y tarjeta.'),
           ('¿Hacéis asesoramiento gratuito?', 'Sí. Escríbenos por WhatsApp con tu duda o una foto y te recomendamos el tratamiento más adecuado. Para micropigmentación existe además la valoración de primera visita con prueba de alergia.'),
           ('¿Atendéis en inglés?', 'Jen atiende principalmente en español y se defiende en inglés. ¡No dudes en escribir!'),
           ('¿Cómo llego en transporte público?', 'Metro Sagrada Família (L2 y L5) o Encants (L2), a unos cinco minutos a pie.')]
    faq_h = ''.join(f'<details class="rv"><summary>{e(q)}</summary><div class="r"><p>{e(r)}</p></div></details>' for q, r in faq)
    cuerpo = hero_pagina('assets/img/hero/contacto.webp', 'Contacto', 'Hablemos,', 'te esperamos', 'Junto a la Sagrada Família. Escríbenos por WhatsApp, llámanos o reserva online cuando quieras.', f'<a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a><a class="btn btn-oro" href="reservar.html">Reservar online</a><a class="btn btn-linea" href="tel:+{WA}">{ico("tel")} Llamar</a>')
    cuerpo += ubicacion_html() + f'''<section class="sec"><div class="wrap-s"><div class="centro cab rv"><span class="eyebrow">Antes de venir</span><h2 class="titulo">Preguntas <em>frecuentes</em></h2></div><div class="faq">{faq_h}</div></div></section>
<section class="sec crema"><div class="wrap">{instagram_html(6)}{facebook_html()}</div></section>{cta_final()}'''
    escribir('contacto.html', head('Contacto y ubicación · Jen Bustamante Studio Barcelona', f'Jen Bustamante Studio: {DIR}. Tel. y WhatsApp {TEL}. Horario, mapa y cómo llegar.') + nav('contacto.html') + cuerpo + pie())

if __name__ == '__main__':
    pagina_inicio()
    for s in SERVICIOS: pagina_servicio(s)
    pagina_servicios(); pagina_reservar(); pagina_antes(); pagina_jen(); pagina_galeria(); pagina_cuidados(); pagina_contacto()

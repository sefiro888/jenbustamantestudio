# Jen Bustamante Studio · web demo

Web estática premium (noir + oro + mármol) para Jen Bustamante Studio, Barcelona.

## Cómo verla
```
python -m http.server 8090 --bind 127.0.0.1
```
Abrir http://localhost:8090 (también hay `.claude/launch.json` con la configuración `jen-web`).

## Cómo regenerar
Todo el HTML sale de `tools/build.py` (no editar los `.html` a mano):
```
python -X utf8 tools/build.py
```
- `tools/carta.py` → carta completa de Treatwell (48 servicios con `menuItemId` + `optionId`, precio y duración).
- `tools/servicios.py` → contenido de las 10 páginas de servicio (intro, ficha, proceso, carta, galería, vídeo, antes/después, cuidados, FAQ, relacionados).
- `assets/css/estilo.css`, `assets/js/main.js` → diseño e interacción.

## Páginas (18)
`index.html` · 10 servicios (`extensiones-de-pestanas`, `lifting-de-pestanas`, `diseno-de-cejas-con-hilo`, `laminado-de-cejas`, `micropigmentacion-de-cejas`, `micropigmentacion-de-labios`, `eyeliner-permanente`, `limpieza-facial`, `tratamientos-faciales`, `maquillaje`) · `servicios` · `reservar` · `antes-y-despues` · `sobre-jen` · `galeria` · `cuidados` · `contacto`.

## Reserva integrada (Treatwell)
Cada botón «Reservar» añade el servicio exacto a una cesta lateral (localStorage). «Ver horas disponibles» abre:
```
https://www.treatwell.es/availability?venueId=432199&proposedServices=[{"menuItemId":"TR…","optionIds":["…"]}, …]
```
(URL-encoded). Abre directamente «Elige hora» con todos los servicios en la cesta. Verificado con 2 servicios el 12/12/2026. Sin `optionIds` Treatwell da error. Alternativa: WhatsApp con mensaje prellenado. `?reservar=<clave>` en cualquier URL añade ese servicio al abrir.

## Fuentes de contenido
- Instagram @jenbustamantestudio (76 publicaciones, 10 destacados) → `data/instagram-full.json`, medios en `assets/ig/` (originales) y `assets/img/{g,ig,hl}` (optimizados). Scripts: `tools/descargar_instagram.py`, `tools/preparar_imagenes.py`, `tools/preparar_redes.py`, `tools/videos.py`.
- Treatwell: carta, valoraciones (4,9 · 44 opiniones) y reseñas textuales (nombres de pila o «clienta verificada»).
- Google: 5,0 · 22 reseñas. Facebook: espejo de Instagram (plugin de página embebido).
- Logo y pared de mármol: `assets/originales/` (copias de los archivos del cliente en la raíz).

## Pendiente / a confirmar con el cliente
- Vigencia de promociones (packs 79/89/99 €, miércoles de pestañas, diseño de cejas gratis): en la web llevan aviso «consulta vigencia».
- Los precios mostrados son los base de Treatwell; allí pueden aparecer descuentos.
- Textos legales (aviso legal, privacidad, cookies) si se publica.
- Logo real recortado del PNG del cliente con fondo transparente: `assets/img/logo-jb.webp` (intro), `logo-jb-160.webp` (barra de menú, transición de reserva), `monograma-jb.webp` (sello giratorio), `favicon.png`. Si el cliente tiene el logo vectorial, mejor sustituirlos.
- Redes con colores corporativos: función `redes_color()` en `build.py` (barra de menú ≥1340 px, carril lateral fijo en escritorio, menú móvil, pie).

## Portadas del inicio (a elegir)
- 6 portadas en `index.html`, generadas por `portadas()` en `build.py`: 1 Tríptico de vídeo · 2 La pared del estudio · 3 Editorial con Jen · 4 Galería en movimiento · 5 Vídeo cinematográfico · 6 Mosaico de trabajos.
- Se cambian con el selector flotante (abajo a la izquierda; en móvil, encima de la barra inferior) o con `index.html?portada=N`. La elección se recuerda en el navegador.
- Cuando el cliente elija una: dejar solo esa sección en `portadas()` y quitar el `.selector-portada`.
- Intro: `intro_html()` — trazo del aro, revelado del logo, destello, lema y el logo vuela hasta la barra de menú. Una vez por sesión.
- Móvil: barra inferior fija (Tratamientos, Instagram, Reservar, WhatsApp, Info) y hoja de información con estado abierto/cerrado según el horario.

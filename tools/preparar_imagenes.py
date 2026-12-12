"""Optimiza imágenes seleccionadas a assets/img (webp). Recorta pares antes/después."""
import os
from PIL import Image, ImageOps
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = lambda *a: os.path.join(R, *a)
os.makedirs(P('assets/img/g'), exist_ok=True); os.makedirs(P('assets/img/ad'), exist_ok=True)
def save(src, dst, w=1000, crop=None, q=80):
    im = ImageOps.exif_transpose(Image.open(P(src))).convert('RGB')
    if crop: im = im.crop(crop)
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(P('assets/img', dst), 'WEBP', quality=q, method=6)
ig = 'assets/ig/posts/'; hl = 'assets/ig/hl/'; tw = 'assets/tw/'
# Antes / después (recortes de composiciones reales publicadas por la clienta)
save(ig+'CzTxBptthJy_01.jpg', 'ad/labios1-antes.webp', 1200, (0, 150, 1440, 870))
save(ig+'CzTxBptthJy_01.jpg', 'ad/labios1-despues.webp', 1200, (0, 800, 1440, 1520))
save(ig+'DSTANghghaR_01.jpg', 'ad/cejas1-antes.webp', 700, (40, 800, 516, 1560))
save(ig+'DSTANghghaR_01.jpg', 'ad/cejas1-despues.webp', 700, (520, 800, 996, 1560))
save(ig+'C4qOH1FIbLD_01.jpg', 'ad/pestanas1-antes.webp', 700, (175, 92, 492, 352))
save(ig+'C4qOH1FIbLD_01.jpg', 'ad/pestanas1-despues.webp', 700, (40, 400, 357, 660))
save(ig+'DCe7qUlIfBv_01.jpg', 'ad/powder-antes.webp', 700, (800, 1020, 1440, 1792))
save(ig+'DCe7qUlIfBv_02.jpg', 'ad/powder-despues.webp', 900)
# Galería general: todas las fotos de trabajos (sin carteles) en tamaño web
import glob
skip = {'C3AeEQFoKl3','C3m-nq2oTj9','C4qOH1FIbLD','C5awdo2I4GS','C6D6OK_txqN','C6G32dktrCj','C7OyW4Hoj35','C_ahMF8NGHw','C_lcHTcIPnM','DBZTA88NGGt','DP6LUz1iKqj_01','DSTANghghaR','DYffcFoDUkj_01','DYffcFoDUkj_02','DYffcFoDUkj_03','Da54dhfDLZR','DbqG6FvtdcI','Dd9knDKiL2q_01','DfcXqdxCEo3_01','DaxPvxLDSFN_01','CzTxBptthJy','DYFrJBPtPyr','DZskDV_t9Ls','DV4A9LEDeBX','C5a9HnLIG25','C30nZDUoL2F','C7E5u0PKjJX','C4szjAItAD0','C76eY3fNeX1','C6WHyKstY1H_03','DPosQ1CjZZM','DTlTbhXjbML','Dcn0ExJtFIv','Dfp49WjN9a1','C__e8oiN8Wg','DQb1bQxCGs0','DRzzwCzjTzg_03'}
n = 0
for f in sorted(glob.glob(P(ig, '*.jpg'))):
    b = os.path.basename(f)[:-4]
    if any(b.startswith(s) for s in skip): continue
    save(os.path.relpath(f, R), 'g/' + b + '.webp', 900, q=78); n += 1
for f in sorted(glob.glob(P(tw, '*.jpg'))):
    b = os.path.basename(f)[:-4]; save(os.path.relpath(f, R), 'g/tw-' + b + '.webp', 1280, q=80); n += 1
for b in ['estudios_02','estudios_09','estudios_12','estudios_14','estudios_15','labios_03','labios_04','labios_05','labios_06','labios_10','labios_11','ubicacin_03','ubicacin_09','clientes_07','clientes_13','clientes_14','precios_11','cuidados-post_01','precios_07','precios_10','precios_08','precios_06']:
    save(hl + b + '.jpg', 'g/hl-' + b + '.webp', 900, q=78); n += 1
# Marca
save('assets/originales/Gemini_Generated_Image_86dmtm86dmtm86dm.jpeg', 'marmol.webp', 1200, q=72)
save('assets/originales/Gemini_Generated_Image_86dmtm86dmtm86dm.jpeg', 'marmol-h.webp', 1800, (0, 400, 1530, 1700), q=70)
save('assets/originales/Gemini_Generated_Image_wnvsg4wnvsg4wnvs.jpeg', 'logo-marmol.webp', 1100, q=85)
save('assets/originales/Gemini_Generated_Image_z4wjk3z4wjk3z4wj.png', 'logo-oro.webp', 900, q=85)
save('assets/originales/Gemini_Generated_Image_wnvsg4wnvsg4wnvs.jpeg', 'og.jpg'.replace('.jpg','.webp'), 1200, q=80)
Image.open(P('assets/originales/Gemini_Generated_Image_wnvsg4wnvsg4wnvs.jpeg')).convert('RGB').resize((1200,1200)).crop((0,285,1200,915)).save(P('assets/img/og.jpg'), quality=82)
Image.open(P('assets/originales/Gemini_Generated_Image_wnvsg4wnvsg4wnvs.jpeg')).convert('RGB').crop((330,330,1718,1718)).resize((192,192)).save(P('assets/img/favicon.png'))
print(n, 'imágenes de galería')
# Cabeceras (máxima resolución disponible)
os.makedirs(P('assets/img/hero'), exist_ok=True)
H = {'extensiones': ig+'DcyyMavjYhg_01.jpg', 'lifting': ig+'DHGp1_uxMTg_01.jpg', 'hilo': ig+'C0w9J1ioxWU_02.jpg',
     'laminado': ig+'DJzTvbyCeUR_02.jpg', 'micro-cejas': ig+'DfcXqdxCEo3_04.jpg', 'labios': ig+'Dcg0VQ-DVFn_03.jpg',
     'eyeliner': hl+'labios_10.jpg', 'faciales': ig+'DPlsD1liF8y_01.jpg', 'servicios': tw+'local01.jpg', 'contacto': tw+'local02.jpg',
     'galeria': ig+'DSH9mg9CO1a_04.jpg', 'antes': ig+'DCe7qUlIfBv_02.jpg', 'jen': ig+'DYffcFoDUkj_04.jpg', 'jen2': hl+'ubicacin_09.jpg',
     'formacion1': ig+'C5awdo2I4GS_01.jpg', 'formacion2': ig+'C_lcHTcIPnM_01.jpg', 'formacion3': ig+'C5awdo2I4GS_09.jpg', 'formacion4': ig+'C5awdo2I4GS_02.jpg',
     'certificado': ig+'C_ahMF8NGHw_01.jpg', 'equipo': ig+'DRzzwCzjTzg_01.jpg', 'local3': tw+'local07.jpg', 'cuidados': hl+'cuidados-post_01.jpg',
     'pack': hl+'precios_07.jpg', 'carta': hl+'precios_10.jpg', 'promo-hilo': hl+'precios_06.jpg', 'promo-facial': hl+'precios_08.jpg',
     'micro-cejas2': ig+'Dd9knDKiL2q_02.jpg', 'labios2': ig+'DaxPvxLDSFN_02.jpg', 'powder': ig+'DCe7qUlIfBv_03.jpg', 'pestanas3d': ig+'DSH9mg9CO1a_01.jpg'}
for k, v in H.items(): save(v, 'hero/' + k + '.webp', 1600, q=80)

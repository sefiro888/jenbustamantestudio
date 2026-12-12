"""Hoja de contactos: python hoja.py salida.jpg img1 img2 ... (numeradas)"""
import sys
from PIL import Image, ImageDraw
out, fs = sys.argv[1], sys.argv[2:]
W = 240; cols = 6; rows = (len(fs) + cols - 1) // cols
sheet = Image.new('RGB', (cols * W, rows * (W + 20)), 'white'); d = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    try:
        im = Image.open(f).convert('RGB'); im.thumbnail((W, W))
        x, y = (i % cols) * W, (i // cols) * (W + 20)
        sheet.paste(im, (x, y)); d.text((x + 4, y + W + 3), f.replace('\\', '/').split('/')[-1][:34], fill='black')
    except Exception as e: print(f, e)
sheet.save(out, quality=85); print(out, sheet.size)

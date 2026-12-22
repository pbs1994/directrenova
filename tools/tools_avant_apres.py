"""Paires avant / après envoyées par le client (WhatsApp) -> WebP 800w + 1600w améliorés.
Usage : python3 tools/tools_avant_apres.py <dossier_source>  (fichiers <nom>-avant.jpg / <nom>-apres.jpg)"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tools_enhance import enhance

SRC = sys.argv[1]
OUT = "assets/img/avant-apres"
os.makedirs(OUT, exist_ok=True)
for f in sorted(os.listdir(SRC)):
    if not f.endswith(".jpg"):
        continue
    im = enhance(Image.open(os.path.join(SRC, f)))
    name = "aa-" + f[:-4]
    for w in (1600, 800):
        c = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        c.save(f"{OUT}/{name}-{w}.webp", "WEBP", quality=82, method=6)
    print(name, im.size)

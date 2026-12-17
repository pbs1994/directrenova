"""Convert original chantier photos to WebP (1600w + 800w). Run once: python3 tools_images.py <src_dir>"""
import sys, os
import math
from PIL import Image, ImageOps, ImageStat, ImageEnhance
SRC = sys.argv[1]
MAP = {
 "sdb-avant": "c51682cede7b4f2699044ee1e3311752~mv2.png",
 "sdb-apres": "2c3c61cf17ba469d8c7adbd727ede5d9~mv2.png",
 "sdb-bleue": "a785f085895f4e8fa3dc8b70eac0b606~mv2.png",
 "sdb-douche-italienne": "bb84e2ef2f2846a0bad1d7f61716daa9~mv2.jpeg",
 "sdb-douche-double": "5789d7a37e704002b84a16b4bdb5a876~mv2.png",
 "sdb-double-vasque": "f42b8dd9396d45ea9f6de467ec44fc38~mv2.png",
 "wc-lave-mains": "ca3eacfe6f294e158d8b889c9b28aff3~mv2.png",
 "peinture-plafond": "1f156a8a222d478997edf4353245e21b~mv2.png",
 "peinture-chantier": "11d74a41f5494b58a0c2bd5412d947f0~mv2.png",
 "enduit-bandes-placo": "2a0efb61f5134b028ee55d10559d61f8~mv2.jpeg",
 "plafond-fini": "d08828233d694d90808516df3a153f62~mv2.jpeg",
 "combles-peints": "650de704c53742ccba0573c9eb7ce053~mv2.png",
 "escalier-peint": "e670a7ddf18c48ab9515dd3d9e394e8d~mv2.png",
 "couloir-combles": "6cb725e4f2184aa1aa4b1c6a6a0e3b23",  # placeholder fixed below
 "rails-cloison": "1f0230915adf42259463aea23c7600f7~mv2.png",
 "verriere": "3cbb64e0f8d84e68840940fb1405b5ae~mv2.png",
 "cloison-combles": "c51ca6b2e9cd423d9796fa0475a3dbcf~mv2.jpeg",
 "doublage-avant": "c058b73bc2af499ca5fbd8cdf847259d~mv2.jpeg",
 "doublage-apres": "a3eb828ad5774afda28691b9141ecd1b~mv2.png",
 "carrelage-pose": "39525b1d359943d1960a9ea1ad208e5e~mv2.jpeg",
 "sol-piece-fini": "00003d681b134917b573230cda7a2544~mv2.jpeg",
 "sol-stratifie": "271ae6cff2634becbe326e325753a535~mv2.jpeg",
 "escalier-sol": "66c07f4bea7f4887b793c14f718e9ee8~mv2.jpeg",
 "parquet-chevron": "6611487b703d4021a9ecda2735e6f7c6~mv2.png",
 "salon-moulures": "3ebf6dec31824f8587a4550b1700b761~mv2.png",
 "cuisine-ilot": "332e56cd9bca40e1a1810113637b6d3c~mv2.png",
 "cuisine-ouverte": "5f8b3512e4cb489f92a1333d5e51355d~mv2.png",
 "chambre": "2e1f0b82ea904175af41f241d60a5e61~mv2.png",
}
MAP["couloir-combles"] = "6cb725e49ffa4d6bb64e0805e3d18b8f~mv2.png"
OUT = "assets/img/chantiers"


def tone(im):
    """Éclaircit doucement les photos sombres (gamma sur les tons moyens, hautes lumières préservées)."""
    mean = ImageStat.Stat(im.convert("L")).mean[0]
    if mean < 145:
        g = max(0.78, math.log(150 / 255) / math.log(mean / 255))
        lut = [round(255 * (i / 255) ** g) for i in range(256)]
        im = im.point(lut * 3)
    return ImageEnhance.Color(im).enhance(1.04)
os.makedirs(OUT, exist_ok=True)
for name, f in MAP.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, "d96bb0_" + f))).convert("RGB")
    im = tone(im)
    for w in (1600, 800):
        c = im.copy()
        if c.width > w:
            c = c.resize((w, round(c.height * w / c.width)), Image.LANCZOS)
        c.save(f"{OUT}/{name}-{w}.webp", "WEBP", quality=78, method=6)
    print(name, im.size)

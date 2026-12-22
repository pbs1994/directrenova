"""Amélioration douce des photos de chantier (WhatsApp / iPhone) :
balance des blancs, niveaux, ombres, saturation, netteté. Pas d'IA, pas de recadrage."""
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageStat


def white_balance(im, strength=0.6):
    r, g, b = ImageStat.Stat(im).mean
    m = (r + g + b) / 3
    gains = [min(1.25, max(0.82, 1 + strength * (m / c - 1))) for c in (r, g, b)]
    ch = [c.point(lambda v, k=k: min(255, int(v * k + .5))) for c, k in zip(im.split(), gains)]
    return Image.merge("RGB", ch)


def levels(im, cutoff=0.4):
    """Étire les niveaux sur la luminance seulement, pour ne pas décaler les couleurs."""
    y, cb, cr = im.convert("YCbCr").split()
    y = ImageOps.autocontrast(y, cutoff=cutoff)
    return Image.merge("YCbCr", (y, cb, cr)).convert("RGB")


def lift_shadows(im):
    mean = ImageStat.Stat(im.convert("L")).mean[0]
    if mean >= 140:
        return im
    gamma = max(0.78, min(1.0, (mean / 140) ** 0.6))
    lut = [min(255, int(255 * (i / 255) ** gamma + .5)) for i in range(256)]
    return im.point(lut * 3)


def enhance(im):
    im = ImageOps.exif_transpose(im).convert("RGB")
    im = white_balance(im)
    im = levels(im)
    im = lift_shadows(im)
    im = ImageEnhance.Color(im).enhance(1.06)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=3))
    return im

#!/usr/bin/env python3
"""Génère le site statique DirectRenova dans public/.

Usage : python3 build.py
Les textes et données sont dans content.py, la mise en page dans templates/.
Le dossier public/ est à déposer tel quel dans le dossier www/ de l'hébergement OVH.
"""
import json
import math
import shutil
import time
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup, escape

import content as C

ROOT = Path(__file__).parent
OUT = ROOT / "public"

SITE = {
    "url": "https://www.directrenova.com",
    "email": "directrenova@hotmail.com",
    "google": "https://www.google.com/maps?cid=12270250163001337065",
    "year": 2026,
    "version": time.strftime("%Y%m%d%H%M"),
}

COMMUNES = [
    {"n": n, "cp": cp, "d": d["code"], "lat": lat, "lon": lon}
    for d in C.DEPTS for (n, cp, lat, lon) in d["communes"]
]


def zone_map():
    """Carte : départements 77/91/94 en fond, zone réelle d'intervention autour de Cesson mise en avant."""
    import math
    d = json.loads((ROOT / "data" / "idf.json").read_text())
    served = {"77": "Seine-et-Marne", "91": "Essonne", "94": "Val-de-Marne"}
    # Projection calée sur deux points connus de la carte (Cesson et Paris)
    (cx, cy), (px, py) = d["cesson"], d["paris"]
    c_lat, c_lon, p_lat, p_lon = 48.563, 2.603, 48.8566, 2.3522
    kx, ky = (cx - px) / (c_lon - p_lon), (cy - py) / (c_lat - p_lat)
    proj = lambda lat, lon: (cx + (lon - c_lon) * kx, cy + (lat - c_lat) * ky)
    pts = [proj(lat, lon) for dep in C.DEPTS for (_, _, lat, lon) in dep["communes"]]
    # Enveloppe convexe des communes, élargie puis lissée
    pts = sorted(set(pts))
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for q in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], q) <= 0: up.pop()
        up.append(q)
    hull = lo[:-1] + up[:-1]
    # Contour arrondi : enveloppe décalée de `pad` avec arcs aux sommets (somme de Minkowski avec un disque)
    pad = 34
    mx = sum(x for x, _ in hull) / len(hull); my = sum(y for _, y in hull) / len(hull)
    def normal(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        nx, ny = dy / n, -dx / n
        mxp, myp = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if (mxp + nx - mx) ** 2 + (myp + ny - my) ** 2 < (mxp - mx) ** 2 + (myp - my) ** 2: nx, ny = -nx, -ny
        return math.atan2(ny, nx)
    n = len(hull); ring = []
    for i in range(n):
        a1 = normal(hull[i - 1], hull[i]); a2 = normal(hull[i], hull[(i + 1) % n])
        da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        steps = max(2, int(abs(da) / 0.15))
        for k in range(steps + 1):
            a = a1 + da * k / steps
            ring.append((hull[i][0] + pad * math.cos(a), hull[i][1] + pad * math.sin(a)))
    path = [f"M{ring[0][0]:.1f},{ring[0][1]:.1f}"] + [f"L{x:.1f},{y:.1f}" for x, y in ring[1:]]
    zone = "".join(path) + "Z"
    x0, y0, w, h = 290, 190, 520, 520
    out = [f'<svg class="idf" viewBox="{x0} {y0} {w} {h}" role="img" '
           'aria-label="Carte : nous intervenons autour de Cesson, de Serris et Bussy-Saint-Georges au nord jusqu\'à Fontainebleau au sud, et dans les communes proches de l\'Essonne et du Val-de-Marne">']
    for code, p in sorted(d["paths"].items(), key=lambda kv: kv[0] in served):
        cls = f"dep d{code}" + (" on" if code in served else "")
        out.append(f'<path class="{cls}" d="{p}"/>')
    out.append(f'<path class="zone" d="{zone}"/>')
    labels = {"77": (750, 470), "91": (345, 600), "94": (500, 352)}
    for code, (x, y) in labels.items():
        out.append(f'<text class="dep-num" x="{x}" y="{y}">{code}</text>')
    towns = [("Serris", 48.857, 2.786, "start"), ("Bussy-St-Georges", 48.841, 2.701, "end"),
             ("Créteil", 48.790, 2.455, "end"), ("Évry", 48.629, 2.440, "end"),
             ("Melun", 48.540, 2.660, "start"), ("Fontainebleau", 48.405, 2.701, "start")]
    for name, lat, lon, anchor in towns:
        x, y = proj(lat, lon); dx = 10 if anchor == "start" else -10
        dy = 24 if name == "Melun" else 5
        out.append(f'<g class="city town"><circle cx="{x:.1f}" cy="{y:.1f}" r="4"/><text x="{x + (6 if name == "Melun" else dx):.1f}" y="{y + dy:.1f}" text-anchor="{anchor}">{name}</text></g>')
    out.append(f'<g class="city paris"><circle cx="{px}" cy="{py}" r="5"/><text x="{px - 12}" y="{py - 12}" text-anchor="end">Paris</text></g>')
    out.append(f'<g class="city home"><circle class="halo" cx="{cx}" cy="{cy}" r="18"/><circle cx="{cx}" cy="{cy}" r="7"/>'
               f'<text x="{cx + 16}" y="{cy + 6}">Cesson</text></g>')
    out.append("</svg>")
    return Markup("".join(out))


def gallery_all():
    """Toutes les photos, sans doublon ; une photo peut relever de plusieurs métiers."""
    order, by_img = [], {}
    for s in C.SERVICES:
        for g in s["gallery"]:
            if g["img"] not in by_img:
                by_img[g["img"]] = {**g, "cats": [], "color": s["color"]}
                order.append(g["img"])
            by_img[g["img"]]["cats"].append(s["slug"])
    return [by_img[i] for i in order]


def schema():
    data = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "@id": SITE["url"] + "/#entreprise",
        "name": "DirectRenova",
        "url": SITE["url"] + "/",
        "logo": SITE["url"] + "/assets/img/logo-mark.png",
        "image": SITE["url"] + "/assets/img/og-image.jpg",
        "telephone": "+33760179824",
        "email": SITE["email"],
        "founder": {"@type": "Person", "name": "Gaspar Pastor Calderon"},
        "hasMap": SITE["google"],
        "sameAs": [SITE["google"]],
        "address": {
            "@type": "PostalAddress", "streetAddress": "4 Square de Belle Dame", "postalCode": "77240",
            "addressLocality": "Cesson", "addressRegion": "Île-de-France", "addressCountry": "FR",
        },
        "areaServed": [{"@type": "City", "name": c["n"]} for c in COMMUNES],
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "00:00", "closes": "23:59",
        },
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{SITE['url']}/{s['slug']}/"}}
            for s in C.SERVICES
        ],
    }
    return json.dumps(data, ensure_ascii=False)


def faq_schema(items):
    return json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items],
    }, ensure_ascii=False)


def crumbs_schema(crumbs):
    return json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE["url"] + p}
            for i, (n, p) in enumerate(crumbs)
        ],
    }, ensure_ascii=False)


def french_spacing(html):
    """Espace insécable avant : ; ? ! et à l'intérieur des guillemets."""
    for a, b in ((" :", "\u00a0:"), (" ;", "\u00a0;"), (" ?", "\u00a0?"), (" !", "\u00a0!"),
                 ("« ", "«\u00a0"), (" »", "\u00a0»")):
        html = html.replace(a, b)
    return html


def bust_assets():
    """Ajoute ?v=<empreinte> à chaque fichier de /assets/ cité dans le HTML et le CSS.
    Les fichiers sont servis avec un cache d'un an (immutable) : sans cela, une photo
    remplacée sous le même nom resterait l'ancienne chez les visiteurs."""
    import hashlib, re
    cache = {}
    def ver(rel):
        if rel not in cache:
            f = ROOT / rel.lstrip("/")
            cache[rel] = hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.is_file() else None
        return cache[rel]
    pat = re.compile(r'(/assets/[A-Za-z0-9_./-]+\.(?:webp|jpe?g|png|svg|avif|mp4|webm|woff2))(?![?\w])')
    def sub(m):
        v = ver(m.group(1))
        return f"{m.group(1)}?v={v}" if v else m.group(1)
    files = list(OUT.rglob("*.html")) + list((OUT / "assets" / "css").glob("*.css"))
    for f in files:
        t = f.read_text(encoding="utf-8")
        n = pat.sub(sub, t)
        if n != t:
            f.write_text(n, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)
    shutil.copytree(ROOT / "assets", OUT / "assets")

    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)
    env.tests["contains"] = lambda seq, item: item in seq
    SITE["schema"] = schema()
    communes_js = [{"n": c["n"], "cp": c["cp"], "d": c["d"]} for c in COMMUNES]
    common = {
        "site": SITE, "services": C.SERVICES, "communes": COMMUNES, "depts": C.DEPTS,
        "communes_json": Markup(json.dumps(communes_js, ensure_ascii=False)),
        "zone_map": zone_map(), "faq": C.FAQ, "pro": C.PRO, "tiktok": C.TIKTOK, "avant_apres": C.AVANT_APRES, "engagements": C.ENGAGEMENTS,
        "complete_icon": C.ICONS["complete"],
    }
    pages = []

    def render(tpl, path, page, **ctx):
        page = {"path": path, **page}
        if page.get("breadcrumbs"):
            page["breadcrumb_schema"] = crumbs_schema(page["breadcrumbs"])
        html = french_spacing(env.get_template(tpl).render(page=page, **common, **ctx))
        target = OUT / path.strip("/") / "index.html" if path.endswith("/") else OUT / path.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")
        if not page.get("noindex"):
            pages.append(path)

    home = ("Accueil", "/")
    render("index.html", "/", {
        "title": "DirectRenova | Rénovation intérieure en Seine-et-Marne (77)",
        "description": "Rénovation intérieure de A à Z en Seine-et-Marne, Essonne et Val-de-Marne : peinture, plâtrerie, sols, salles de bains, cuisines. Un seul interlocuteur, devis gratuit.",
        "extra_schema": faq_schema(C.FAQ),
    }, reviews=C.REVIEWS, slides=C.HERO_SLIDES, carousel=C.CAROUSEL)

    render("services.html", "/services/", {
        "title": "Nos services de rénovation intérieure | DirectRenova",
        "description": "Peinture, plâtrerie et isolation, parquet et carrelage, salles de bains, cuisines, création de pièces : les services de DirectRenova en Seine-et-Marne.",
        "breadcrumbs": [home, ("Services", "/services/")],
    })
    for s in C.SERVICES:
        render("service.html", f"/{s['slug']}/", {
            "title": s["title"], "description": s["description"],
            "breadcrumbs": [home, ("Services", "/services/"), (s["name"], f"/{s['slug']}/")],
        }, svc=s)

    render("realisations.html", "/realisations/", {
        "title": "Nos réalisations : photos de chantiers | DirectRenova",
        "description": "Photos de chantiers de rénovation intérieure en Seine-et-Marne, Essonne et Val-de-Marne : salles de bains, peinture, sols, cloisons, cuisines.",
        "breadcrumbs": [home, ("Réalisations", "/realisations/")],
    }, gallery=gallery_all())

    render("about.html", "/a-propos/", {
        "title": "À propos de DirectRenova | Rénovation intérieure à Cesson (77)",
        "description": "DirectRenova, entreprise de rénovation intérieure basée à Cesson (77), dirigée par Gaspar Pastor Calderon. Un seul interlocuteur, du devis aux finitions.",
        "breadcrumbs": [home, ("À propos", "/a-propos/")],
    }, values=C.ABOUT_VALUES)

    render("contact.html", "/contact/", {
        "title": "Contact et devis gratuit | DirectRenova",
        "description": "Demandez un devis gratuit pour vos travaux de rénovation intérieure en Seine-et-Marne, Essonne et Val-de-Marne. 07 60 17 98 24.",
        "breadcrumbs": [home, ("Contact", "/contact/")],
    })

    for tpl, path, h1, title in [
        ("content_mentions.html", "/mentions-legales/", "Mentions légales", "Mentions légales | DirectRenova"),
        ("content_confidentialite.html", "/politique-de-confidentialite/", "Politique de confidentialité", "Politique de confidentialité | DirectRenova"),
    ]:
        body = env.get_template(tpl).render(**common)
        render("legal.html", path, {
            "title": title, "h1": h1, "description": f"{h1} du site directrenova.com.",
            "breadcrumbs": [home, (h1, path)],
        }, body=body)

    render("simple.html", "/merci/", {
        "title": "Demande envoyée | DirectRenova", "noindex": True,
        "h1": "Demande envoyée.", "description": "Votre demande a bien été envoyée.",
        "text": "Merci. Nous vous rappelons rapidement pour convenir d'une visite.",
    })
    render("simple.html", "/404.html", {
        "title": "Page introuvable | DirectRenova", "noindex": True,
        "h1": "Cette page n'existe pas.", "description": "Page introuvable.",
        "text": "L'adresse a peut-être changé avec la nouvelle version du site. Les services, réalisations et le formulaire de devis sont accessibles depuis l'accueil.",
    })

    today = time.strftime("%Y-%m-%d")
    urls = "\n".join(f"  <url><loc>{SITE['url']}{p}</loc><lastmod>{today}</lastmod></url>" for p in pages)
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n",
        encoding="utf-8")
    bust_assets()
    print(f"{len(pages)} pages indexables générées dans {OUT}")


if __name__ == "__main__":
    main()

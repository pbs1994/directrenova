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
    """Carte schématique : communes placées selon leurs coordonnées réelles autour de Cesson."""
    lat0, lon0 = 48.563, 2.603
    kx = 111.32 * math.cos(math.radians(lat0)) * 10  # 10 px par km
    ky = 111.0 * 10
    pts = []
    for c in COMMUNES:
        x = (c["lon"] - lon0) * kx
        y = -(c["lat"] - lat0) * ky
        pts.append((c, round(x, 1), round(y, 1)))
    xs = [p[1] for p in pts]
    ys = [p[2] for p in pts]
    pad = 70
    x0, x1 = min(xs) - pad - 110, max(xs) + pad + 40
    y0, y1 = min(ys) - pad, max(ys) + pad
    w, h = x1 - x0, y1 - y0
    out = [f'<svg class="zmap" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" role="img" '
           f'aria-label="Carte des {len(COMMUNES)} communes desservies autour de Cesson">']
    out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" class="zmap-bg"/>')
    for r, lab in ((100, "10 km"), (200, "20 km"), (300, "30 km")):
        out.append(f'<circle r="{r}" class="ring"/>')
        out.append(f'<text x="{r * 0.707 + 6:.0f}" y="{r * 0.707 + 4:.0f}" class="ring-label">{lab}</text>')
    # Direction de Paris, indiquée dans l'angle haut gauche
    px = (2.352 - lon0) * kx
    py = -(48.857 - lat0) * ky
    d = math.hypot(px, py)
    ux, uy = px / d, py / d
    ax, ay = x0 + 34, y0 + 40
    out.append(f'<g class="paris"><path d="M{ax + 18 * -ux:.0f} {ay + 18 * -uy:.0f} L{ax:.0f} {ay:.0f} M{ax:.0f} {ay:.0f} l9 1 M{ax:.0f} {ay:.0f} l1 9"/>'
               f'<text x="{ax + 22:.0f}" y="{ay + 8:.0f}">Paris, {d / 10:.0f} km</text></g>')
    for c, x, y in sorted(pts, key=lambda p: p[0]["n"] == "Cesson"):
        cls = "pt d" + c["d"] + (" lab" if c["n"] in C.MAP_LABELS else "") + (" home" if c["n"] == "Cesson" else "")
        anchor = C.MAP_LABELS.get(c["n"]) or ("end" if x > 120 else "start")
        tx = x - 10 if anchor == "end" else x + 10
        out.append(f'<g class="{cls}" data-n="{escape(c["n"])}"><circle cx="{x}" cy="{y}" r="{9 if c["n"] == "Cesson" else 5.5}"/>'
                   f'<text x="{tx}" y="{y + 4}" text-anchor="{anchor}">{escape(c["n"])}</text></g>')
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
        "zone_map": zone_map(), "faq": C.FAQ, "promises": C.PROMISES, "steps": C.STEPS,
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
    print(f"{len(pages)} pages indexables générées dans {OUT}")


if __name__ == "__main__":
    main()

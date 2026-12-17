#!/usr/bin/env python3
"""Génère le site statique DirectRenova dans public/.

Usage : python3 build.py
Le dossier public/ est à déposer tel quel dans le dossier www/ de l'hébergement OVH.
"""
import json
import shutil
import time
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
OUT = ROOT / "public"

SITE = {
    "url": "https://www.directrenova.com",
    "email": "directrenova@hotmail.com",
    "year": 2026,
    "version": time.strftime("%Y%m%d%H%M"),
}

# ---------------------------------------------------------------- Services

SERVICES = [
    {
        "slug": "peinture-enduit",
        "name": "Peinture & enduit",
        "short": "Peinture",
        "color": "red",
        "summary": "Préparation des murs, enduits et peinture intérieure : murs, plafonds, boiseries.",
        "h1": "Peinture et enduit intérieurs.",
        "title": "Peinture et enduit intérieurs en Seine-et-Marne | DirectRenova",
        "description": "Peinture intérieure, enduits et lissage des murs et plafonds en Seine-et-Marne (77), Essonne et Val-de-Marne. Préparation soignée, devis gratuit.",
        "intro": "Murs, plafonds, boiseries et escaliers. Une peinture tient par sa préparation : rebouchage, enduit et ponçage occupent l'essentiel du temps passé sur le chantier.",
        "cover": "peinture-plafond",
        "cover_alt": "Peinture d'un plafond au rouleau",
        "scope_note": "Pièce par pièce ou logement entier, en site occupé ou vide.",
        "includes": [
            ("Protection", "Bâchage des sols, du mobilier et des menuiseries avant toute intervention."),
            ("Préparation des supports", "Rebouchage, traitement des fissures, ponçage et dépoussiérage."),
            ("Enduits", "Enduit de lissage sur murs et plafonds pour une surface plane, prête à peindre."),
            ("Mise en peinture", "Sous-couche d'impression puis deux couches de finition, mate, velours ou satinée."),
            ("Boiseries et escaliers", "Portes, plinthes, encadrements, rampes et marches."),
            ("Moulures", "Pose et reprise de moulures décoratives, corniches et rosaces."),
        ],
        "gallery": [
            ("peinture-plafond", "Peinture d'un plafond au rouleau"),
            ("enduit-bandes-placo", "Bandes et enduit sur plafond et murs avant peinture"),
            ("peinture-chantier", "Mise en peinture d'une pièce de vie"),
            ("plafond-fini", "Plafond terminé avec spots encastrés"),
            ("combles-peints", "Chambre sous combles repeinte"),
            ("escalier-peint", "Cage d'escalier enduite et peinte"),
            ("salon-moulures", "Salon avec moulures et soubassement peints"),
        ],
    },
    {
        "slug": "renovation-salle-de-bains",
        "name": "Rénovation de salles de bains",
        "short": "Salle de bains",
        "color": "blue",
        "summary": "Rénovation complète, de la plomberie aux finitions.",
        "h1": "Rénovation de salles de bains.",
        "title": "Rénovation de salle de bains en Seine-et-Marne | DirectRenova",
        "description": "Rénovation complète de salle de bains en Seine-et-Marne (77), Essonne et Val-de-Marne : douche à l'italienne, faïence, plomberie, finitions. Devis gratuit.",
        "intro": "Rénovation complète de la salle de bains, de la dépose de l'existant aux finitions, pour un espace fonctionnel et facile à entretenir.",
        "cover": "sdb-apres",
        "cover_alt": "Salle de bains sous combles rénovée avec baignoire et meuble vasque",
        "scope_note": "Salle de bains, salle d'eau ou WC, y compris dans les combles.",
        "includes": [
            ("Dépose", "Démontage des anciens équipements, faïence et revêtements, évacuation des gravats."),
            ("Plomberie", "Reprise des alimentations et des évacuations selon le nouvel agencement."),
            ("Étanchéité", "Protection à l'eau des zones exposées avant la pose du carrelage."),
            ("Douche ou baignoire", "Douche à l'italienne, receveur extra-plat ou baignoire avec tablier."),
            ("Faïence et sol", "Carrelage mural et de sol, joints et finitions d'angles."),
            ("Équipements et finitions", "Meuble vasque, robinetterie, sèche-serviettes, miroir et peinture."),
        ],
        "pair": {
            "before": "sdb-avant",
            "after": "sdb-apres",
            "alt_before": "Pose de la baignoire et du meuble vasque dans une salle de bains sous combles",
            "alt_after": "La même salle de bains terminée",
            "caption": "Salle de bains sous combles. Faites glisser pour comparer.",
            "text": "La même pièce pendant la pose des équipements, puis le jour de la livraison.",
        },
        "gallery": [
            ("sdb-apres", "Salle de bains sous combles avec baignoire et meuble vasque"),
            ("sdb-douche-italienne", "Douche à l'italienne avec double colonne et caniveau"),
            ("sdb-douche-double", "Douche à l'italienne, faïence claire et carrelage gris"),
            ("sdb-double-vasque", "Meuble double vasque en bois et miroir lumineux"),
            ("sdb-bleue", "Salle d'eau sous combles, mur bleu et colonne de rangement"),
            ("wc-lave-mains", "WC avec lave-mains et mur bleu"),
            ("sdb-avant", "Pose des équipements en cours de chantier"),
        ],
    },
    {
        "slug": "platrerie-isolation",
        "name": "Plâtrerie & isolation",
        "short": "Plâtrerie",
        "color": "yellow",
        "summary": "Cloisons, doublages, faux plafonds et isolation intérieure.",
        "h1": "Plâtrerie et isolation intérieure.",
        "title": "Plâtrerie, cloisons et isolation en Seine-et-Marne | DirectRenova",
        "description": "Cloisons en plaques de plâtre, doublage, faux plafonds et isolation intérieure en Seine-et-Marne (77), Essonne et Val-de-Marne. Devis gratuit.",
        "intro": "Travaux de plâtrerie, pose de cloisons et isolation pour redistribuer les pièces et améliorer le confort thermique et acoustique du logement.",
        "cover": "rails-cloison",
        "cover_alt": "Ossature métallique d'une cloison en cours de montage",
        "scope_note": "Plaques de plâtre (BA13) sur ossature métallique, avec isolant adapté à chaque paroi.",
        "includes": [
            ("Cloisons", "Création ou déplacement de cloisons sur ossature métallique, avec bâti de porte."),
            ("Doublage des murs", "Doublage sur ossature, avec ou sans isolant, pour redresser et isoler les murs."),
            ("Isolation intérieure", "Isolation thermique et acoustique des murs, cloisons et rampants."),
            ("Faux plafonds", "Plafonds suspendus, avec réservations pour spots encastrés."),
            ("Combles", "Habillage des rampants et création de pièces sous toiture."),
            ("Bandes et joints", "Traitement des joints et enduit pour une surface prête à peindre."),
        ],
        "pair": {
            "before": "doublage-avant",
            "after": "doublage-apres",
            "alt_before": "Pièce en cours de doublage : ossature métallique et isolant",
            "alt_after": "La même pièce terminée, murs blancs et carrelage gris",
            "caption": "Doublage, isolation et carrelage. Faites glisser pour comparer.",
            "text": "Ossature, isolant et plaques, puis enduit, peinture et sol.",
        },
        "gallery": [
            ("rails-cloison", "Ossature métallique d'une cloison en cours de montage"),
            ("cloison-combles", "Cloison et bâti de porte sous combles"),
            ("doublage-avant", "Doublage et isolation des murs"),
            ("enduit-bandes-placo", "Bandes et enduit sur plaques de plâtre"),
            ("couloir-combles", "Palier sous combles après plâtrerie et peinture"),
            ("verriere", "Cloisonnement d'un plateau avec verrière"),
        ],
    },
    {
        "slug": "sols-parquet-carrelage",
        "name": "Sols : parquet & carrelage",
        "short": "Sols",
        "color": "ink",
        "summary": "Pose de parquet et de carrelage, préparation du support comprise.",
        "h1": "Pose de parquet et de carrelage.",
        "title": "Pose de parquet et carrelage en Seine-et-Marne | DirectRenova",
        "description": "Pose de parquet, stratifié et carrelage en Seine-et-Marne (77), Essonne et Val-de-Marne, avec préparation et ragréage du support. Devis gratuit.",
        "intro": "Pose de parquet et de carrelage, avec préparation et réparation des supports avant la pose pour un sol plan et durable.",
        "cover": "parquet-chevron",
        "cover_alt": "Salon avec parquet posé en point de Hongrie",
        "scope_note": "Pièces de vie, chambres, cuisines, salles de bains et escaliers.",
        "includes": [
            ("Dépose", "Retrait de l'ancien revêtement : moquette, carrelage, lino ou parquet."),
            ("Préparation du support", "Reprise des défauts et ragréage pour obtenir un support plan."),
            ("Parquet", "Massif, contrecollé ou stratifié, en pose droite ou en point de Hongrie."),
            ("Carrelage", "Formats classiques et grand format, pose avec système de mise à niveau."),
            ("Escaliers", "Habillage des marches et contremarches, nez de marche."),
            ("Finitions", "Plinthes, barres de seuil et joints."),
        ],
        "gallery": [
            ("parquet-chevron", "Parquet en point de Hongrie dans un salon"),
            ("carrelage-pose", "Pose de carrelage imitation bois avec cales de mise à niveau"),
            ("sol-piece-fini", "Pièce terminée avec sol imitation parquet"),
            ("sol-stratifie", "Sol stratifié posé dans une pièce de vie"),
            ("escalier-sol", "Escalier habillé et sol assorti"),
            ("doublage-apres", "Carrelage gris grand format"),
        ],
    },
    {
        "slug": "cuisines",
        "name": "Cuisines",
        "short": "Cuisine",
        "color": "red",
        "summary": "Préparation et rénovation de la pièce avant la pose de votre cuisine.",
        "h1": "Rénovation de cuisine.",
        "title": "Rénovation de cuisine en Seine-et-Marne | DirectRenova",
        "description": "Préparation et rénovation de la cuisine en Seine-et-Marne (77), Essonne et Val-de-Marne : dépose, murs, sols, arrivées d'eau. Devis gratuit.",
        "intro": "Préparation et rénovation de la pièce avant la pose de votre cuisine : supports sains, sol posé, arrivées en place, pour un agencement soigné et prêt à vivre.",
        "cover": "cuisine-ilot",
        "cover_alt": "Cuisine avec îlot central en fin de chantier",
        "scope_note": "Cuisine fermée, ouverte sur le séjour, ou création d'une cuisine dans une nouvelle pièce.",
        "includes": [
            ("Dépose", "Démontage de l'ancienne cuisine et évacuation."),
            ("Ouverture et cloisons", "Ouverture sur le séjour ou création de cloisons selon le nouveau plan."),
            ("Arrivées et évacuations", "Déplacement des arrivées d'eau et des évacuations à l'emplacement prévu."),
            ("Murs et plafonds", "Reprise, enduit et peinture adaptés aux pièces humides."),
            ("Sol", "Carrelage ou parquet, posé avant ou après les meubles selon le projet."),
            ("Crédence", "Pose de faïence ou de crédence une fois les meubles installés."),
        ],
        "gallery": [
            ("cuisine-ilot", "Cuisine avec îlot central en fin de chantier"),
            ("cuisine-ouverte", "Cuisine ouverte sur le séjour, sol carrelé"),
            ("carrelage-pose", "Pose du sol de la cuisine"),
        ],
    },
    {
        "slug": "amenagement-chambres-bureaux",
        "name": "Aménagement : chambres & bureaux",
        "short": "Aménagement",
        "color": "blue",
        "summary": "Création de chambres, de bureaux et de nouveaux espaces.",
        "h1": "Création de chambres et de bureaux.",
        "title": "Aménagement de chambres et bureaux en Seine-et-Marne | DirectRenova",
        "description": "Création de chambres, bureaux et aménagement de combles en Seine-et-Marne (77), Essonne et Val-de-Marne. Cloisons, sols, finitions. Devis gratuit.",
        "intro": "Création et aménagement de chambres, de bureaux et de nouveaux espaces, pensés selon vos besoins : une pièce en plus, deux pièces réunies, des combles rendus habitables.",
        "cover": "chambre",
        "cover_alt": "Chambre terminée avec parquet et murs clairs",
        "scope_note": "Logements et locaux professionnels.",
        "includes": [
            ("Redistribution", "Création ou suppression de cloisons pour diviser ou réunir des pièces."),
            ("Combles", "Aménagement de combles : isolation, rampants, cloisons et sol."),
            ("Verrières et portes", "Cloisonnement vitré pour garder la lumière, pose de portes et bâtis."),
            ("Bureaux", "Bureau à domicile ou aménagement de local professionnel."),
            ("Finitions complètes", "Enduit, peinture, sol et plinthes : la pièce est livrée prête à meubler."),
        ],
        "gallery": [
            ("chambre", "Chambre terminée avec parquet et murs clairs"),
            ("verriere", "Cloisonnement d'un plateau avec verrière"),
            ("cloison-combles", "Création d'une pièce sous combles"),
            ("combles-peints", "Pièce sous combles prête à meubler"),
            ("couloir-combles", "Palier sous combles desservant les chambres"),
        ],
    },
]

# Rattacher chaque photo de galerie à un dict
for s in SERVICES:
    s["gallery"] = [{"img": i, "alt": a} for i, a in s["gallery"]]

STEPS = [
    {"t": "Premier contact", "d": "Vous nous expliquez votre projet par téléphone ou via le formulaire : besoins, envies, budget."},
    {"t": "Visite et devis gratuit", "d": "Nous nous déplaçons pour évaluer le chantier, puis remettons un devis détaillé, gratuit et sans engagement."},
    {"t": "Réalisation des travaux", "d": "Une fois le devis validé, nous prenons en charge l'ensemble du chantier, dans les délais convenus, avec un suivi régulier."},
    {"t": "Livraison", "d": "Nous vous remettons un chantier propre et terminé, et vérifions ensemble que tout est conforme."},
]

PROMISES = [
    {"t": "Un seul interlocuteur", "d": "Un contact unique coordonne tout le chantier. Plus besoin de gérer plusieurs entreprises."},
    {"t": "Des artisans expérimentés", "d": "Tous les métiers de la rénovation intérieure, le même soin du gros œuvre aux finitions."},
    {"t": "Délais tenus, chantier propre", "d": "Des délais clairs, annoncés au devis. Un chantier rendu propre et net."},
    {"t": "Devis détaillé et gratuit", "d": "Chaque poste chiffré, sans engagement. Vous savez à quoi vous attendre."},
]

REVIEWS = [
    {"name": "Mickael", "text": "Transformation de deux pièces en un seul espace de 13 m² : démolition, enduit, peinture, électricité et pose de parquet. Impeccable et les délais parfaitement respectés. Un artisan que je recommande les yeux fermés !"},
    {"name": "Clément", "text": "Rénovation de plafond (50 m²) parfaitement réalisée, dans les délais, avec une équipe très sympa et de bon conseil. C'était notre deuxième expérience et nous referons appel à eux sans hésiter pour d'autres travaux."},
    {"name": "Anaïs", "text": "Réalisation de moulures haussmanniennes dans notre salon : un travail incroyablement bien fait. Minutieux et très efficaces. Nous ferons à nouveau appel à cette entreprise pour nos prochains travaux !"},
]

MOSAIC = [
    {"img": "parquet-chevron", "alt": "Salon avec parquet en point de Hongrie", "label": "Parquet"},
    {"img": "chambre", "alt": "Chambre terminée", "label": "Chambre"},
    {"img": "sdb-double-vasque", "alt": "Meuble double vasque et miroir lumineux", "label": "Salle de bains"},
    {"img": "cuisine-ilot", "alt": "Cuisine avec îlot central", "label": "Cuisine"},
    {"img": "verriere", "alt": "Cloisonnement avec verrière", "label": "Aménagement"},
    {"img": "sdb-douche-italienne", "alt": "Douche à l'italienne avec double colonne", "label": "Douche à l'italienne"},
    {"img": "salon-moulures", "alt": "Salon avec moulures et soubassement peints", "label": "Peinture et moulures"},
]

DEPTS = [
    {"code": "77", "name": "Seine-et-Marne", "communes": [
        "Cesson", "Vert-Saint-Denis", "Savigny-le-Temple", "Nandy", "Melun", "Vaux-le-Pénil", "Rubelles",
        "Voisenon", "Brie-Comte-Robert", "Lésigny", "Lieusaint", "Moissy-Cramayel", "Combs-la-Ville",
        "Bois-le-Roi", "Barbizon", "Fontainebleau", "Avon", "Saint-Fargeau-Ponthierry", "Moret-sur-Loing",
        "Pontault-Combault", "Ozoir-la-Ferrière", "Roissy-en-Brie"]},
    {"code": "91", "name": "Essonne", "communes": [
        "Saint-Pierre-du-Perray", "Corbeil-Essonnes", "Évry-Courcouronnes", "Mennecy", "Étiolles",
        "Soisy-sur-Seine", "Yerres", "Brunoy", "Draveil", "Le Coudray-Montceaux"]},
    {"code": "94", "name": "Val-de-Marne", "communes": [
        "Villeneuve-Saint-Georges", "Limeil-Brévannes", "Boissy-Saint-Léger", "Sucy-en-Brie",
        "Mandres-les-Roses", "Santeny", "Marolles-en-Brie", "La Queue-en-Brie", "Ormesson-sur-Marne", "Créteil"]},
]
COMMUNES = [{"n": c, "d": d["code"]} for d in DEPTS for c in d["communes"]]


def gallery_all():
    seen, out = set(), []
    for s in SERVICES:
        for g in s["gallery"]:
            if g["img"] in seen:
                continue
            seen.add(g["img"])
            out.append({**g, "cat": s["slug"], "color": s["color"]})
    return out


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
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "4 Square de Belle Dame",
            "postalCode": "77240",
            "addressLocality": "Cesson",
            "addressRegion": "Île-de-France",
            "addressCountry": "FR",
        },
        "areaServed": [
            {"@type": "AdministrativeArea", "name": "Seine-et-Marne"},
            {"@type": "AdministrativeArea", "name": "Essonne"},
            {"@type": "AdministrativeArea", "name": "Val-de-Marne"},
        ],
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "00:00", "closes": "23:59",
        },
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{SITE['url']}/{s['slug']}/"}}
            for s in SERVICES
        ],
    }
    return json.dumps(data, ensure_ascii=False)


def crumbs_schema(crumbs):
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE["url"] + p}
            for i, (n, p) in enumerate(crumbs)
        ],
    }, ensure_ascii=False)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)
    shutil.copytree(ROOT / "assets", OUT / "assets")

    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)
    SITE["schema"] = schema()
    common = {
        "site": SITE, "services": SERVICES, "communes": COMMUNES,
        "communes_json": json.dumps(COMMUNES, ensure_ascii=False), "depts": DEPTS,
    }
    pages = []

    def render(tpl, path, page, **ctx):
        page = {"path": path, **page}
        if page.get("breadcrumbs"):
            page["breadcrumb_schema"] = crumbs_schema(page["breadcrumbs"])
        html = env.get_template(tpl).render(page=page, **common, **ctx)
        # Typographie française : espace insécable avant : ; ? ! et à l'intérieur des guillemets
        for a, b in ((" :", "\u00a0:"), (" ;", "\u00a0;"), (" ?", "\u00a0?"), (" !", "\u00a0!"),
                     ("« ", "«\u00a0"), (" »", "\u00a0»")):
            html = html.replace(a, b)
        target = OUT / path.strip("/") / "index.html" if path.endswith("/") else OUT / path.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")
        if not page.get("noindex"):
            pages.append(path)

    home = ("Accueil", "/")
    render("index.html", "/", {
        "title": "DirectRenova | Rénovation intérieure en Seine-et-Marne (77)",
        "description": "Rénovation intérieure de A à Z en Seine-et-Marne, Essonne et Val-de-Marne : peinture, plâtrerie, sols, salles de bains, cuisines. Un seul interlocuteur, devis gratuit.",
    }, steps=STEPS, promises=PROMISES, reviews=REVIEWS, mosaic=MOSAIC)

    render("services.html", "/services/", {
        "title": "Nos services de rénovation intérieure | DirectRenova",
        "description": "Peinture, plâtrerie et isolation, parquet et carrelage, salles de bains, cuisines, création de pièces : les services de DirectRenova en Seine-et-Marne.",
        "breadcrumbs": [home, ("Services", "/services/")],
    })
    for s in SERVICES:
        render("service.html", f"/{s['slug']}/", {
            "title": s["title"], "description": s["description"],
            "breadcrumbs": [home, ("Services", "/services/"), (s["name"], f"/{s['slug']}/")],
        }, svc=s)

    render("realisations.html", "/realisations/", {
        "title": "Nos réalisations : photos de chantiers | DirectRenova",
        "description": "Photos de chantiers de rénovation intérieure en Seine-et-Marne, Essonne et Val-de-Marne : salles de bains, peinture, sols, cloisons, cuisines.",
        "breadcrumbs": [home, ("Réalisations", "/realisations/")],
    }, gallery=gallery_all())

    render("zones.html", "/zones-d-intervention/", {  # noqa
        "title": "Zones d'intervention : 77, 91, 94 | DirectRenova",
        "description": "DirectRenova intervient depuis Cesson en Seine-et-Marne (Melun, Sénart, Fontainebleau…), en Essonne et dans le Val-de-Marne. Vérifiez votre commune.",
        "breadcrumbs": [home, ("Zones d'intervention", "/zones-d-intervention/")],
    })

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
    urls = "\n".join(
        f"  <url><loc>{SITE['url']}{p}</loc><lastmod>{today}</lastmod></url>" for p in pages)
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n",
        encoding="utf-8")
    print(f"{len(pages)} pages indexables générées dans {OUT}")


if __name__ == "__main__":
    main()

"""Contenu du site DirectRenova : textes, services, communes, FAQ.
Toutes les modifications de texte se font ici, puis : python3 build.py
"""

# ---------------------------------------------------------------- Services

SERVICES = [
    {
        "slug": "peinture-enduit",
        "name": "Peinture & enduit",
        "short": "Peinture",
        "color": "red",
        "summary": "Préparation des murs, enduits, application de peinture intérieure pour des finitions nettes et durables.",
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
        "summary": "Rénovation complète de votre salle de bains, de la plomberie aux finitions, pour un espace fonctionnel et moderne.",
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
        "summary": "Travaux de plâtrerie, pose de cloisons et isolation pour améliorer le confort et les performances de votre logement.",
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
        "summary": "Pose de parquet et de carrelage, avec préparation et réparation des supports avant la pose pour un résultat impeccable.",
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
        "summary": "Préparation et rénovation de l'espace avant la pose de votre cuisine, pour un agencement soigné et prêt à vivre.",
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
        "summary": "Création et aménagement de chambres, de bureaux et de nouveaux espaces, pensés selon vos besoins.",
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


# Icône (dessin au trait 24×24) par service, utilisée dans le formulaire
ICONS = {
    "peinture-enduit": '<rect x="3" y="3" width="15" height="6" rx="1.5"/><path d="M18 6h2a1 1 0 0 1 1 1v3a1 1 0 0 1-1 1h-8v3"/><rect x="10.5" y="14" width="3" height="7" rx="1"/>',
    "renovation-salle-de-bains": '<path d="M3 12h18v2a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5v-2Z"/><path d="M6 12V5a2 2 0 0 1 3.6-1.2"/><path d="M8 4.5 10.5 3"/><path d="M7 19l-1 2M17 19l1 2"/>',
    "platrerie-isolation": '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M9 3v18M15 3v18"/><path d="M3 9h6M15 15h6"/>',
    "sols-parquet-carrelage": '<path d="M3 21 12 12l9 9"/><path d="M7.5 16.5 12 21M12 12l4.5 4.5M3 12l4.5 4.5M12 3l9 9M3 12l9-9"/>',
    "cuisines": '<rect x="4" y="9" width="16" height="12" rx="1"/><path d="M4 14h16"/><circle cx="9" cy="5" r="1.5"/><circle cx="15" cy="5" r="1.5"/><path d="M11 17h2"/>',
    "amenagement-chambres-bureaux": '<path d="M3 21V3h18v18"/><path d="M3 12h7v9"/><path d="M14 3v6h7"/><path d="M14 14h3"/>',
    "complete": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
}
for s in SERVICES:
    s["icon"] = ICONS[s["slug"]]

# Photos d'ambiance (banque d'images, licence Unsplash) : accueil et pages services.
# Les photos de chantiers réels restent dans « Réalisations » et les galeries.
PHOTOS = {'peinture-enduit': ('st-peinture', 'Mur repeint en blanc au rouleau'), 'renovation-salle-de-bains': ('st-sdb', 'Salle de bains claire avec baignoire îlot'), 'platrerie-isolation': ('st-enduit', 'Enduit appliqué au couteau sur un mur'), 'sols-parquet-carrelage': ('st-parquet', 'Séjour avec parquet en point de Hongrie'), 'cuisines': ('st-cuisine', 'Cuisine blanche avec îlot central'), 'amenagement-chambres-bureaux': ('st-chambre', 'Chambre lumineuse aménagée')}
for s in SERVICES:
    s["photo"], s["photo_alt"] = PHOTOS[s["slug"]]

# Vidéos TikTok publiées par DirectRenova (@directrenova)
TIKTOK = {"user": "directrenova", "videos": [
    # (identifiant TikTok, photo de chantier utilisée comme couverture avant le clic)
    ("7643751259853376800", "salon-moulures"),
    ("7634966385025699094", "sdb-douche-italienne"),
    ("7612026605472353558", "verriere"),
    ("7605134399021141270", "parquet-chevron"),
    ("7598689057845038358", "cuisine-ilot"),
    ("7587008385174883606", "chambre"),
    ("7586283075663957270", "escalier-peint"),
    ("7539517578314616086", "sdb-double-vasque"),
]}

# Bandeau d'engagements (haut de page)
ENGAGEMENTS = [("doc", "Devis gratuit"), ("clock", "Disponible 24h/24, 7j/7"), ("tools", "Artisans expérimentés"), ("spark", "Chantier propre"), ("pin", "Interventions dans le 77, le 91 et le 94")]

# Avant / après : paires envoyées par le client (mêmes pièces), assets/img/avant-apres/aa-<nom>-avant|apres
# (nom, titre, ce qui a été fait, services concernés)
AVANT_APRES = [
    ("sdb-combles-marbre", "Salle de bains sous combles", "Dépose complète, faïence effet marbre, baignoire, receveur de douche et carrelage grand format.", ["renovation-salle-de-bains"]),
    ("salon-parquet", "Séjour", "Murs préparés et repeints, pose d'un parquet sur toute la pièce.", ["peinture-enduit", "sols-parquet-carrelage"]),
    ("chambre-combles", "Chambre sous combles", "Bandes, enduit et peinture des rampants, pose du sol stratifié.", ["peinture-enduit", "sols-parquet-carrelage", "amenagement-chambres-bureaux"]),
    ("sdb-baignoire-douche", "Salle de bains", "Ancienne baignoire balnéo déposée, faïence grand format, baignoire et douche côte à côte.", ["renovation-salle-de-bains"]),
    ("couloir-chevron", "Couloir et chambre", "Cloisons en plaques de plâtre, peinture et parquet en point de Hongrie.", ["platrerie-isolation", "sols-parquet-carrelage", "amenagement-chambres-bureaux"]),
    ("sdb-combles-bleue", "Salle de bains sous combles", "Faïence bleue, baignoire, meuble vasque bois et sol effet parquet.", ["renovation-salle-de-bains"]),
    ("piece-isolee", "Pièce isolée et doublée", "Ossature métallique, isolant, doublage, plafond avec spots et sol stratifié.", ["platrerie-isolation", "amenagement-chambres-bureaux", "sols-parquet-carrelage"]),
    ("sdb-beige", "Salle d'eau", "Murs repris, faïence, douche avec paroi vitrée, meuble vasque et sol effet bois.", ["renovation-salle-de-bains"]),
    ("escalier-blanc", "Cage d'escalier", "Enduit, ponçage et mise en peinture des murs et de l'escalier.", ["peinture-enduit"]),
]
AVANT_APRES = [{"n": n, "t": t, "d": d, "svc": svc} for n, t, d, svc in AVANT_APRES]

STEPS = [
    {"t": "Premier contact", "d": "Vous nous expliquez votre projet par téléphone ou via le formulaire. On échange sur vos besoins, vos envies et votre budget."},
    {"t": "Visite et devis gratuit", "d": "Nous nous déplaçons pour évaluer le chantier, puis nous vous remettons un devis détaillé et gratuit, sans engagement."},
    {"t": "Réalisation des travaux", "d": "Une fois le devis validé, nos artisans prennent en charge l'ensemble du chantier, dans le respect des délais convenus et avec un suivi régulier."},
    {"t": "Livraison", "d": "Nous vous remettons un chantier propre et terminé, et nous vérifions ensemble que tout est conforme à vos attentes."},
]

# « Pourquoi choisir DirectRenova ? » (icône, titre, texte)
PROMISES = [
    {"i": "user", "t": "Un seul interlocuteur", "d": "Du devis aux finitions, vous avez un seul contact qui coordonne l'ensemble de votre chantier. Plus besoin de jongler avec plusieurs entreprises."},
    {"i": "tools", "t": "Des artisans expérimentés", "d": "Nos équipes maîtrisent tous les métiers de la rénovation intérieure et apportent le même soin à chaque détail, du gros œuvre aux finitions."},
    {"i": "clock", "t": "Délais respectés, chantier propre", "d": "Nous nous engageons sur des délais clairs et vous rendons un chantier propre et net. Votre projet avance sereinement, sans mauvaise surprise."},
    {"i": "doc", "t": "Devis gratuit et transparent", "d": "Nous étudions votre projet et vous remettons un devis détaillé et gratuit, sans engagement. Vous savez exactement à quoi vous attendre."},
]

# Entreprises du bâtiment : sous-traitance
PRO = {
    "title": "Entreprises du bâtiment : nous intervenons aussi en sous-traitance.",
    "text": "Entreprises générales, maîtres d'œuvre, agences : DirectRenova renforce vos équipes sur vos chantiers en Seine-et-Marne, Essonne et Val-de-Marne.",
    "points": ["Peinture, enduits et plâtrerie", "Isolation, cloisons et faux plafonds", "Carrelage, parquet et salles de bains", "Travail soigné, délais tenus, chantier propre"],
}

REVIEWS = [
    {"name": "Mickael", "text": "Transformation de deux pièces en un seul espace de 13 m² : démolition, enduit, peinture, électricité et pose de parquet. Impeccable et les délais parfaitement respectés. Un artisan que je recommande les yeux fermés !"},
    {"name": "Clément", "text": "Rénovation de plafond (50 m²) parfaitement réalisée, dans les délais, avec une équipe très sympa et de bon conseil. C'était notre deuxième expérience et nous referons appel à eux sans hésiter pour d'autres travaux."},
    {"name": "Anaïs", "text": "Réalisation de moulures haussmanniennes dans notre salon : un travail incroyablement bien fait. Minutieux et très efficaces. Nous ferons à nouveau appel à cette entreprise pour nos prochains travaux !"},
]

HERO_SLIDES = [
    {"img": "sdb-apres", "alt": "Salle de bains sous combles rénovée", "label": "Salle de bains sous combles", "svc": "Salle de bains"},
    {"img": "parquet-chevron", "alt": "Salon avec parquet en point de Hongrie", "label": "Parquet en point de Hongrie", "svc": "Sols"},
    {"img": "cuisine-ilot", "alt": "Cuisine avec îlot central", "label": "Préparation d'une cuisine avec îlot", "svc": "Cuisine"},
    {"img": "salon-moulures", "alt": "Salon avec moulures et soubassement peints", "label": "Moulures et peinture d'un salon", "svc": "Peinture"},
    {"img": "chambre", "alt": "Chambre rénovée", "label": "Création d'une chambre", "svc": "Aménagement"},
]

CAROUSEL = [
    ("sdb-double-vasque", "Meuble double vasque et miroir lumineux", "Salle de bains", "renovation-salle-de-bains"),
    ("verriere", "Cloisonnement d'un plateau avec verrière", "Aménagement", "amenagement-chambres-bureaux"),
    ("enduit-bandes-placo", "Bandes et enduit avant peinture", "Peinture & enduit", "peinture-enduit"),
    ("sdb-douche-italienne", "Douche à l'italienne avec double colonne", "Salle de bains", "renovation-salle-de-bains"),
    ("carrelage-pose", "Pose de carrelage avec cales de mise à niveau", "Sols", "sols-parquet-carrelage"),
    ("cuisine-ouverte", "Cuisine ouverte sur le séjour", "Cuisine", "cuisines"),
    ("rails-cloison", "Ossature d'une cloison en plaques de plâtre", "Plâtrerie", "platrerie-isolation"),
    ("escalier-sol", "Escalier habillé et sol assorti", "Sols", "sols-parquet-carrelage"),
    ("wc-lave-mains", "WC avec lave-mains et mur bleu", "Salle de bains", "renovation-salle-de-bains"),
    ("couloir-combles", "Palier sous combles repeint", "Peinture & enduit", "peinture-enduit"),
]
CAROUSEL = [{"img": a, "alt": b, "label": c, "slug": d} for a, b, c, d in CAROUSEL]

FAQ = [
    ("Le devis est-il payant ?",
     "Non. La visite sur place et le devis détaillé sont gratuits et sans engagement."),
    ("Faut-il plusieurs entreprises pour une rénovation complète ?",
     "Non. Peinture, plâtrerie, isolation, sols, salles de bains et préparation des cuisines sont pris en charge par la même entreprise, avec un seul interlocuteur qui coordonne l'ensemble."),
    ("Comment se déroule la visite ?",
     "Nous nous déplaçons chez vous pour évaluer l'état des supports, prendre les mesures et comprendre vos attentes. Le devis détaillé suit la visite."),
    ("Dans quels secteurs intervenez-vous ?",
     "Dans toute la Seine-et-Marne (77), l'Essonne (91) et le Val-de-Marne (94). Nous sommes basés à Cesson."),
    ("Travaillez-vous pour les entreprises ?",
     "Oui. Nous intervenons pour les particuliers, les professionnels et en sous-traitance pour les entreprises du bâtiment de la région."),
    ("Comment le chantier est-il tenu ?",
     "Les sols et le mobilier sont protégés pendant les travaux. Le chantier est rendu propre à la livraison."),
    ("Puis-je envoyer des photos de mon projet ?",
     "Oui. Le formulaire de devis permet de joindre jusqu'à 6 photos. Elles nous aident à préparer la visite."),
]

# Exemples de communes (autocomplétion du formulaire) : nom, code postal, latitude, longitude
DEPTS = [
    {"code": "77", "name": "Seine-et-Marne", "communes": [
        ("Cesson", "77240", 48.563, 2.603), ("Vert-Saint-Denis", "77240", 48.566, 2.622),
        ("Savigny-le-Temple", "77176", 48.574, 2.583), ("Nandy", "77176", 48.583, 2.563),
        ("Melun", "77000", 48.540, 2.660), ("Vaux-le-Pénil", "77000", 48.528, 2.683),
        ("Rubelles", "77950", 48.553, 2.677), ("Voisenon", "77950", 48.571, 2.663),
        ("Brie-Comte-Robert", "77170", 48.692, 2.610), ("Lésigny", "77150", 48.744, 2.614),
        ("Lieusaint", "77127", 48.633, 2.549), ("Moissy-Cramayel", "77550", 48.626, 2.593),
        ("Combs-la-Ville", "77380", 48.664, 2.564), ("Bois-le-Roi", "77590", 48.475, 2.695),
        ("Barbizon", "77630", 48.445, 2.603), ("Fontainebleau", "77300", 48.405, 2.701),
        ("Avon", "77210", 48.408, 2.725), ("Saint-Fargeau-Ponthierry", "77310", 48.533, 2.543),
        ("Moret-sur-Loing", "77250", 48.372, 2.817), ("Pontault-Combault", "77340", 48.801, 2.607),
        ("Ozoir-la-Ferrière", "77330", 48.763, 2.668), ("Roissy-en-Brie", "77680", 48.791, 2.651)]},
    {"code": "91", "name": "Essonne", "communes": [
        ("Saint-Pierre-du-Perray", "91280", 48.612, 2.507), ("Corbeil-Essonnes", "91100", 48.607, 2.483),
        ("Évry-Courcouronnes", "91000", 48.629, 2.440), ("Mennecy", "91540", 48.566, 2.437),
        ("Étiolles", "91450", 48.633, 2.480), ("Soisy-sur-Seine", "91450", 48.648, 2.453),
        ("Yerres", "91330", 48.718, 2.493), ("Brunoy", "91800", 48.697, 2.504),
        ("Draveil", "91210", 48.685, 2.414), ("Le Coudray-Montceaux", "91830", 48.564, 2.500)]},
    {"code": "94", "name": "Val-de-Marne", "communes": [
        ("Villeneuve-Saint-Georges", "94190", 48.732, 2.449), ("Limeil-Brévannes", "94450", 48.745, 2.488),
        ("Boissy-Saint-Léger", "94470", 48.751, 2.511), ("Sucy-en-Brie", "94370", 48.770, 2.522),
        ("Mandres-les-Roses", "94520", 48.706, 2.545), ("Santeny", "94440", 48.727, 2.573),
        ("Marolles-en-Brie", "94440", 48.739, 2.549), ("La Queue-en-Brie", "94510", 48.789, 2.578),
        ("Ormesson-sur-Marne", "94490", 48.786, 2.540), ("Créteil", "94000", 48.790, 2.455)]},
]
ABOUT_VALUES = [
    ("Protéger", "Sols, mobilier et menuiseries sont protégés avant le premier coup de ponceuse."),
    ("Préparer", "Rebouchage, enduit, ragréage : la qualité d'une finition se joue sur la préparation."),
    ("Informer", "Un devis détaillé poste par poste, puis un suivi régulier pendant les travaux."),
    ("Livrer propre", "Le chantier est nettoyé et vérifié avec vous avant la remise des clés."),
]

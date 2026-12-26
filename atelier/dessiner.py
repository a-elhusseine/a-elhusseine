"""Dessine les widgets du profil dans widgets/.

    python atelier/dessiner.py            tout, sauf les contributions
    python atelier/dessiner.py activite   les contributions (variable GITHUB_TOKEN)

Aucune bibliothèque à installer. Textes et liens : voir TECHNOS et PROJETS.
"""
import base64
import datetime
import json
import os
import pathlib
import sys
import urllib.request

ICI = pathlib.Path(__file__).parent
SORTIE = ICI.parent / "widgets"
COMPTE = "a-elhusseine"

CARTE, LATTE, CAFE, ENCRE, GRIS = "#fbf9f4", "#e3d5c1", "#9c8265", "#4a3b32", "#6a5748"
SAUGE, MOUSSE, PRUNE, LIGNE = "#c8d9c5", "#7d9b76", "#714b67", "#d9c9b2"
NIVEAUX = ["#ece5d8", "#c8d9c5", "#a3bd9c", "#7d9b76", "#58724f"]
MOIS = "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.".split()

TECHNOS = [
    ("odoo", "Odoo"), ("python", "Python"), ("postgresql", "PostgreSQL"), ("javascript", "JavaScript"),
    ("flutter", "Flutter"), ("react", "React"), ("typescript", "TypeScript"), ("laravel", "Laravel"),
    ("docker", "Docker"), ("kubernetes", "Kubernetes"), ("azure", "Azure"), ("sharepoint", "SharePoint"),
]
PROJETS = [
    ("serbi", "route", "SERBI", "Force de vente mobile reliée à Odoo"),
    ("tfa", "calendar", "Task Force Automation", "Interventions, du planning à la signature"),
    ("automotive", "gauge", "Artisan Automotive Core", "Odoo pour concessions et garages"),
    ("lab", "server", "Le Lab", "Commits, tests et déploiements dans Odoo"),
    ("nouba", "clock", "Nouba", "File d’attente et rendez-vous, sans compte"),
    ("cookly", "heart", "Cookly", "Le fait maison, tout près de chez vous"),
]

COURONNE = (
    "M47 108C44 91 38 77 30 65C41 80 53 89 66 91C81 77 92 56 99 35C107 56 120 77 135 91"
    "C148 89 160 80 171 65C163 77 157 91 154 108"
)
PERLES = (
    '<circle cx="24" cy="53" r="11.5"/><circle cx="99" cy="21" r="13.5"/>'
    '<circle cx="177" cy="53" r="11.5"/><ellipse cx="100.5" cy="120" rx="57" ry="17"/>'
)
LUNETTES = (
    '<path fill="#17110d" d="M0 0h27v1h-27zM12 1h3v1h-3zM2 1h11v3h-11zM14 1h11v3h-11zM3 4h9v2h-9z'
    'M15 4h9v2h-9zM4 6h7v1h-7zM16 6h7v1h-7z"/><path fill="#fbf9f4" d="M4 1h1v1h-1zM6 1h1v1h-1zM5 2h1v1h-1z'
    'M7 2h1v1h-1zM6 3h1v1h-1zM8 3h1v1h-1zM17 1h1v1h-1zM19 1h1v1h-1zM18 2h1v1h-1zM20 2h1v1h-1zM19 3h1v1h-1z'
    'M21 3h1v1h-1z"/>'
)


def en_base64(nom):
    return base64.b64encode((ICI / nom).read_bytes()).decode()


def couronne(trait=10):
    """Couronne dans un repère de 200 sur 146, posée sur un fond clair."""
    return (
        f'<g fill="{CARTE}" stroke-linecap="round" stroke-linejoin="round">'
        f'<g stroke="{CARTE}" stroke-width="{trait * 2}"><path d="{COURONNE}"/>{PERLES}</g>'
        f'<g stroke="{PRUNE}" stroke-width="{trait}"><path d="{COURONNE}"/>{PERLES}</g></g>'
    )


def ecrire(nom, largeur, hauteur, titre, corps, style="", fond=True):
    cadre = (
        f'<rect x=".75" y=".75" width="{largeur - 1.5}" height="{hauteur - 1.5}" rx="14" '
        f'fill="{CARTE}" stroke="{LIGNE}" stroke-width="1.5"/>' if fond else ""
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largeur} {hauteur}" '
        f'width="{largeur}" height="{hauteur}" role="img" aria-label="{titre}"><title>{titre}</title><style>'
        "@font-face{font-family:P;font-weight:400 800;src:url(data:font/woff2;base64,"
        f'{en_base64("police.woff2")})}}'
        f"text{{font-family:P,system-ui,sans-serif;fill:{ENCRE}}}.t{{font-weight:750}}.s{{fill:{GRIS}}}"
        f"{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.mobile{{display:none}}}}"
        f"</style>{cadre}{corps}</svg>\n"
    )
    SORTIE.mkdir(exist_ok=True)
    (SORTIE / f"{nom}.svg").write_text(svg, encoding="utf-8", newline="\n")


def icone(nom, x, y, taille, couleur):
    """Icône centrée en (x, y) ; les logos sont pleins, les pictogrammes au trait."""
    symbole = json.loads((ICI / "icones.json").read_text(encoding="utf-8"))[nom]
    _, _, l, h = map(float, symbole["boite"].split())
    largeur = taille * (1.7 if l > h * 2 else 1)
    dessin = symbole["dessin"].replace("currentColor", couleur)
    return (
        f'<svg x="{x - largeur / 2:g}" y="{y - taille / 2:g}" width="{largeur:g}" height="{taille}" '
        f'viewBox="{symbole["boite"]}" fill="none" stroke="{couleur}" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">{dessin}</svg>'
    )


def bonjour():
    corps = (
        f'<clipPath id="rond"><circle cx="150" cy="160" r="100"/></clipPath>'
        f'<circle cx="150" cy="160" r="104" fill="{CARTE}" stroke="{ENCRE}" stroke-width="1.5"/>'
        f'<g clip-path="url(#rond)"><image x="50" y="60" width="200" height="200" '
        f'href="data:image/png;base64,{en_base64("portrait.png")}"/>'
        f'<g class="lunettes"><g transform="translate(119.6 139.5) rotate(1.5) scale(3.222)" '
        f'shape-rendering="crispEdges">{LUNETTES}</g></g></g>'
        f'<g class="couronne"><g transform="translate(84 14.600) rotate(-6 64 46.700) scale(.64)">{couronne()}</g></g>'
        '<text class="t" x="296" y="140" font-size="60">Bonjour,</text>'
        '<text class="t" x="296" y="204" font-size="60">je suis Husseine.</text>'
    )
    style = (
        "@keyframes pose{from{transform:translateY(-190px)}to{transform:none}}"
        "@keyframes flotte{to{transform:translateY(-6px)}}"
        ".lunettes{animation:pose 1.4s .5s cubic-bezier(.3,0,.3,1) both}"
        ".couronne{animation:flotte 1.8s ease-in-out infinite alternate}"
    )
    ecrire("bonjour", 820, 280, "Bonjour, je suis Husseine.", corps, style)


def chemin():
    trace = "M334 142C270 62 140 62 76 142"
    corps = (
        '<text class="t" x="24" y="42" font-size="24">6 290 km au compteur</text>'
        '<text class="s" x="24" y="66" font-size="15">10 ans d’expérience, d’Alger à Montréal</text>'
        f'<path d="{trace}" fill="none" stroke="{CAFE}" stroke-width="2.500" stroke-linecap="round" stroke-dasharray="1 9"/>'
        f'<circle cx="334" cy="142" r="7" fill="{SAUGE}" stroke="{ENCRE}" stroke-width="2"/>'
        f'<circle cx="76" cy="142" r="7" fill="{MOUSSE}" stroke="{ENCRE}" stroke-width="2"/>'
        '<text class="t" x="334" y="174" font-size="15" text-anchor="middle">Alger</text>'
        '<text class="t" x="76" y="174" font-size="15" text-anchor="middle">Montréal</text>'
        f'<g class="mobile voyage"><g transform="translate(-22 -30) scale(.22)">{couronne(13)}</g></g>'
    )
    style = (
        "@keyframes voyage{0%,8%{offset-distance:0%}70%,100%{offset-distance:100%}}"
        f'.voyage{{offset-path:path("{trace}");offset-rotate:0deg;animation:voyage 9s ease-in-out infinite}}'
    )
    ecrire("chemin", 400, 200, "6 290 km au compteur : 10 ans d’expérience, d’Alger à Montréal", corps, style)


def technos():
    corps = ['<text class="t" x="24" y="42" font-size="24">Odoo, de la 8 à la 20</text>']
    for i, (cle, nom) in enumerate(TECHNOS):
        x, y = 62 + i % 4 * 92, 71 + i // 4 * 44
        corps.append(icone(cle, x, y, 20, PRUNE if cle == "odoo" else ENCRE))
        corps.append(f'<text class="s" x="{x}" y="{y + 23}" font-size="12.500" text-anchor="middle">{nom}</text>')
    titre = "Technologies : " + ", ".join(nom for _, nom in TECHNOS)
    ecrire("technos", 400, 200, titre, "".join(corps))


def projets():
    for cle, dessin, nom, phrase in PROJETS:
        corps = (
            f'<circle cx="48" cy="46" r="24" fill="{SAUGE}"/>{icone(dessin, 48, 46, 24, ENCRE)}'
            f'<text class="t" x="88" y="42" font-size="20">{nom}</text>'
            f'<text class="s" x="88" y="64" font-size="14.500">{phrase}</text>'
        )
        ecrire(f"projet-{cle}", 400, 92, f"{nom} : {phrase}", corps)


def lire_contributions():
    requete = (
        "query($c:String!){user(login:$c){contributionsCollection{contributionCalendar{totalContributions "
        "weeks{contributionDays{date weekday contributionCount}}}}}}"
    )
    appel = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": requete, "variables": {"c": COMPTE}}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "widgets-profil"},
    )
    with urllib.request.urlopen(appel, timeout=30) as reponse:
        donnees = json.load(reponse)
    return donnees["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def activite():
    """Une couronne parcourt l’année et ramasse les jours actifs."""
    calendrier = lire_contributions()
    semaines = calendrier["weeks"]
    pas, cote, x0, y0, duree = 14.4, 11.4, 34, 92, 48
    actifs = sorted(j["contributionCount"] for s in semaines for j in s["contributionDays"] if j["contributionCount"])

    def niveau(n):
        if not n:
            return 0
        return 1 + min(3, sum(a < n for a in actifs) * 4 // len(actifs))

    longueur = (len(semaines) - 1) * pas + len(semaines) * 6 * pas
    cases, points, mois_vu = [], [], None
    for i, semaine in enumerate(semaines):
        x = x0 + i * pas
        haut, bas = (0, 6) if i % 2 == 0 else (6, 0)
        points += [f"{x + cote / 2:.1f} {y0 + r * pas + cote / 2:.1f}" for r in (haut, bas)]
        premier = datetime.date.fromisoformat(semaine["contributionDays"][0]["date"])
        if premier.month != mois_vu and premier.day <= 7 and i < len(semaines) - 2:
            cases.append(f'<text class="s" x="{x:.1f}" y="{y0 - 10}" font-size="13">{MOIS[premier.month - 1]}</text>')
            mois_vu = premier.month
        for jour in semaine["contributionDays"]:
            r, n = jour["weekday"], niveau(jour["contributionCount"])
            place = f'x="{x:.1f}" y="{y0 + r * pas:.1f}" width="{cote}" height="{cote}" rx="3"'
            cases.append(f'<rect {place} fill="{NIVEAUX[0]}"/>')
            if n:
                parcouru = i * 7 * pas + (r if i % 2 == 0 else 6 - r) * pas
                cases.append(
                    f'<rect class="jour" {place} fill="{NIVEAUX[n]}" '
                    f'style="animation-delay:{parcouru / longueur * duree:.2f}s"/>'
                )
    total = calendrier["totalContributions"]
    phrase = f"{total} contributions en un an, {len(actifs)} jours actifs"
    corps = (
        f'<text class="t" x="{x0}" y="44" font-size="24">{phrase}</text>{"".join(cases)}<g class="mobile">'
        + "".join(
            f'<circle class="corps" r="{6.4 - k * .55:.2f}" fill="{PRUNE}" opacity="{1 - k * .13:.2f}" '
            f'style="animation-delay:{k * .1:.1f}s"/>' for k in range(6, 0, -1)
        )
        + f'<g class="corps"><g transform="translate(-15 -15) scale(.15)">{couronne(17)}</g></g></g>'
    )
    style = (
        "@keyframes tour{to{offset-distance:100%}}"
        "@keyframes ramasse{0%{opacity:1}.6%,30%{opacity:0}38%,100%{opacity:1}}"
        f'.corps{{offset-path:path("M{" L".join(points)}");offset-rotate:0deg;animation:tour {duree}s linear infinite}}'
        f".jour{{animation:ramasse {duree}s linear infinite}}"
    )
    ecrire("activite", 820, 216, phrase, corps, style)


if __name__ == "__main__":
    if sys.argv[1:] == ["activite"]:
        activite()
    else:
        for dessine in (bonjour, chemin, technos, projets):
            dessine()

"""Dessine les widgets du profil dans widgets/clair et widgets/sombre.

    python atelier/dessiner.py            tout, sauf les contributions
    python atelier/dessiner.py activite   les contributions, la série et les années (variable GITHUB_TOKEN)

Aucune bibliothèque à installer. Textes et liens : voir TECHNOS et PROJETS.
"""
import base64
import datetime
import json
import os
import pathlib
import sys
import urllib.request
from types import SimpleNamespace

ICI = pathlib.Path(__file__).parent
SORTIE = ICI.parent / "widgets"
COMPTE = "a-elhusseine"

# Fonds, traits et textes de GitHub ; accents sauge et prune du portfolio.
THEMES = {
    "clair": SimpleNamespace(
        fond="#ffffff", trait="#d1d9e0", texte="#1f2328", gris="#59636e", prune="#714b67", pastille="#dfeadc",
        anneau="#7d9b76", niveaux=["#eff2f5", "#c8d9c5", "#a3bd9c", "#7d9b76", "#58724f"],
    ),
    "sombre": SimpleNamespace(
        fond="#0d1117", trait="#3d444d", texte="#f0f6fc", gris="#9198a1", prune="#cfa3c4", pastille="#1f2d22",
        anneau="#7d9b76", niveaux=["#151b23", "#34493a", "#557259", "#7d9b76", "#b9d3b2"],
    ),
}
T = THEMES["clair"]
MOIS = "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.".split()

TECHNOS = {
    "odoo": ("Odoo, de la 8 à la 20", [
        ("odoo", "Odoo"), ("python", "Python"), ("postgresql", "PostgreSQL"),
        ("javascript", "JavaScript"), ("azure", "Azure"), ("sharepoint", "SharePoint"),
    ]),
    "web": ("Mobile, web et serveurs", [
        ("flutter", "Flutter"), ("react", "React"), ("typescript", "TypeScript"),
        ("laravel", "Laravel"), ("docker", "Docker"), ("kubernetes", "Kubernetes"),
    ]),
}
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
        f'<g fill="{T.fond}" stroke-linecap="round" stroke-linejoin="round">'
        f'<g stroke="{T.fond}" stroke-width="{trait * 2}"><path d="{COURONNE}"/>{PERLES}</g>'
        f'<g stroke="{T.prune}" stroke-width="{trait}"><path d="{COURONNE}"/>{PERLES}</g></g>'
    )


def ecrire(nom, largeur, hauteur, titre, corps, style="", fond=True):
    cadre = (
        f'<rect x=".5" y=".5" width="{largeur - 1}" height="{hauteur - 1}" rx="6" '
        f'fill="none" stroke="{T.trait}"/>' if fond else ""
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largeur} {hauteur}" '
        f'width="{largeur}" height="{hauteur}" role="img" aria-label="{titre}"><title>{titre}</title><style>'
        f"text{{font-family:-apple-system,BlinkMacSystemFont,\"Segoe UI\",\"Noto Sans\",Helvetica,Arial,sans-serif;fill:{T.texte}}}.t{{font-weight:600}}.s{{fill:{T.gris}}}"
        f"{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.mobile{{display:none}}}}"
        f"</style>{cadre}{corps}</svg>\n"
    )
    dossier = SORTIE / next(n for n, t in THEMES.items() if t is T)
    dossier.mkdir(parents=True, exist_ok=True)
    (dossier / f"{nom}.svg").write_text(svg, encoding="utf-8", newline="\n")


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
        f'<circle cx="150" cy="160" r="104" fill="{T.fond}" stroke="{T.trait}" stroke-width="1.5"/>'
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
    ecrire("bonjour", 820, 280, "Bonjour, je suis Husseine.", corps, style, fond=False)


def technos():
    for cle, (titre, outils) in TECHNOS.items():
        corps = [f'<text class="t" x="24" y="42" font-size="20">{titre}</text>']
        for i, (logo, nom) in enumerate(outils):
            x, y = 76 + i % 3 * 124, 82 + i // 3 * 64
            corps.append(icone(logo, x, y, 24, T.prune if logo == "odoo" else T.texte))
            corps.append(f'<text class="s" x="{x}" y="{y + 30}" font-size="14" text-anchor="middle">{nom}</text>')
        ecrire(f"technos-{cle}", 400, 200, f"{titre} : " + ", ".join(nom for _, nom in outils), "".join(corps))


def projets():
    for cle, dessin, nom, phrase in PROJETS:
        corps = (
            f'<circle cx="48" cy="46" r="24" fill="{T.pastille}"/>{icone(dessin, 48, 46, 24, T.texte)}'
            f'<text class="t" x="88" y="42" font-size="20">{nom}</text>'
            f'<text class="s" x="88" y="64" font-size="14.500">{phrase}</text>'
        )
        ecrire(f"projet-{cle}", 400, 92, f"{nom} : {phrase}", corps)


def demander(requete):
    appel = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": requete}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "widgets-profil"},
    )
    with urllib.request.urlopen(appel, timeout=60) as reponse:
        return json.load(reponse)["data"]["user"]


CALENDRIER = "contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}"


def lire_annees():
    """Contributions de chaque année, et de chaque jour depuis la création du compte."""
    annees = demander(f'{{user(login:"{COMPTE}"){{contributionsCollection{{contributionYears}}}}}}')
    annees = sorted(annees["contributionsCollection"]["contributionYears"])
    champs = " ".join(
        f'a{a}:contributionsCollection(from:"{a}-01-01T00:00:00Z",to:"{a}-12-31T23:59:59Z"){{{CALENDRIER}}}'
        for a in annees
    )
    reponse = demander(f'{{user(login:"{COMPTE}"){{{champs}}}}}')
    totaux, jours = {}, {}
    for a in annees:
        calendrier = reponse[f"a{a}"]["contributionCalendar"]
        totaux[a] = calendrier["totalContributions"]
        for semaine in calendrier["weeks"]:
            for jour in semaine["contributionDays"]:
                jours[jour["date"]] = jour["contributionCount"]
    aujourdhui = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    return totaux, [n for d, n in sorted(jours.items()) if d <= aujourdhui]


def serie(jours, totaux):
    """Série en cours, plus longue série et total ; un jour en cours encore vide ne coupe pas la série."""
    record = courante = 0
    for n in jours[:-1]:
        courante = courante + 1 if n else 0
        record = max(record, courante)
    courante += 1 if jours[-1] else 0
    record = max(record, courante)
    corps = ['<text class="t" x="24" y="42" font-size="20">Jour après jour</text>']
    colonnes = [
        (76, sum(totaux.values()), "contributions", f"depuis {min(totaux)}"),
        (200, courante, "jours de suite" if courante > 1 else "jour de suite", "en ce moment"),
        (324, record, "jours de suite" if record > 1 else "jour de suite", "mon record"),
    ]
    for x, nombre, mot, precision in colonnes:
        milieu = x == 200
        if milieu:
            corps.append(
                f'<circle cx="{x}" cy="106" r="32" fill="{T.pastille}" stroke="{T.anneau}" stroke-width="2.500"/>'
                f'<g class="couronne"><g transform="translate(181 53) scale(.19)">{couronne(13)}</g></g>'
            )
        corps.append(
            f'<text class="t" x="{x}" y="{116 if milieu else 118}" font-size="{28 if milieu else 34}" '
            f'text-anchor="middle">{nombre}</text>'
            f'<text class="s" x="{x}" y="158" font-size="14" text-anchor="middle">{mot}</text>'
            f'<text class="s" x="{x}" y="176" font-size="14" text-anchor="middle">{precision}</text>'
        )
    style = (
        "@keyframes flotte{to{transform:translateY(-3px)}}"
        ".couronne{animation:flotte 1.8s ease-in-out infinite alternate}"
    )
    titre = f"{sum(totaux.values())} contributions, {courante} de suite en ce moment, record de {record} jours"
    ecrire("serie", 400, 200, titre, "".join(corps), style)


def annees(totaux):
    """Une barre par année, les huit dernières."""
    dernieres = sorted(totaux)[-8:]
    haut = max(totaux[a] for a in dernieres) or 1
    corps = ['<text class="t" x="24" y="42" font-size="20">Année par année</text>']
    for i, a in enumerate(dernieres):
        x, h = 46 + i * 44, max(3, totaux[a] / haut * 92)
        couleur = T.niveaux[4] if a == dernieres[-1] else T.niveaux[2]
        corps.append(
            f'<rect class="barre" x="{x - 14}" y="{166 - h:.1f}" width="28" height="{h:.1f}" rx="3" fill="{couleur}" '
            f'style="animation-delay:{i * .08:.2f}s"/>'
            f'<text class="t" x="{x}" y="{160 - h:.1f}" font-size="13" text-anchor="middle">{totaux[a]}</text>'
            f'<text class="s" x="{x}" y="184" font-size="13" text-anchor="middle">{a}</text>'
        )
    style = (
        "@keyframes pousse{from{transform:scaleY(0)}}"
        ".barre{transform-box:fill-box;transform-origin:bottom;animation:pousse .7s cubic-bezier(.2,.8,.2,1) both}"
    )
    titre = "Contributions par année : " + ", ".join(f"{a} : {totaux[a]}" for a in dernieres)
    ecrire("annees", 400, 200, titre, "".join(corps), style)


def activite(calendrier):
    """Une couronne parcourt l’année et ramasse les jours actifs."""
    semaines = calendrier["weeks"]
    pas, cote, x0, y0, duree = 14.6, 11.6, 24, 92, 48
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
            cases.append(f'<rect {place} fill="{T.niveaux[0]}"/>')
            if n:
                parcouru = i * 7 * pas + (r if i % 2 == 0 else 6 - r) * pas
                cases.append(
                    f'<rect class="jour" {place} fill="{T.niveaux[n]}" '
                    f'style="animation-delay:{parcouru / longueur * duree:.2f}s"/>'
                )
    total = calendrier["totalContributions"]
    phrase = f"{total} contributions en un an, {len(actifs)} jours actifs"
    corps = (
        f'<text class="t" x="{x0}" y="44" font-size="20">{phrase}</text>{"".join(cases)}<g class="mobile">'
        + "".join(
            f'<circle class="corps" r="{6.4 - k * .55:.2f}" fill="{T.prune}" opacity="{1 - k * .13:.2f}" '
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
    en_ligne = sys.argv[1:] == ["activite"]
    if en_ligne:
        reponse = demander(f'{{user(login:"{COMPTE}"){{contributionsCollection{{{CALENDRIER}}}}}}}')
        calendrier = reponse["contributionsCollection"]["contributionCalendar"]
        totaux, jours = lire_annees()
    for T in THEMES.values():
        if en_ligne:
            activite(calendrier)
            serie(jours, totaux)
            annees(totaux)
        else:
            bonjour()
            technos()
            projets()

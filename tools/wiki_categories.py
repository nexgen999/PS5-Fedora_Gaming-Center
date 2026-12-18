"""Génère les pages de catégories du wiki depuis sources.yml.

Utilisation : python3 tools/wiki_categories.py

Écrit wiki/docs/emulation/*.md et wiki/docs/pc/*.md (français et anglais) et
copie les icônes des logiciels dans wiki/docs/assets/icons/.
"""
from __future__ import annotations

import shutil
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "wiki" / "docs"
ICONS = ROOT / "plugins" / "icons"

# (clé de catégorie, titre FR, titre EN) pour les émulateurs.
FAMILIES = [
    ("sony", "Sony", "Sony"),
    ("nintendo", "Nintendo", "Nintendo"),
    ("sega", "Sega", "Sega"),
    ("microsoft", "Microsoft", "Microsoft"),
    ("arcade", "Arcade", "Arcade"),
    ("multi", "Multi-systèmes", "Multi-system"),
    ("other", "Autres", "Other"),
]

# Groupes de la catégorie PC. Tout pcapp / outil non listé va dans « Autres ».
FRONTENDS_PC = [
    "universe",
    "lutris",
    "heroic",
    "fightcade",
    "quiver",
    "recomplauncher",
    "mango",
]

LAUNCHERS = [
    "steam",
    "epic-games",
    "hydra",
    "minigalaxy",
    "itch",
    "sober",
]

PROTON = [
    "protonup-qt",
    "protonplus",
    "protontricks",
    "goverlay",
    "bottles",
]

HEADER = "<!-- Page générée par tools/wiki_categories.py : ne pas éditer à la main. -->\n"

# Les pages anglaises vivent un dossier plus bas (/en/), donc un niveau de plus.
ICONS_FR = "../../assets/icons/"
ICONS_EN = "../../../assets/icons/"


def cell(text: str) -> str:
    """Échappe le texte pour une cellule de tableau Markdown."""
    return str(text).replace("|", "\\|").replace("\n", " ")


def formats(app: dict) -> str:
    """Formats d'installation disponibles pour une entrée."""
    mode = app.get("mode")
    parts: list[str] = []

    if mode == "appimage":
        parts.append("AppImage")
    elif mode == "archive":
        pattern = app.get("asset_pattern") or ""
        ext = None
        for needle, label in (
            ("tar\\.gz", "tar.gz"),
            ("tar\\.xz", "tar.xz"),
            ("tar\\.bz2", "tar.bz2"),
            ("zip", "zip"),
            ("7z", "7z"),
        ):
            if needle in pattern:
                ext = label
                break
        parts.append(f"Archive ({ext})" if ext else "Archive")
    elif mode == "rpm":
        parts.append("RPM")
    elif mode == "flatpak":
        parts.append("Flatpak")
    elif mode == "script":
        parts.append("Script")
    else:
        parts.append("—")

    flatpak_id = app.get("flatpak_id")
    if flatpak_id:
        remote = str(app.get("flatpak_remote") or "").strip()
        if remote:
            # Dépôt Flatpak alternatif (ex. FlatPark), pas de fiche Flathub.
            link = f"Flatpak ({remote[:1].upper() + remote[1:]})"
        else:
            link = f"[Flatpak](https://flathub.org/apps/{flatpak_id})"
        if mode == "flatpak":
            parts[0] = link
        else:
            parts.append(link)

    return " · ".join(parts)


def repo_link(app: dict, fr: bool) -> str:
    """Lien vers le dépôt du projet, sinon vers son site."""
    repo = app.get("repo")
    if repo:
        label = "Dépôt" if fr else "Repository"
        return f"[{label}](https://github.com/{repo})"
    homepage = app.get("homepage")
    if homepage:
        return f"[{'Site' if fr else 'Site'}]({homepage})"
    return "—"


def row(app: dict, fr: bool, icons: str) -> str:
    icon = f'{app["id"]}.png'
    icon_cell = (
        f'<img src="{icons}{icon}" width="40" alt="">'
        if (DOCS / "assets" / "icons" / icon).is_file()
        else "—"
    )

    name = f"**{cell(app['name'])}**"
    description = app.get("description" if fr else "description_en") or ""
    if description:
        name += f"<br><small>{cell(description)}</small>"

    systems = ", ".join(app.get("systems") or []) or "—"
    return (
        f"| {icon_cell} | {name} | {cell(systems)} "
        f"| {formats(app)} | {repo_link(app, fr)} |"
    )


def table(apps: list[dict], fr: bool, icons: str) -> str:
    if fr:
        lines = [
            "| Icône | Application | Console | Formats disponibles | Dépôt |",
            "| --- | --- | --- | --- | --- |",
        ]
    else:
        lines = [
            "| Icon | Application | Console | Available formats | Repository |",
            "| --- | --- | --- | --- | --- |",
        ]
    lines += [row(app, fr, icons) for app in apps]
    return "\n".join(lines) + "\n"


def by_name(apps: list[dict]) -> list[dict]:
    return sorted(apps, key=lambda app: app["name"].casefold())


def write(relative: str, text: str) -> None:
    path = DOCS / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"écrit {path.relative_to(ROOT)}")


def main() -> None:
    data = yaml.safe_load((ROOT / "sources.yml").read_text(encoding="utf-8"))
    apps = data["apps"]

    # Icônes : copiées dans le wiki pour un site autonome.
    icons_out = DOCS / "assets" / "icons"
    icons_out.mkdir(parents=True, exist_ok=True)
    for icon in sorted(ICONS.glob("*.png")):
        shutil.copy2(icon, icons_out / icon.name)

    emulators = [app for app in apps if app["kind"] == "emulator"]
    frontends = [app for app in apps if app["kind"] == "frontend"]
    pc_apps = [app for app in apps if app["kind"] in ("pcapp", "tool")]
    pc_ids = {app["id"] for app in pc_apps}

    # --- Émulateurs ---------------------------------------------------------
    fr = [
        "---",
        "title: Émulateurs",
        "---",
        "",
        HEADER,
        "# Émulateurs",
        "",
        "Émulateurs installables depuis Gaming Center, classés par famille de console.",
        "Chaque fiche donne la console, les formats disponibles et le dépôt du projet.",
        "",
        "!!! info \"ROM et BIOS\"",
        "    Gaming Center ne fournit aucune ROM, ISO, BIOS ni firmware.",
        "    Les fichiers BIOS viennent de votre propre console.",
        "",
    ]
    en = [
        "---",
        "title: Emulators",
        "---",
        "",
        HEADER,
        "# Emulators",
        "",
        "Emulators you can install from Gaming Center, grouped by console family.",
        "Each entry gives the console, the available formats and the project repository.",
        "",
        "!!! info \"ROM and BIOS\"",
        "    Gaming Center does not provide any ROM, ISO, BIOS or firmware.",
        "    BIOS files come from your own console.",
        "",
    ]
    for key, title_fr, title_en in FAMILIES:
        group = by_name([app for app in emulators if app.get("category") == key])
        if not group:
            continue
        fr += [f"## {title_fr}", "", table(group, True, ICONS_FR), ""]
        en += [f"## {title_en}", "", table(group, False, ICONS_EN), ""]
    write("emulation/emulateurs.md", "\n".join(fr))
    write("emulation/emulateurs.en.md", "\n".join(en))

    # --- Front-ends émulation ----------------------------------------------
    fr = [
        "---",
        "title: Front-ends émulateur",
        "---",
        "",
        HEADER,
        "# Front-ends émulateur",
        "",
        "Front-ends qui rassemblent vos jeux et lancent les émulateurs.",
        "",
        table(by_name(frontends), True, ICONS_FR),
    ]
    en = [
        "---",
        "title: Emulator front-ends",
        "---",
        "",
        HEADER,
        "# Emulator front-ends",
        "",
        "Front-ends that gather your games and start the emulators.",
        "",
        table(by_name(frontends), False, ICONS_EN),
    ]
    write("emulation/frontends.md", "\n".join(fr))
    write("emulation/frontends.en.md", "\n".join(en))

    # --- PC ----------------------------------------------------------------
    frontends_pc = [app for app in pc_apps if app["id"] in FRONTENDS_PC]
    launchers = [app for app in pc_apps if app["id"] in LAUNCHERS]
    proton = [app for app in pc_apps if app["id"] in PROTON]
    others = [
        app
        for app in pc_apps
        if app["id"] not in LAUNCHERS and app["id"] not in PROTON
    ]
    missing = {
        app_id
        for app_id in FRONTENDS_PC + LAUNCHERS + PROTON
        if app_id not in pc_ids
    }
    if missing:
        print(f"attention : identifiants absents de sources.yml : {sorted(missing)}")

    pc_pages = [
        (
            "pc/frontends.md",
            "Front-ends PC",
            "PC front-ends",
            "Front-ends qui rassemblent les jeux PC et les recomps, puis lancent "
            "les émulateurs.",
            "Front-ends that gather PC games and recomps, then start the emulators.",
            frontends_pc,
        ),
        (
            "pc/launcher.md",
            "Launchers",
            "Launchers",
            "Boutiques et lanceurs de jeux PC.",
            "PC game stores and launchers.",
            launchers,
        ),
        (
            "pc/proton.md",
            "Proton",
            "Proton",
            "Outils de compatibilité Windows : Proton, Wine et leurs réglages.",
            "Windows compatibility tools: Proton, Wine and their settings.",
            proton,
        ),
        (
            "pc/autre.md",
            "Autres",
            "Other",
            "Outils et applications PC du catalogue.",
            "PC tools and applications from the catalogue.",
            others,
        ),
    ]
    for path, title_fr, title_en, intro_fr, intro_en, group in pc_pages:
        fr = [
            "---",
            f"title: {title_fr}",
            "---",
            "",
            HEADER,
            f"# {title_fr}",
            "",
            intro_fr,
            "",
            table(by_name(group), True, ICONS_FR),
        ]
        en = [
            "---",
            f"title: {title_en}",
            "---",
            "",
            HEADER,
            f"# {title_en}",
            "",
            intro_en,
            "",
            table(by_name(group), False, ICONS_EN),
        ]
        write(path, "\n".join(fr))
        write(path.replace(".md", ".en.md"), "\n".join(en))


if __name__ == "__main__":
    main()

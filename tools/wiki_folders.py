"""Génère la page « Dossiers d'application » du wiki depuis sources.yml.

Utilisation : python3 tools/wiki_folders.py

Écrit wiki/docs/catalogue/dossiers.md et dossiers.en.md : pour chaque
application, le dossier d'installation et les dossiers de configuration, de
données et de BIOS. À relancer quand sources.yml change.
"""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "wiki/docs/assets/icons"
OUT_FR = ROOT / "wiki/docs/catalogue/dossiers.md"
OUT_EN = ROOT / "wiki/docs/catalogue/dossiers.en.md"

# Dossiers d'installation de l'application elle-même.
INSTALL_DIR = "~/.local/share/emu-center/apps/<id>/"

SECTIONS = [
    ("emulator", "sony", "Émulateurs Sony", "Sony emulators"),
    ("emulator", "nintendo", "Émulateurs Nintendo", "Nintendo emulators"),
    ("emulator", "sega", "Émulateurs Sega", "Sega emulators"),
    ("emulator", "microsoft", "Émulateurs Microsoft", "Microsoft emulators"),
    ("emulator", "arcade", "Arcade", "Arcade"),
    ("emulator", "multi", "Multi-systèmes", "Multi-system"),
    ("emulator", "other", "Autres émulateurs", "Other emulators"),
    ("frontend", "frontend", "Front-ends émulateur", "Emulator front-ends"),
    ("tool", "outil", "Utilitaires", "Utilities"),
    ("pcapp", "pcapp", "Applications PC", "PC applications"),
]

ICON_ROW = "- {icon} **{name}**"

KIND_LABEL = {
    "emulator": ("Émulateur", "Emulator"),
    "frontend": ("Front-end", "Front-end"),
    "tool": ("Utilitaire", "Utility"),
    "pcapp": ("Application PC", "PC application"),
}

# Chemins non confirmés : id -> (raison FR, raison EN).
UNCONFIRMED = {
    "neostation": (
        "dossier de configuration non documenté par l'éditeur",
        "configuration folder not documented by the author",
    ),
    "melonds": (
        "dossier de configuration non confirmé ; les BIOS se choisissent dans l'application",
        "configuration folder not confirmed; BIOS files are picked in the app",
    ),
    "eglantine": (
        "dossiers non confirmés (aucune documentation publique)",
        "folders not confirmed (no public documentation)",
    ),
    "hades": (
        "dossier de configuration non confirmé",
        "configuration folder not confirmed",
    ),
    "flycast-dojo": (
        "dossiers déduits de la fourche Flycast",
        "folders inferred from the Flycast fork",
    ),
    "nxemu": (
        "aucun dossier renseigné pour l'instant",
        "no folder registered yet",
    ),
    "nxemu-dev": (
        "aucun dossier renseigné pour l'instant",
        "no folder registered yet",
    ),
}

# Remarques sur le dossier BIOS : id -> (FR, EN).
BIOS_NOTES = {
    "rpcs3": (
        "Le firmware s'installe depuis le menu de RPCS3, avec votre fichier PUP.",
        "Install the firmware from the RPCS3 menu with your own PUP file.",
    ),
    "vita3k": (
        "Le firmware s'installe depuis le menu de Vita3K, avec votre fichier PUP.",
        "Install the firmware from the Vita3K menu with your own PUP file.",
    ),
    "azahar": (
        "Le fichier attendu est keys.txt.",
        "The expected file is keys.txt.",
    ),
    "azaharplus": (
        "Le fichier attendu est keys.txt.",
        "The expected file is keys.txt.",
    ),
    "erings": (
        "Déposez le BIOS ici, puis choisissez-le dans les réglages d'erings.",
        "Drop the BIOS here, then pick it in erings settings.",
    ),
    "xemu": (
        "Déposez les fichiers ici, puis choisissez-les dans les réglages de xemu.",
        "Drop the files here, then pick them in xemu settings.",
    ),
    "mame": (
        "Les BIOS sont des romsets (naomi.zip, neogeo.zip…), pas un dossier BIOS.",
        "BIOS files are romsets (naomi.zip, neogeo.zip…), not a BIOS folder.",
    ),
    "scarletnx": (
        "Les clés vont dans le dossier de données ou dans ~/.switch.",
        "Keys go in the data folder or in ~/.switch.",
    ),
}

HEADER = {
    0: {
        "title": "Dossiers d'application",
        "intro": (
            "Chaque application installe son AppImage dans son propre dossier. "
            "Ensuite, elle crée ses dossiers de configuration, de données et de "
            "BIOS dans votre compte. Cette page liste les deux, application par "
            "application."
        ),
        "note_title": "Les chemins suivent votre compte",
        "note": (
            "`~` est le dossier de votre compte, par exemple `/home/ps5`. "
            "Si `XDG_CONFIG_HOME` ou `XDG_DATA_HOME` sont définis, remplacez "
            "`~/.config` et `~/.local/share` par leur valeur."
        ),
        "common_title": "Dossiers communs",
        "common": [
            ("AppImage installée", "`~/.local/share/emu-center/apps/<application>/`"),
            (
                "Raccourci du menu",
                "`~/.local/share/applications/emu-center-<application>.desktop`",
            ),
            ("Plugins (métadonnées)", "`~/.local/share/emu-center/plugins/`"),
        ],
        "bios_warning_title": "Aucun BIOS n'est téléchargé",
        "bios_warning": (
            "Gaming Center ne fournit aucun BIOS ni firmware. Déposez les vôtres "
            "dans le dossier indiqué."
        ),
        "how_title": "Comment ouvrir un dossier",
        "how": (
            "Dans Gaming Center, ouvrez la fiche de l'application : chaque "
            "dossier a un bouton qui l'ouvre directement. Pour retrouver les "
            "dossiers vous-même, suivez la page "
            "[Trouver les dossiers](trouver-dossiers.md)."
        ),
        "columns": ["Icône", "Application", "Installation", "Configuration", "Données", "BIOS / firmware"],
        "empty": "—",
        "unconfirmed_title": "Dossiers à confirmer",
        "unconfirmed_intro": (
            "Ces applications n'ont pas de dossier confirmé. Les chemins affichés "
            "sont des suppositions. Lancez l'application une fois, puis comparez "
            "avec votre machine."
        ),
        "unconfirmed_columns": ["Icône", "Application", "Ce qu'il faut vérifier", "Chemin supposé"],
        "none_title": "Applications sans dossier renseigné",
        "none_intro": (
            "Pour ces applications, aucun dossier n'est renseigné : le bouton "
            "« Ouvrir le dossier » n'existe pas encore."
        ),
        "bios_title": "BIOS et firmware",
        "bios_intro": (
            "Ces entrées ne s'installent pas : elles indiquent où déposer vos "
            "fichiers pour les émulateurs."
        ),
        "bios_columns": ["Fichier", "Dossier", "Remarque"],
        "flatpak": "Flatpak",
        "archive": "Archive",
        "appimage": "AppImage",
        "generated": "Page générée par `tools/wiki_folders.py` : ne pas éditer à la main.",
    },
    1: {
        "title": "Application folders",
        "intro": (
            "Each application installs its AppImage in its own folder. Then it "
            "creates its configuration, data and BIOS folders in your account. "
            "This page lists both, application by application."
        ),
        "note_title": "Paths follow your account",
        "note": (
            "`~` is your home folder, for example `/home/ps5`. "
            "If `XDG_CONFIG_HOME` or `XDG_DATA_HOME` are set, replace "
            "`~/.config` and `~/.local/share` with their value."
        ),
        "common_title": "Common folders",
        "common": [
            ("Installed AppImage", "`~/.local/share/emu-center/apps/<application>/`"),
            (
                "Menu shortcut",
                "`~/.local/share/applications/emu-center-<application>.desktop`",
            ),
            ("Plugins (metadata)", "`~/.local/share/emu-center/plugins/`"),
        ],
        "bios_warning_title": "No BIOS is downloaded",
        "bios_warning": (
            "Gaming Center provides no BIOS or firmware. Put your own files in the "
            "folder shown."
        ),
        "how_title": "How to open a folder",
        "how": (
            "In Gaming Center, open the application page: each folder has a "
            "button that opens it directly. To find the folders yourself, "
            "follow the [Find the folders](trouver-dossiers.md) page."
        ),
        "columns": ["Icon", "Application", "Install", "Configuration", "Data", "BIOS / firmware"],
        "empty": "—",
        "unconfirmed_title": "Folders to confirm",
        "unconfirmed_intro": (
            "These applications have no confirmed folder. The paths shown are "
            "guesses. Start the application once, then compare with your machine."
        ),
        "unconfirmed_columns": ["Icon", "Application", "What to check", "Assumed path"],
        "none_title": "Applications with no folder",
        "none_intro": (
            "For these applications no folder is registered: the "
            "\"Open folder\" button does not exist yet."
        ),
        "bios_title": "BIOS and firmware",
        "bios_intro": (
            "These entries do not install anything: they show where to put your "
            "files for the emulators."
        ),
        "bios_columns": ["File", "Folder", "Note"],
        "flatpak": "Flatpak",
        "archive": "Archive",
        "appimage": "AppImage",
        "generated": "Page generated by `tools/wiki_folders.py`: do not edit by hand.",
    },
}


def load_apps() -> list[dict]:
    data = yaml.safe_load((ROOT / "sources.yml").read_text(encoding="utf-8"))
    return data["apps"] if isinstance(data, dict) else data


def display_path(value: str | None) -> str:
    """Chemin lisible : variables XDG → dossiers du compte."""
    if not value:
        return ""
    text = str(value)
    for variable, folder in (
        ("$XDG_CONFIG_HOME", "~/.config"),
        ("$XDG_DATA_HOME", "~/.local/share"),
        ("$XDG_STATE_HOME", "~/.local/state"),
        ("$HOME", "~"),
    ):
        text = text.replace(variable, folder)
    return text


def icon(app_id: str) -> str:
    """Icône de l'application, vide si le wiki n'en a pas."""
    if (ICONS / f"{app_id}.png").is_file():
        return f'<img src="../../assets/icons/{app_id}.png" width="28" alt="">'
    return ""


def install_cell(app: dict, texts: dict) -> str:
    mode = app.get("mode") or "appimage"
    app_id = app["id"]
    if mode == "flatpak":
        flatpak_id = app.get("flatpak_id") or ""
        return f"{texts['flatpak']}<br><small><code>{flatpak_id}</code></small>"
    if mode not in {"appimage", "archive", "script", "rpm"}:
        return texts["empty"]
    folder = INSTALL_DIR.replace("<id>", app_id)
    binary = app.get("binary_name") or ""
    line = f"<code>{folder}</code>"
    if binary:
        line += f"<br><small><code>{binary}</code></small>"
    if mode == "archive":
        line += f"<br><small>{texts['archive']}</small>"
    return line


def row(app: dict, texts: dict, lang: int) -> str:
    app_id = app["id"]
    name = app.get("name") or app_id
    if app_id in UNCONFIRMED:
        name = f"❓ {name}"
    cells = [
        icon(app_id),
        f"**{name}**",
        install_cell(app, texts),
        cell_path(app, "config", texts, lang),
        cell_path(app, "data", texts, lang),
        cell_path(app, "bios", texts, lang),
    ]
    return "| " + " | ".join(cells) + " |"


def cell_path(app: dict, key: str, texts: dict, lang: int) -> str:
    value = (app.get("dirs") or {}).get(key)
    path = display_path(value)
    if not path:
        return texts["empty"]
    line = f"<code>{path}</code>"
    note = BIOS_NOTES.get(app["id"]) if key == "bios" else None
    if note:
        line += f"<br><small>{note[lang]}</small>"
    return line


def section_table(apps: list[dict], texts: dict, lang: int) -> list[str]:
    head = "| " + " | ".join(texts["columns"]) + " |"
    sep = "| " + " | ".join(["---"] * len(texts["columns"])) + " |"
    return [head, sep] + [row(app, texts, lang) for app in apps]


def build(lang: int) -> str:
    texts = HEADER[lang]
    apps = load_apps()
    lines: list[str] = [
        "---",
        f"title: {texts['title']}",
        "---",
        "",
        f"<!-- {texts['generated']} -->",
        "",
        f"# {texts['title']}",
        "",
        texts["intro"],
        "",
        f"!!! info \"{texts['note_title']}\"",
        f"    {texts['note']}",
        "",
        f"## {texts['common_title']}",
        "",
        "| | |",
        "| --- | --- |",
    ]
    for label, path in texts["common"]:
        lines.append(f"| {label} | {path} |")
    lines += [
        "",
        f"!!! warning \"{texts['bios_warning_title']}\"",
        f"    {texts['bios_warning']}",
        "",
        f"## {texts['how_title']}",
        "",
        texts["how"],
        "",
    ]

    unconfirmed = [app for app in apps if app["id"] in UNCONFIRMED]
    confirmed = [app for app in apps if app["id"] not in UNCONFIRMED and app.get("kind") != "bios"]

    for kind, category, title_fr, title_en in SECTIONS:
        group = [
            app
            for app in confirmed
            if (app.get("kind") or "tool") == kind
            and (app.get("category") or "") == category
        ]
        if not group:
            continue
        group.sort(key=lambda app: str(app.get("name") or app["id"]).lower())
        title = title_fr if lang == 0 else title_en
        lines += [f"## {title}", ""] + section_table(group, texts, lang) + [""]

    # Applications d'un type non listé ci-dessus (catégorie inattendue).
    placed = {
        app["id"]
        for kind, category, _, _ in SECTIONS
        for app in confirmed
        if (app.get("kind") or "tool") == kind and (app.get("category") or "") == category
    }
    rest = [app for app in confirmed if app["id"] not in placed]
    if rest:
        rest.sort(key=lambda app: str(app.get("name") or app["id"]).lower())
        title = "Autres" if lang == 0 else "Other"
        lines += [f"## {title}", ""] + section_table(rest, texts, lang) + [""]

    if unconfirmed:
        lines += [
            f"## {texts['unconfirmed_title']}",
            "",
            texts["unconfirmed_intro"],
            "",
            "| " + " | ".join(texts["unconfirmed_columns"]) + " |",
            "| " + " | ".join(["---"] * len(texts["unconfirmed_columns"])) + " |",
        ]
        for app in sorted(unconfirmed, key=lambda app: str(app.get("name") or app["id"]).lower()):
            reason = UNCONFIRMED[app["id"]][lang]
            paths: list[str] = []
            for key in ("config", "data", "bios"):
                path = display_path((app.get("dirs") or {}).get(key))
                if path and path not in paths:
                    paths.append(path)
            guessed = ", ".join(f"<code>{path}</code>" for path in paths)
            lines.append(
                f"| {icon(app['id'])} | **{app.get('name') or app['id']}** | {reason} "
                f"| {guessed or texts['empty']} |"
            )
        lines.append("")

    empty_apps = [
        app
        for app in apps
        if app.get("kind") != "bios"
        and not any((app.get("dirs") or {}).get(key) for key in ("config", "data", "bios"))
        and app["id"] not in UNCONFIRMED
    ]
    if empty_apps:
        empty_apps.sort(key=lambda app: str(app.get("name") or app["id"]).lower())
        lines += [f"## {texts['none_title']}", "", texts["none_intro"], ""]
        for app in empty_apps:
            label = ICON_ROW.format(icon=icon(app["id"]), name=app.get("name") or app["id"])
            lines.append(label)
        lines.append("")

    bios_entries = [app for app in apps if app.get("kind") == "bios"]
    if bios_entries:
        lines += [
            f"## {texts['bios_title']}",
            "",
            texts["bios_intro"],
            "",
            "| " + " | ".join(texts["bios_columns"]) + " |",
            "| " + " | ".join(["---"] * len(texts["bios_columns"])) + " |",
        ]
        for app in sorted(bios_entries, key=lambda app: str(app.get("name") or app["id"]).lower()):
            files = [
                entry.get("path")
                for entry in ((app.get("bios") or {}).get("files") or [])
                if isinstance(entry, dict)
            ]
            folder = display_path((app.get("dirs") or {}).get("bios")) or texts["empty"]
            note = BIOS_NOTES.get(app["id"])
            lines.append(
                f"| {'<br>'.join(f'<code>{name}</code>' for name in files if name) or texts['empty']} "
                f"| <code>{folder}</code> | {note[lang] if note else texts['empty']} |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    OUT_FR.write_text(build(0), encoding="utf-8")
    OUT_EN.write_text(build(1), encoding="utf-8")
    print(f"✔ {OUT_FR.relative_to(ROOT)} écrit")
    print(f"✔ {OUT_EN.relative_to(ROOT)} écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

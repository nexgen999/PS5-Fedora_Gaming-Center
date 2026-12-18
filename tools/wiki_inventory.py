"""Génère la page d'inventaire du wiki depuis sources.yml + le catalogue.

Utilisation : python3 tools/wiki_inventory.py

Écrit wiki/docs/catalogue/inventaire.md et inventaire.en.md. À relancer quand
sources.yml change.
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG_URL = (
    "https://raw.githubusercontent.com/nexgen999/PS5-Fedora_Gaming-Center/main/catalog/index.json"
)

CATEGORIES = [
    ("sony", "Sony", "Sony"),
    ("nintendo", "Nintendo", "Nintendo"),
    ("sega", "Sega", "Sega"),
    ("microsoft", "Microsoft", "Microsoft"),
    ("arcade", "Arcade", "Arcade"),
    ("multi", "Multi-systèmes", "Multi-system"),
    ("frontend", "Front-ends", "Front-ends"),
    ("pcapp", "PC / Gaming", "PC / Gaming"),
    ("outil", "Utilitaires", "Utilities"),
    ("bios", "BIOS", "BIOS"),
    ("other", "Autres", "Other"),
]

MODE_LABEL = {
    "appimage": ("AppImage", "AppImage"),
    "archive": ("Archive", "Archive"),
    "flatpak": ("Flatpak", "Flatpak"),
    "script": ("Script", "Script"),
    "rpm": ("RPM", "RPM"),
    "bios": ("—", "—"),
    "external": ("Lien direct", "Direct link"),
}

OK = "✅"
NO = "—"


def load_catalog() -> dict:
    """Catalogue local (écrit par la synchro), sinon catalogue distant.

    L'ordre compte : le workflow « Sync assets » régénère cette page juste
    après avoir mis à jour catalog/index.json, donc avant le commit. Lire le
    fichier local évite de repartir de la version encore en ligne.
    """
    local = ROOT / "catalog/index.json"
    if local.is_file():
        try:
            entries = json.loads(local.read_text()).get("entries", {})
            if entries:
                return entries
        except Exception:  # noqa: BLE001 - catalogue local illisible
            pass
    try:
        with urllib.request.urlopen(CATALOG_URL, timeout=30) as resp:
            return json.load(resp).get("entries", {})
    except Exception:  # noqa: BLE001 - pas de réseau : page sans versions
        return {}


def load_sources() -> list[dict]:
    data = yaml.safe_load((ROOT / "sources.yml").read_text())
    return data["apps"] if isinstance(data, dict) else data


def archive_format(app: dict) -> str:
    """Format réel d'une archive, d'après le motif d'asset ou l'URL."""
    text = f"{app.get('asset_pattern') or ''} {app.get('url') or ''}"
    for ext in ("tar.gz", "tar.xz", "tar.bz2", ".tgz", ".zip", ".7z"):
        if ext in text:
            return ext.lstrip(".")
    return "archive"


def fmt_label(app: dict, lang: int) -> str:
    mode = app.get("mode") or "external"
    if mode == "external" and app.get("kind") == "bios":
        return "Page BIOS" if not lang else "BIOS page"
    label = MODE_LABEL.get(mode, (mode, mode))[lang]
    if mode == "archive":
        label = f"Archive ({archive_format(app)})"
    return label


def has_mirror(app: dict, cat: dict | None) -> bool:
    return bool(app.get("mirror") and cat and cat.get("assets"))


def short_version(version: str) -> str:
    """Raccourcit les versions de build (hash long) pour garder la table lisible."""
    if len(version) <= 26:
        return version
    return f"{version[:12]}…{version[-10:]}"


def size_mb(size: int | None) -> str:
    if not size:
        return ""
    return f"{size / 1_000_000:.0f} Mo".replace("Mo", "MB")


def cells(app: dict, cat: dict | None) -> dict[str, str]:
    flatpak = NO
    if app.get("flatpak_id"):
        remote = str(app.get("flatpak_remote") or "").strip()
        if remote:
            flatpak = remote[:1].upper() + remote[1:]
        else:
            flatpak = f"[Flathub](https://flathub.org/apps/{app['flatpak_id']})"

    upstream = NO
    if app.get("repo"):
        upstream = f"[GitHub](https://github.com/{app['repo']})"
    elif app.get("homepage"):
        upstream = f"[Site]({app['homepage']})"
    elif app.get("url"):
        upstream = f"[Lien]({app['url']})"

    mirror = NO
    assets = (cat or {}).get("assets") or []
    if app.get("mirror") and assets:
        asset = assets[0]
        url = asset.get("mirror_url") or ""
        mirror = f"[{size_mb(asset.get('size')) or 'latest'}]({url})" if url else OK

    icon = OK if (ROOT / "plugins/icons" / f"{app['id']}.png").exists() else NO
    version = short_version((cat or {}).get("version") or "—")
    return {"flatpak": flatpak, "upstream": upstream, "mirror": mirror, "icon": icon, "version": version}


def escape(text: str) -> str:
    return str(text).replace("|", "\\|")


def build(lang: int, catalog: dict) -> str:
    apps = load_sources()
    groups: dict[str, list[dict]] = {}
    for app in apps:
        groups.setdefault(app.get("category") or "other", []).append(app)

    total = len(apps)
    mirrored = sum(1 for a in apps if has_mirror(a, catalog.get(a["id"])))
    flatpaks = sum(1 for a in apps if a.get("flatpak_id"))
    icon_missing = [a for a in apps if not (ROOT / "plugins/icons" / f"{a['id']}.png").exists()]
    mirror_missing = [a for a in apps if not has_mirror(a, catalog.get(a["id"]))]
    desc_key = "description_en" if lang else "description"

    if lang:
        lines = [
            "---",
            "title: Inventory",
            "---",
            "",
            "# Inventory of the catalogue",
            "",
            "This page lists every entry of the application, by category. For each entry the "
            "table gives the system, the installation format and the available sources.",
            "",
            "## Legend",
            "",
            "| Column | Meaning |",
            "| --- | --- |",
            "| Format | Type of download: AppImage, Flatpak, RPM, archive (tar.gz, tar.xz, zip). |",
            "| Flathub | A Flatpak package exists on Flathub. |",
            "| Upstream | The project publishes the file on GitHub or on its own site. |",
            "| Our mirror | The file is copied into the `latest` and `backup` releases of the project. |",
            "| Icon | The entry has its own 128×128 PNG icon. |",
            "",
            "A `—` means the source does not exist for this entry. The version comes from "
            "`catalog/index.json`. The mirror link goes to the `latest` release of the project.",
            "",
            "## Summary",
            "",
            "| Category | Entries | Mirror | Flatpak | No icon |",
            "| --- | :---: | :---: | :---: | :---: |",
        ]
    else:
        lines = [
            "---",
            "title: Inventaire",
            "---",
            "",
            "# Inventaire du catalogue",
            "",
            "Cette page liste toutes les entrées de l'application, par catégorie. Pour chaque "
            "entrée, le tableau donne le système, le format d'installation et les sources "
            "disponibles.",
            "",
            "## Légende",
            "",
            "| Colonne | Signification |",
            "| --- | --- |",
            "| Format | Type de téléchargement : AppImage, Flatpak, RPM, archive (tar.gz, tar.xz, zip). |",
            "| Flathub | Un paquet Flatpak existe sur Flathub. |",
            "| Amont | Le projet publie le fichier sur GitHub ou sur son propre site. |",
            "| Notre miroir | Le fichier est copié dans les releases `latest` et `backup` du projet. |",
            "| Icône | L'entrée a sa propre icône PNG 128×128. |",
            "",
            "Un `—` signifie que la source n'existe pas pour cette entrée. La version vient de "
            "`catalog/index.json`. Le lien du miroir mène à la release `latest` du projet.",
            "",
            "## Vue d'ensemble",
            "",
            "| Catégorie | Entrées | Miroir | Flatpak | Sans icône |",
            "| --- | :---: | :---: | :---: | :---: |",
        ]

    for key, label_fr, label_en in CATEGORIES:
        items = groups.get(key) or []
        if not items:
            continue
        label = label_en if lang else label_fr
        mir = sum(1 for a in items if has_mirror(a, catalog.get(a["id"])))
        fp = sum(1 for a in items if a.get("flatpak_id"))
        ni = sum(1 for a in items if not (ROOT / "plugins/icons" / f"{a['id']}.png").exists())
        lines.append(f"| {label} | {len(items)} | {mir} | {fp} | {ni} |")
    lines.append(
        f"| **{'Total' if lang else 'Total'}** | **{total}** | **{mirrored}** | "
        f"**{flatpaks}** | **{len(icon_missing)}** |"
    )
    lines.append("")

    for key, label_fr, label_en in CATEGORIES:
        items = groups.get(key) or []
        if not items:
            continue
        label = label_en if lang else label_fr
        lines.append(f"## {label}")
        lines.append("")
        if lang:
            lines.append(
                "| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |"
            )
        else:
            lines.append(
                "| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |"
            )
        lines.append("| --- | --- | --- | --- | :---: | :---: | :---: | :---: |")
        for app in items:
            cat = catalog.get(app["id"]) or {}
            c = cells(app, cat)
            systems = ", ".join(app.get("systems") or []) or "—"
            lines.append(
                f"| **{escape(app['name'])}**<br><small>{escape((app.get(desc_key) or '').strip())}</small> "
                f"| {escape(systems)} | {fmt_label(app, lang)} | `{escape(c['version'])}` "
                f"| {c['flatpak']} | {c['upstream']} | {c['mirror']} | {c['icon']} |"
            )
        lines.append("")

    if lang:
        lines += [
            "## What is missing",
            "",
            f"- **{len(mirror_missing)} entries** have no mirrored file. Most of them install "
            "from Flathub only, or use a direct link.",
            f"- **{len(icon_missing)} entries** have no icon.",
            "",
            "### Entries without a mirrored file",
            "",
            "| Entry | Format | Reason |",
            "| --- | --- | --- |",
        ]
    else:
        lines += [
            "## Ce qui manque",
            "",
            f"- **{len(mirror_missing)} entrées** n'ont pas de fichier miroir. La plupart "
            "s'installent seulement par Flathub, ou utilisent un lien direct.",
            f"- **{len(icon_missing)} entrées** n'ont pas d'icône.",
            "",
            "### Entrées sans fichier miroir",
            "",
            "| Entrée | Format | Raison |",
            "| --- | --- | --- |",
        ]
    for app in mirror_missing:
        mode = app.get("mode") or "external"
        if mode == "flatpak":
            reason = "Flatpak only" if lang else "Flatpak seulement"
        elif app.get("url"):
            reason = "Direct link, no mirror" if lang else "Lien direct, pas de miroir"
        else:
            reason = "No asset found" if lang else "Aucun asset trouvé"
        lines.append(f"| {escape(app['name'])} | {fmt_label(app, lang)} | {reason} |")
    lines.append("")
    if lang:
        lines.append(
            "To refresh this page after a change in `sources.yml`, run "
            "`python3 tools/wiki_inventory.py`."
        )
    else:
        lines.append(
            "Pour remettre cette page à jour après un changement dans `sources.yml`, lancez "
            "`python3 tools/wiki_inventory.py`."
        )
    lines.append("")

    if icon_missing:
        if lang:
            lines += ["### Entries without an icon", ""]
        else:
            lines += ["### Entrées sans icône", ""]
        lines.append(", ".join(escape(a["name"]) for a in icon_missing))
        lines.append("")

    return "\n".join(lines)


def main() -> None:
    catalog = load_catalog()
    (ROOT / "wiki/docs/catalogue/inventaire.md").write_text(build(0, catalog))
    (ROOT / "wiki/docs/catalogue/inventaire.en.md").write_text(build(1, catalog))
    print("✔ wiki/docs/catalogue/inventaire.md écrit")


if __name__ == "__main__":
    main()

"""Chargement, cache et actualisation des plugins décrivant chaque logiciel."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import i18n, net, paths

KIND_DIRS = {
    "emulator": "emulators",
    "frontend": "frontends",
    "pcapp": "pcapps",
    "tool": "tools",
    "bios": "bios",
}
KINDS = tuple(KIND_DIRS)


@dataclass(frozen=True)
class Plugin:
    data: dict[str, Any]
    path: Path | None = None

    @property
    def id(self) -> str:
        return str(self.data["id"])

    @property
    def version(self) -> str:
        return str(self.data.get("plugin_version") or "")

    @property
    def kind(self) -> str:
        return str(self.data.get("kind") or "tool")

    @property
    def name(self) -> str:
        return str(self.data.get("name") or self.id)

    @property
    def category(self) -> str:
        return str(self.data.get("category") or "")

    @property
    def systems(self) -> list[str]:
        value = self.data.get("systems")
        return [str(item) for item in value] if isinstance(value, list) else []

    @property
    def description(self) -> str:
        if i18n.LANG == "en":
            return str(self.data.get("description_en") or self.data.get("description") or "")
        return str(self.data.get("description") or "")

    @property
    def install(self) -> dict[str, Any]:
        value = self.data.get("install")
        return value if isinstance(value, dict) else {}

    @property
    def mode(self) -> str:
        return str(self.install.get("mode") or "appimage")

    @property
    def binary_name(self) -> str:
        return str(self.install.get("binary_name") or "")

    @property
    def dirs(self) -> dict[str, Any]:
        value = self.data.get("dirs")
        return value if isinstance(value, dict) else {}

    @property
    def bios(self) -> dict[str, Any] | None:
        value = self.data.get("bios")
        return value if isinstance(value, dict) else None

    @property
    def bios_notes(self) -> str:
        block = self.bios or {}
        key = "notes_en" if i18n.LANG == "en" else "notes_fr"
        return str(block.get(key) or block.get("notes_fr") or "")

    @property
    def homepage(self) -> str:
        return str(self.data.get("homepage") or "")

    @property
    def license(self) -> str:
        return str(self.data.get("license") or "")

    @property
    def publisher(self) -> str:
        return str(self.data.get("publisher") or "")

    @property
    def repo(self) -> str:
        return str(self.data.get("repo") or "")

    @property
    def links(self) -> list[dict[str, Any]]:
        """Liens officiels de téléchargement déclarés par le plugin."""
        value = self.data.get("links")
        return [item for item in value if isinstance(item, dict)] if isinstance(value, list) else []

    @property
    def command(self) -> str:
        """Commande système du logiciel (paquet RPM, binaire déjà présent)."""
        block = self.data.get("exec")
        return str(block.get("command") or "") if isinstance(block, dict) else ""

    @property
    def flatpak_id(self) -> str:
        """Identifiant Flathub proposé en alternative à l'AppImage."""
        block = self.data.get("exec")
        return str(block.get("flatpak_id") or "") if isinstance(block, dict) else ""

    @property
    def flatpak_remote(self) -> str:
        """Dépôt Flatpak alternatif (ex. flatpark) ; vide = Flathub."""
        block = self.data.get("exec")
        return str(block.get("flatpak_remote") or "") if isinstance(block, dict) else ""

    @property
    def flatpak_remote_url(self) -> str:
        """URL du fichier .flatpakrepo du dépôt alternatif."""
        block = self.data.get("exec")
        return str(block.get("flatpak_remote_url") or "") if isinstance(block, dict) else ""

    def dir_path(self, key: str) -> Path | None:
        return paths.expand(self.dirs.get(key))


def _parse(path: Path) -> Plugin | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict) or not data.get("id"):
        return None
    if data.get("kind") not in KINDS:
        return None
    return Plugin(data=data, path=path)


def _index_paths(base: Path) -> dict[str, str]:
    """Chemins attendus par plugins/index.json : id -> « dossier/fichier.json »."""
    try:
        data = json.loads((base / "index.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    items = data.get("plugins")
    if not isinstance(items, list):
        return {}
    expected: dict[str, str] = {}
    for item in items:
        if not isinstance(item, dict):
            continue
        plugin_id = str(item.get("id") or "")
        path = str(item.get("path") or "")
        if path.startswith("plugins/"):
            path = path[len("plugins/") :]
        if plugin_id and path:
            expected[plugin_id] = path
    return expected


def load() -> dict[str, Plugin]:
    """Plugins du dépôt (ou embarqués), écrasés par ceux du cache s'ils sont plus récents."""
    plugins: dict[str, Plugin] = {}
    base = paths.baseline_plugins_dir()
    if base.is_dir():
        expected = _index_paths(base)
        for path in sorted(base.glob("*/*.json")):
            plugin = _parse(path)
            if not plugin:
                continue
            # Un dossier extrait puis mis à jour peut garder l'ancien fichier
            # (RetroArch dans frontends/ et emulators/) : l'index tranche.
            wanted = expected.get(plugin.id)
            if wanted and wanted != f"{path.parent.name}/{path.name}":
                continue
            plugins[plugin.id] = plugin

    if paths.PLUGINS_DIR.is_dir():
        for path in sorted(paths.PLUGINS_DIR.glob("*.json")):
            plugin = _parse(path)
            if not plugin:
                continue
            current = plugins.get(plugin.id)
            # Un cache d'un autre type (kind) est ignoré : la version livrée
            # avec l'application gagne, par exemple quand une entrée change de
            # catégorie (RetroArch : front-end → émulateur).
            if current is None or (
                current.kind == plugin.kind and current.version != plugin.version
            ):
                plugins[plugin.id] = plugin
    return plugins


def by_kind(plugins: dict[str, Plugin], kind: str) -> list[Plugin]:
    return sorted(
        (plugin for plugin in plugins.values() if plugin.kind == kind),
        key=lambda plugin: (plugin.category, plugin.name.lower()),
    )


def clean_cache() -> int:
    """Vide les plugins téléchargés : la version livrée avec l'app reprend la main."""
    if not paths.PLUGINS_DIR.is_dir():
        return 0
    removed = 0
    for path in paths.PLUGINS_DIR.glob("*.json"):
        path.unlink(missing_ok=True)
        removed += 1
    return removed


def refresh(journal=None) -> int:
    """Télécharge les plugins dont la version a changé. Retourne le nombre mis à jour."""
    try:
        index = net.fetch_json(paths.plugins_index_url())
    except net.NetError as exc:
        if journal:
            journal.emit(f"Index des plugins inaccessible : {exc}", "warning")
        return 0
    items = (index or {}).get("plugins")
    if not isinstance(items, list):
        if journal:
            journal.emit("Index des plugins invalide", "warning")
        return 0

    paths.ensure_dirs()
    updated = 0
    for item in items:
        if not isinstance(item, dict):
            continue
        plugin_id = str(item.get("id") or "")
        remote_path = str(item.get("path") or "")
        remote_version = str(item.get("plugin_version") or "")
        digest = item.get("sha256")
        if not plugin_id or not remote_path:
            continue
        stored = paths.PLUGINS_DIR / f"{plugin_id}.json"
        if stored.is_file() and remote_version:
            try:
                current = json.loads(stored.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                current = {}
            if str(current.get("plugin_version") or "") == remote_version:
                continue
        url = f"{paths.RAW_BASE}/{net.quote_path(remote_path)}"
        temporary = stored.with_name(stored.name + ".tmp")
        try:
            net.download(url, temporary, sha256=str(digest) if digest else None)
            os.replace(temporary, stored)
        except net.NetError as exc:
            if journal:
                journal.emit(f"Plugin {plugin_id} non actualisé : {exc}", "warning")
            continue
        updated += 1

    # Retire les plugins en cache qui ne sont plus dans l'index (entrée
    # supprimée ou déplacée dans sources.yml).
    known = {str(item.get("id")) for item in items if isinstance(item, dict)}
    for stored in paths.PLUGINS_DIR.glob("*.json"):
        if stored.stem not in known:
            stored.unlink(missing_ok=True)

    if journal:
        message = (
            f"{updated} plugin(s) mis à jour" if updated else "Plugins déjà à jour"
        )
        journal.emit(message, "done")
    return updated


def hook_path(plugin: Plugin, key: str) -> Path | None:
    """Chemin d'un hook shell déclaré par le plugin, s'il existe."""
    hooks = plugin.data.get("hooks")
    name = hooks.get(key) if isinstance(hooks, dict) else None
    if not name:
        return None
    for base in (paths.PLUGINS_DIR / "hooks", paths.baseline_plugins_dir() / "hooks"):
        candidate = base / str(name)
        if candidate.is_file():
            return candidate
    return None

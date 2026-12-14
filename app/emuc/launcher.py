"""Lancement des applications installées et ouverture de leurs dossiers."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from . import installer, paths
from .i18n import _L
from .plugins import Plugin


def _flatpak_id(plugin: Plugin) -> str:
    value = plugin.data.get("exec")
    return str(value.get("flatpak_id") or "") if isinstance(value, dict) else ""


def binary_path(plugin: Plugin) -> Path | None:
    if plugin.mode in ("flatpak", "rpm"):
        return None
    binary = installer.installed_binary(plugin.id)
    if binary is not None:
        return binary
    name = plugin.binary_name
    if name:
        candidate = paths.installed_dir(plugin.id) / name
        if candidate.exists():
            return candidate
    return None


def launch(plugin: Plugin) -> tuple[bool, str]:
    flatpak_id = _flatpak_id(plugin)
    # Une AppImage du catalogue peut avoir été installée via Flatpak.
    flatpak_installed = installer.method_of(plugin) == "flatpak"
    if flatpak_id and (plugin.mode == "flatpak" or flatpak_installed):
        try:
            subprocess.Popen(
                ["flatpak", "run", flatpak_id],
                start_new_session=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        except OSError as exc:
            return False, str(exc)
        return True, _L(f"{plugin.name} lancé.", f"{plugin.name} started.")

    binary = binary_path(plugin)
    if binary is None and (plugin.mode == "rpm" or installer.method_of(plugin) == "rpm"):
        return _launch_command(plugin)
    if binary is None:
        return False, _L(f"{plugin.name} n'est pas installé.", f"{plugin.name} is not installed.")
    args = [str(binary)]
    extra = plugin.install.get("launch_args")
    if isinstance(extra, list):
        args.extend(str(item) for item in extra)
    try:
        subprocess.Popen(
            args,
            cwd=str(binary.parent),
            start_new_session=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError as exc:
        return False, str(exc)
    return True, _L(f"{plugin.name} lancé.", f"{plugin.name} started.")


def _launch_command(plugin: Plugin) -> tuple[bool, str]:
    """Lance un paquet RPM installé : commande du système (goverlay…)."""
    name = plugin.command or plugin.id
    if not shutil.which(name):
        return False, _L(
            f"Commande introuvable : {name}. Réinstalle {plugin.name}.",
            f"Command not found: {name}. Reinstall {plugin.name}.",
        )
    try:
        subprocess.Popen(
            [name],
            start_new_session=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError as exc:
        return False, str(exc)
    return True, _L(f"{plugin.name} lancé.", f"{plugin.name} started.")


def folder_path(plugin: Plugin, key: str) -> Path | None:
    if key == "install":
        path = paths.installed_dir(plugin.id)
        return path if path.exists() else None
    return plugin.dir_path(key)


def open_folder(plugin: Plugin, key: str) -> tuple[bool, str]:
    path = folder_path(plugin, key)
    if path is None:
        return False, _L("Dossier indisponible pour ce logiciel.", "No folder for this app.")
    try:
        path.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        return False, str(exc)
    try:
        subprocess.Popen(
            ["xdg-open", str(path)],
            start_new_session=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError as exc:
        return False, str(exc)
    return True, _L(f"Dossier ouvert : {path}", f"Folder opened: {path}")


def available_folders(plugin: Plugin) -> list[tuple[str, str, Path]]:
    """(clé, libellé, chemin) des dossiers existants ou déclarés."""
    found: list[tuple[str, str, Path]] = []
    install_dir = paths.installed_dir(plugin.id)
    if install_dir.exists():
        found.append(("install", _L("Installation", "Installation"), install_dir))
    labels = {
        "config": _L("Configuration", "Configuration"),
        "data": _L("Données", "Data"),
        "bios": _L("BIOS / firmware", "BIOS / firmware"),
    }
    seen = {path for _, _, path in found}
    for key, label in labels.items():
        path = plugin.dir_path(key)
        # Plusieurs clés peuvent pointer le même dossier (Ryujinx, Ymir…) :
        # une seule ligne, sinon l'utilisateur voit deux fois le même dossier.
        if path is not None and path not in seen:
            seen.add(path)
            found.append((key, label, path))
    return found

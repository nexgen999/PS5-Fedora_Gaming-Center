"""Mise à jour de l'application depuis le dépôt git ou une release GitHub."""

from __future__ import annotations

import os
import shutil
import tarfile
import tempfile
from dataclasses import dataclass
from pathlib import Path

from . import net, paths
from .i18n import _L
from .plugins import Plugin


@dataclass
class AppUpdate:
    available: bool = False
    version: str = ""
    notes_url: str = ""
    error: str = ""


def _parse_version(text: str) -> tuple[int, ...]:
    cleaned = text.strip().lstrip("vV")
    parts: list[int] = []
    for chunk in cleaned.replace("-", ".").split("."):
        digits = "".join(char for char in chunk if char.isdigit())
        parts.append(int(digits) if digits else 0)
    return tuple(parts) if parts else (0,)


def check(journal=None) -> AppUpdate:
    try:
        release = net.fetch_json(paths.RELEASES_API)
    except net.NetError as exc:
        if journal:
            journal.emit(_L(f"Vérification impossible : {exc}", f"Check failed: {exc}"), "warning")
        return AppUpdate(error=str(exc))
    if not release:
        return AppUpdate(error=_L("Aucune release publiée", "No published release"))
    tag = str(release.get("tag_name") or "")
    available = _parse_version(tag) > _parse_version(paths.APP_VERSION)
    return AppUpdate(
        available=available,
        version=tag.lstrip("vV"),
        notes_url=str(release.get("html_url") or ""),
    )


def _is_git_checkout() -> bool:
    return (paths.REPO_DIR / ".git").exists()


def _privileged(command: list[str]) -> list[str]:
    if os.access(paths.REPO_DIR, os.W_OK):
        return command
    return ["pkexec", *command]


def _apply_git(journal) -> tuple[bool, str]:
    journal.emit(_L("Mise à jour depuis le dépôt git…", "Updating from the git repository…"))
    steps = [
        _privileged(["git", "fetch", "--all", "--prune"]),
        _privileged(["git", "reset", "--hard", "origin/main"]),
    ]
    for command in steps:
        if journal.run(command, cwd=paths.REPO_DIR):
            return False, _L("La mise à jour git a échoué.", "Git update failed.")
    if journal.run(_privileged(["bash", str(paths.APP_DIR / "install.sh")]), cwd=paths.APP_DIR):
        return False, _L("La réinstallation a échoué.", "Reinstallation failed.")
    return True, _L("Mise à jour terminée — redémarre Gaming Center.", "Update complete — restart Gaming Center.")


def _apply_archive(journal) -> tuple[bool, str]:
    journal.emit(_L("Recherche de la dernière release…", "Looking for the latest release…"))
    try:
        release = net.fetch_json(paths.RELEASES_API)
    except net.NetError as exc:
        return False, str(exc)
    if not release:
        return False, _L("Aucune release disponible.", "No release available.")
    assets = release.get("assets")
    if not isinstance(assets, list):
        return False, _L("Release sans fichiers.", "Release has no files.")

    asset = None
    for candidate in assets:
        if isinstance(candidate, dict) and str(candidate.get("name", "")).endswith(".tar.gz"):
            asset = candidate
            break
    if asset is None:
        return False, _L("Archive introuvable dans la release.", "Archive not found in the release.")

    with tempfile.TemporaryDirectory(prefix="emu-center-update-") as temporary:
        archive = Path(temporary) / str(asset["name"])
        digest = str(asset.get("digest") or "")
        sha256 = digest.split(":", 1)[1] if digest.startswith("sha256:") else None
        try:
            net.download(str(asset["browser_download_url"]), archive, sha256=sha256)
        except net.NetError as exc:
            return False, str(exc)
        journal.emit(_L("Extraction de l'archive…", "Extracting archive…"))
        try:
            with tarfile.open(archive) as bundle:
                try:
                    bundle.extractall(temporary, filter="data")
                except TypeError:
                    bundle.extractall(temporary)
        except (OSError, tarfile.TarError) as exc:
            return False, str(exc)

        roots = [path for path in Path(temporary).iterdir() if path.is_dir()]
        root = roots[0] if roots else Path(temporary)
        source = root / "app"
        script = root / "install.sh"
        if not script.is_file():
            script = source / "install.sh"
        if not script.is_file() or not source.is_dir():
            return False, _L("Archive d'installation invalide.", "Invalid installation archive.")
        journal.emit(_L("Installation dans /opt/emu-center…", "Installing to /opt/emu-center…"))
        if journal.run(["pkexec", "bash", str(script), "--source", str(source)], cwd=root):
            return False, _L("L'installation a échoué.", "Installation failed.")
    return True, _L("Mise à jour terminée — redémarre Gaming Center.", "Update complete — restart Gaming Center.")


def apply(journal) -> tuple[bool, str]:
    """Applique la dernière version disponible (git en priorité, sinon release)."""
    if _is_git_checkout():
        return _apply_git(journal)
    return _apply_archive(journal)


def uninstall_self() -> tuple[bool, str]:
    script = paths.APP_DIR / "install.sh"
    if not script.is_file():
        return False, _L("install.sh introuvable.", "install.sh not found.")
    import subprocess

    try:
        code = subprocess.run(
            ["pkexec", "bash", str(script), "--uninstall"], check=False
        ).returncode
    except OSError as exc:
        return False, str(exc)
    if code:
        return False, _L("La désinstallation a échoué.", "Uninstallation failed.")
    return True, _L("Gaming Center a été désinstallé.", "Gaming Center has been uninstalled.")


def pending_updates(plugins: dict[str, Plugin], catalog) -> list[tuple[Plugin, str, str]]:
    """[(plugin, version installée, version disponible)] pour les mises à jour en attente."""
    from . import installer

    pending: list[tuple[Plugin, str, str]] = []
    for plugin in plugins.values():
        if plugin.kind == "bios":
            continue
        current = installer.installed_version(plugin.id)
        available = catalog.version(plugin.id)
        if current and available and current != available:
            pending.append((plugin, current, available))
    return sorted(pending, key=lambda item: item[0].name.lower())


def cleanup_downloads(keep: set[str] | None = None) -> int:
    """Supprime les archives téléchargées qui ne correspondent à aucune installation."""
    removed = 0
    if not paths.DOWNLOADS_DIR.is_dir():
        return 0
    for path in list(paths.DOWNLOADS_DIR.iterdir()):
        if keep and path.name in keep:
            continue
        if path.is_file() and path.suffix == ".part":
            path.unlink(missing_ok=True)
            removed += 1
    shutil.rmtree(paths.DOWNLOADS_DIR / "tmp", ignore_errors=True)
    return removed

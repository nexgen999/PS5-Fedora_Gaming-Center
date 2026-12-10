"""Mise à jour de l'application depuis le dépôt git, une release ou `main`."""

from __future__ import annotations

import os
import re
import shutil
import tarfile
import tempfile
from dataclasses import dataclass
from pathlib import Path

from . import net, paths
from .i18n import _L
from .plugins import Plugin, clean_cache

VERSION_URL = f"{paths.RAW_BASE}/app/version.txt"
BRANCH_ARCHIVE = f"https://github.com/{paths.REPO_SLUG}/archive/refs/heads/{paths.BRANCH}.tar.gz"
APP_TAG = re.compile(r"^v\d")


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


def _app_release() -> dict | None:
    """Première release dont le tag ressemble à une version (`v0.2.3`)."""
    releases = net.fetch_json_list(paths.RELEASES_LIST_API)
    for release in releases:
        if not isinstance(release, dict) or release.get("draft"):
            continue
        if not APP_TAG.match(str(release.get("tag_name") or "")):
            continue
        assets = release.get("assets")
        archives = [
            asset
            for asset in assets or []
            if isinstance(asset, dict) and str(asset.get("name", "")).endswith(".tar.gz")
        ]
        if archives:
            return release
    return None


def _branch_version() -> str:
    """Version publiée sur `main`, même sans release ni tag."""
    try:
        return net.fetch_text(VERSION_URL).strip()
    except net.NetError:
        return ""


def check(journal=None) -> AppUpdate:
    """Compare la version installée avec la dernière version publiée."""
    version = ""
    notes_url = ""
    error = ""
    try:
        release = _app_release()
    except net.NetError as exc:
        release = None
        error = str(exc)
    if release:
        version = str(release.get("tag_name") or "").lstrip("vV")
        notes_url = str(release.get("html_url") or "")

    branch = _branch_version()
    if _parse_version(branch) > _parse_version(version):
        version = branch
        notes_url = f"{paths.REPO_URL}/blob/{paths.BRANCH}/CHANGELOG.md"

    if not version:
        message = error or _L(
            "Aucune version publiée pour l'application.",
            "No published version for the application.",
        )
        if journal:
            journal.emit(message, "warning")
        return AppUpdate(error=message)

    available = _parse_version(version) > _parse_version(paths.APP_VERSION)
    if journal:
        journal.emit(
            _L(f"Version publiée : {version}", f"Published version: {version}"),
            "info",
        )
    return AppUpdate(available=available, version=version, notes_url=notes_url)


def _is_git_checkout() -> bool:
    return (paths.REPO_DIR / ".git").exists()


def _privileged(command: list[str]) -> list[str]:
    if os.access(paths.REPO_DIR, os.W_OK):
        return command
    return ["pkexec", *command]


def _apply_git(journal, progress=None) -> tuple[bool, str]:
    journal.emit(_L("Mise à jour depuis le dépôt git…", "Updating from the git repository…"))
    steps = [
        _privileged(["git", "fetch", "--all", "--prune"]),
        _privileged(["git", "reset", "--hard", f"origin/{paths.BRANCH}"]),
    ]
    for command in steps:
        if journal.run(command, cwd=paths.REPO_DIR):
            return False, _L("La mise à jour git a échoué.", "Git update failed.")
    if journal.run(_privileged(["bash", str(paths.APP_DIR / "install.sh")]), cwd=paths.APP_DIR):
        return False, _L("La réinstallation a échoué.", "Reinstallation failed.")
    return True, _L(
        "Mise à jour terminée — redémarre Gaming Center.",
        "Update complete — restart Gaming Center.",
    )


def _apply_archive(journal, progress=None) -> tuple[bool, str]:
    journal.emit(_L("Recherche de la dernière version…", "Looking for the latest version…"))
    release = None
    url = ""
    name = ""
    sha256 = None

    try:
        release = _app_release()
    except net.NetError:
        release = None

    if release:
        for candidate in release.get("assets") or []:
            if isinstance(candidate, dict) and str(candidate.get("name", "")).endswith(
                ".tar.gz"
            ):
                url = str(candidate.get("browser_download_url") or "")
                name = str(candidate.get("name") or "update.tar.gz")
                digest = str(candidate.get("digest") or "")
                sha256 = digest.split(":", 1)[1] if digest.startswith("sha256:") else None
                break
    if not url:
        # Pas encore de release taguée : on installe l'archive de `main`.
        url = BRANCH_ARCHIVE
        name = "main.tar.gz"

    with tempfile.TemporaryDirectory(prefix="emu-center-update-") as temporary:
        archive = Path(temporary) / name
        try:
            net.download(url, archive, sha256=sha256, progress=progress)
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
        if shutil.which("pkexec"):
            command = ["pkexec", "bash", str(script), "--source", str(source)]
        else:
            command = ["sudo", "bash", str(script), "--source", str(source)]
        if journal.run(command, cwd=root):
            return False, _L(
                "L'installation a échoué. Lance install.sh à la main pour voir le message complet.",
                "Installation failed. Run install.sh manually to see the full message.",
            )
    return True, _L(
        "Mise à jour terminée — redémarre Gaming Center.",
        "Update complete — restart Gaming Center.",
    )


def apply(journal, progress=None) -> tuple[bool, str]:
    """Applique la dernière version disponible (git en priorité, sinon archive).

    ``progress`` reçoit l'avancement du téléchargement : (octets, total).
    """
    removed = clean_cache()
    if journal and removed:
        journal.emit(
            _L(
                f"{removed} plugin(s) en cache supprimé(s) avant la mise à jour",
                f"{removed} cached plugin(s) removed before the update",
            )
        )
    if _is_git_checkout():
        return _apply_git(journal, progress)
    return _apply_archive(journal, progress)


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

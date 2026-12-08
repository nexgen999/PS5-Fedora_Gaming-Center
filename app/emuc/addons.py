"""Packs d'addons (BIOS, packs de jeux, patchs) publiés dans la release `addons`."""

from __future__ import annotations

import shutil
from dataclasses import dataclass
from pathlib import Path

from . import installer, net, paths
from .i18n import _L

ARCHIVE_SUFFIXES = (".zip", ".tar.gz", ".tgz", ".tar.xz", ".txz", ".tar")


@dataclass(frozen=True)
class Pack:
    name: str
    url: str
    size: int
    digest: str = ""

    @property
    def stem(self) -> str:
        for suffix in ARCHIVE_SUFFIXES:
            if self.name.lower().endswith(suffix):
                return self.name[: -len(suffix)]
        return Path(self.name).stem


def list_packs() -> tuple[list[Pack], str]:
    """Packs de la release `addons` ; ([], message) si elle est vide ou absente."""
    try:
        data = net.fetch_json(paths.ADDONS_RELEASE_API)
    except net.NetError as exc:
        return [], str(exc)
    if not isinstance(data, dict):
        return [], _L("Release addons illisible.", "Unreadable addons release.")
    packs: list[Pack] = []
    for asset in data.get("assets") or []:
        if not isinstance(asset, dict) or not asset.get("name"):
            continue
        digest = str(asset.get("digest") or "")
        packs.append(
            Pack(
                name=str(asset["name"]),
                url=str(asset.get("browser_download_url") or ""),
                size=int(asset.get("size") or 0),
                digest=digest.split(":", 1)[1] if digest.startswith("sha256:") else "",
            )
        )
    return sorted(packs, key=lambda pack: pack.name.lower()), ""


def installed_path(pack: Pack) -> Path | None:
    """Dossier ou fichier déjà téléchargé pour ce pack."""
    for candidate in (paths.ADDONS_DIR / pack.stem, paths.ADDONS_DIR / pack.name):
        if candidate.exists():
            return candidate
    return None


def download(pack: Pack, journal=None, progress=None) -> tuple[bool, str]:
    """Télécharge (et extrait) un pack dans ~/.local/share/<slug>/addons."""
    paths.ensure_dirs()
    target = paths.ADDONS_DIR / pack.name
    try:
        net.download(
            pack.url,
            target,
            sha256=pack.digest or None,
            expected_size=pack.size or None,
            progress=progress,
        )
    except net.NetError as exc:
        return False, str(exc)

    if pack.name.lower().endswith(ARCHIVE_SUFFIXES):
        folder = paths.ADDONS_DIR / pack.stem
        try:
            if folder.exists():
                shutil.rmtree(folder)
            installer.extract_archive(target, folder)
        except (installer.InstallError, OSError) as exc:
            return False, str(exc)
        target.unlink(missing_ok=True)
        if journal:
            journal.emit(
                _L(f"Pack extrait dans {folder}", f"Pack extracted to {folder}"), "done"
            )
        return True, _L(f"{pack.stem} installé.", f"{pack.stem} installed.")

    if journal:
        journal.emit(_L(f"Pack téléchargé : {target}", f"Pack downloaded: {target}"), "done")
    return True, _L(f"{pack.name} téléchargé.", f"{pack.name} downloaded.")

"""Accès réseau : JSON, téléchargement avec reprise et vérification SHA-256."""

from __future__ import annotations

import hashlib
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable

from . import paths

USER_AGENT = f"EmuCenter/{paths.APP_VERSION} (Fedora; +{paths.REPO_URL})"
Progress = Callable[[int, int | None], None]


class NetError(RuntimeError):
    """Erreur réseau ou fichier invalide, message destiné à l'utilisateur."""


def fetch_json(url: str, timeout: int = 20) -> dict[str, Any] | None:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = response.read()
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise NetError(str(exc)) from exc
    try:
        data = json.loads(payload.decode("utf-8"))
    except ValueError as exc:
        raise NetError("Réponse JSON invalide") from exc
    return data if isinstance(data, dict) else None


def fetch_json_list(url: str, timeout: int = 20) -> list[Any]:
    """Comme ``fetch_json`` mais pour une réponse de type tableau."""
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"}
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = response.read()
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise NetError(str(exc)) from exc
    try:
        data = json.loads(payload.decode("utf-8"))
    except ValueError as exc:
        raise NetError("Réponse JSON invalide") from exc
    return data if isinstance(data, list) else []


def fetch_text(url: str, timeout: int = 20) -> str:
    """Télécharge un fichier texte brut (version.txt, CHANGELOG…)."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read().decode("utf-8", "replace")
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise NetError(str(exc)) from exc


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(
    url: str,
    destination: Path,
    *,
    sha256: str | None = None,
    expected_size: int | None = None,
    progress: Progress | None = None,
    resume: bool = True,
    timeout: int = 60,
) -> Path:
    """Télécharge ``url`` vers ``destination``, reprend un ``.part``, vérifie l'empreinte."""
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    part = destination.with_name(destination.name + ".part")

    headers = {"User-Agent": USER_AGENT}
    start = 0
    if resume and part.exists():
        start = part.stat().st_size
        if start:
            headers["Range"] = f"bytes={start}-"

    request = urllib.request.Request(url, headers=headers)
    downloaded = start
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status = getattr(response, "status", 200)
            if start and status != 206:
                start = 0
                downloaded = 0
                part.unlink(missing_ok=True)
            length = response.headers.get("Content-Length")
            total = int(length) + start if length and length.isdigit() else expected_size
            mode = "ab" if start else "wb"
            with part.open(mode) as handle:
                while True:
                    chunk = response.read(256 * 1024)
                    if not chunk:
                        break
                    handle.write(chunk)
                    downloaded += len(chunk)
                    if progress:
                        progress(downloaded, total)
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise NetError(f"Téléchargement impossible : {exc}") from exc

    size = part.stat().st_size
    if expected_size and size != expected_size:
        part.unlink(missing_ok=True)
        raise NetError(f"Taille incorrecte ({size} octets au lieu de {expected_size})")
    if sha256:
        actual = sha256_file(part)
        if actual.lower() != sha256.lower():
            part.unlink(missing_ok=True)
            raise NetError("Empreinte SHA-256 invalide — fichier supprimé")
    os.replace(part, destination)
    return destination


def quote_path(path: str) -> str:
    return "/".join(urllib.parse.quote(part) for part in path.split("/"))

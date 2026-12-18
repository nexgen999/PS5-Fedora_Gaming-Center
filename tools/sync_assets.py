#!/usr/bin/env python3
"""Emu Center — génération des plugins et synchronisation des assets.

Deux modes :

  --emit-plugins   sources.yml  ->  plugins/<catégorie>/<id>.json + plugins/index.json
                   (aucun réseau, aucun token)

  (défaut)         le mode ci-dessus, puis pour chaque entrée avec un `repo` :
                   - interroge la dernière release GitHub ;
                   - télécharge l'asset Linux correspondant à `asset_pattern` ;
                   - calcule taille + SHA-256 ;
                   - le republie dans NOS releases `latest` (tous les assets) et
                     `backup` (copie de secours, jamais supprimée) ;
                   - met à jour catalog/index.json.

  Le dépôt ne garde que trois releases : `latest`, `backup` et `addons`.
  Toute autre release est supprimée, et les assets qui ne sont plus au
  catalogue sont retirés de `latest` et `backup`. La release `addons`
  (packs BIOS/jeux fournis à la main) n'est jamais nettoyée.

Exemples :
  python tools/sync_assets.py --emit-plugins
  python tools/sync_assets.py --only rpcs3 --dry-run
  GITHUB_TOKEN=... python tools/sync_assets.py

Le script ne touche que : sources.yml (lecture), plugins/, catalog/ et un
dossier temporaire. Il ne modifie jamais app/, wiki/ ou web/.
"""

from __future__ import annotations

import argparse
import email.utils
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - message utilisible
    sys.exit("PyYAML manquant : pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SOURCES_FILE = ROOT / "sources.yml"
PLUGINS_DIR = ROOT / "plugins"
CATALOG_FILE = ROOT / "catalog" / "index.json"

DEFAULT_REPO = "nexgen999/PS5-Fedora_Gaming-Center"
KIND_DIRS = {
    "emulator": "emulators",
    "frontend": "frontends",
    "pcapp": "pcapps",
    "tool": "tools",
    "bios": "bios",
}
# Releases du miroir : tout dans `latest`, copie de secours dans `backup`,
# packs fournis par l'utilisateur dans `addons`.
LATEST_TAG = "latest"
BACKUP_TAG = "backup"
ADDONS_TAG = "addons"
# Schéma des noms d'assets : 2 = nom amont nettoyé, sans préfixe d'id inutile.
NAMING_SCHEME = 2
ALLOWED_RELEASES = (LATEST_TAG, BACKUP_TAG, ADDONS_TAG)
ADDONS_NOTES = (
    "Packs d'addons (BIOS, jeux, patchs) téléchargeables depuis Gaming Center.\n\n"
    "Déposez simplement vos archives .zip / .tar.gz ici : l'application les liste "
    "dans la section « Addons » et les extrait dans ~/.local/share/emu-center/addons."
)
MODES = {"appimage", "archive", "flatpak", "script", "rpm", "external"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
SKIP_SUFFIXES = (
    ".zsync", ".sha256", ".sha512", ".sha1", ".md5", ".sig", ".asc",
    ".blockmap", ".txt", ".json", ".yml", ".yaml",
)
GITHUB_API = "https://api.github.com"
USER_AGENT = "emu-center-sync/1.0"
# Releases « roulantes » : le tag ne change jamais, on versionne avec la date
# de mise à jour de l'asset.
ROLLING_TAGS = {"continuous", "latest", "nightly", "dev", "main"}


# ---------------------------------------------------------------------------
# Utilitaires
# ---------------------------------------------------------------------------
def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(message: str) -> None:
    print(message, flush=True)


def load_sources() -> tuple[dict, list[dict]]:
    if not SOURCES_FILE.is_file():
        sys.exit(f"sources.yml introuvable : {SOURCES_FILE}")
    with SOURCES_FILE.open(encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    defaults = data.get("defaults") or {}
    apps = data.get("apps") or []
    if not isinstance(apps, list):
        sys.exit("sources.yml : `apps` doit être une liste")

    seen: set[str] = set()
    for app in apps:
        if not isinstance(app, dict):
            sys.exit("sources.yml : chaque entrée de `apps` doit être un objet")
        for field in ("id", "name", "kind"):
            if not app.get(field):
                sys.exit(f"sources.yml : champ `{field}` manquant dans {app}")
        app_id = str(app["id"])
        if not ID_RE.match(app_id):
            sys.exit(f"sources.yml : id invalide « {app_id} » (a-z, 0-9, tirets)")
        if app_id in seen:
            sys.exit(f"sources.yml : id en double « {app_id} »")
        seen.add(app_id)
        kind = app["kind"]
        if kind not in KIND_DIRS:
            sys.exit(f"sources.yml : kind inconnu « {kind} » pour {app_id}")
        mode = app.get("mode", defaults.get("mode", "appimage"))
        if mode not in MODES:
            sys.exit(f"sources.yml : mode inconnu « {mode} » pour {app_id}")
        # Une entrée Flatpak seule (Flathub) n'a pas besoin de dépôt.
        flatpak_only = bool(app.get("flatpak_id")) and mode == "flatpak"
        if kind != "bios" and not (app.get("repo") or app.get("url")) and not flatpak_only:
            sys.exit(
                f"sources.yml : `repo`, `url` ou `flatpak_id` (mode flatpak) "
                f"obligatoire pour {app_id} (kind: {kind})"
            )
        if app.get("url") and not app.get("version") and not app.get("rolling"):
            sys.exit(f"sources.yml : `version` obligatoire avec `url` pour {app_id}")
        if app.get("flatpak_remote") and not app.get("flatpak_remote_url"):
            sys.exit(
                f"sources.yml : `flatpak_remote_url` obligatoire avec "
                f"`flatpak_remote` pour {app_id}"
            )
        if app.get("flatpak_remote_url") and not app.get("flatpak_remote"):
            sys.exit(
                f"sources.yml : `flatpak_remote` obligatoire avec "
                f"`flatpak_remote_url` pour {app_id}"
            )
        if kind == "bios" and app.get("repo"):
            log(f"⚠ {app_id} : kind=bios, le champ repo est ignoré")
            app["repo"] = None
    return defaults, apps


def plugin_payload(app: dict, defaults: dict) -> dict:
    """Construit le plugin JSON déterministe à partir d'une entrée sources.yml."""
    mode = app.get("mode", defaults.get("mode", "appimage"))
    extract = app.get("extract")
    dirs = app.get("dirs") or {}
    bios = app.get("bios")
    hooks = app.get("hooks") or {}
    exec_block: dict = {
        "flatpak_id": app.get("flatpak_id"),
        "command": app.get("command"),
    }
    # Dépôt Flatpak alternatif : clés émises seulement s'il est déclaré, pour
    # ne pas changer la version des autres plugins.
    if app.get("flatpak_remote"):
        exec_block["flatpak_remote"] = app.get("flatpak_remote")
        exec_block["flatpak_remote_url"] = app.get("flatpak_remote_url")
    payload = {
        "schema": 1,
        "id": app["id"],
        "kind": app["kind"],
        "name": app["name"],
        "publisher": app.get("publisher"),
        "description": app.get("description"),
        "description_en": app.get("description_en"),
        "category": app.get("category"),
        "systems": app.get("systems") or [],
        "homepage": app.get("homepage"),
        "repo": app.get("repo") or None,
        "license": app.get("license"),
        "icon": app.get("icon"),
        "mirror": bool(app.get("mirror", defaults.get("mirror", True))),
        "source": {
            "host": app.get("host") or "github.com",
            "url": app.get("url"),
            "version": app.get("version"),
        },
        "release": {
            "asset_pattern": app.get("asset_pattern"),
            "include_prerelease": bool(
                app.get("include_prerelease", defaults.get("include_prerelease", False))
            ),
        },
        "install": {
            "mode": mode,
            "binary_name": app.get("binary_name"),
            "desktop_entry": bool(
                app.get("desktop_entry", defaults.get("desktop_entry", True))
            ),
            "desktop_categories": app.get("desktop_categories") or "Game;",
            "launch_args": app.get("launch_args") or [],
            "extract": extract if isinstance(extract, dict) else None,
        },
        "exec": exec_block,
        "dirs": {
            "config": dirs.get("config"),
            "data": dirs.get("data"),
            "bios": dirs.get("bios"),
        },
        "bios": bios if isinstance(bios, dict) else None,
        "hooks": {
            "post_install": hooks.get("post_install"),
            "pre_uninstall": hooks.get("pre_uninstall"),
            "update": hooks.get("update"),
        },
        "requires": {
            "packages": app.get("packages") or [],
            "arch": app.get("arch") or ["x86_64"],
        },
    }
    links = app.get("links")
    if isinstance(links, list) and links:
        payload["links"] = [
            {
                "label": str(item.get("label") or item.get("url") or ""),
                "label_en": item.get("label_en") or None,
                "url": str(item.get("url") or ""),
            }
            for item in links
            if isinstance(item, dict) and item.get("url")
        ]
    canonical = json.dumps(
        payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")
    )
    payload["plugin_version"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12]
    return payload


def plugin_path(app_id: str, kind: str) -> Path:
    return PLUGINS_DIR / KIND_DIRS[kind] / f"{app_id}.json"


def emit_plugins(defaults: dict, apps: list[dict], dry_run: bool = False) -> list[dict]:
    """Écrit les plugins et plugins/index.json. Retourne l'index."""
    entries: list[dict] = []
    for app in apps:
        payload = plugin_payload(app, defaults)
        path = plugin_path(app["id"], app["kind"])
        text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
        relative = path.relative_to(ROOT).as_posix()
        if dry_run:
            log(f"  [dry-run] écrirait {relative} (plugin {payload['plugin_version']})")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        entries.append(
            {
                "id": app["id"],
                "kind": app["kind"],
                "path": relative,
                "plugin_version": payload["plugin_version"],
                "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
            }
        )

    # Supprime les plugins générés qui ne sont plus dans sources.yml.
    keep = {entry["path"] for entry in entries}
    if not dry_run:
        for kind_dir in KIND_DIRS.values():
            directory = PLUGINS_DIR / kind_dir
            if not directory.is_dir():
                continue
            for stale in directory.glob("*.json"):
                if stale.relative_to(ROOT).as_posix() not in keep:
                    log(f"  supprime {stale.relative_to(ROOT)} (retiré de sources.yml)")
                    stale.unlink()

    entries.sort(key=lambda entry: entry["id"])
    # Volontairement sans horodatage : l'index doit être déterministe pour que
    # la CI puisse vérifier que plugins/ correspond bien à sources.yml.
    index = {
        "schema": 1,
        "plugins": entries,
    }
    if dry_run:
        log(f"  [dry-run] écrirait plugins/index.json ({len(entries)} plugins)")
    else:
        PLUGINS_DIR.mkdir(parents=True, exist_ok=True)
        (PLUGINS_DIR / "index.json").write_text(
            json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    log(f"✔ {len(entries)} plugins générés")
    return entries


def load_catalog() -> dict:
    if CATALOG_FILE.is_file():
        try:
            data = json.loads(CATALOG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("entries"), dict):
                return data
        except json.JSONDecodeError:
            log("⚠ catalog/index.json illisible, réinitialisation")
    return {"schema": 1, "generated_at": None, "repo": DEFAULT_REPO, "entries": {}}


def save_catalog(catalog: dict) -> None:
    CATALOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    catalog["generated_at"] = now()
    catalog.setdefault("repo", DEFAULT_REPO)
    CATALOG_FILE.write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


# ---------------------------------------------------------------------------
# GitHub
# ---------------------------------------------------------------------------
def api_get(url: str, token: str | None) -> tuple[object, dict]:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response), dict(response.headers)


def fetch_release(repo: str, include_prerelease: bool, token: str | None) -> dict:
    if include_prerelease:
        releases, _ = api_get(
            f"{GITHUB_API}/repos/{repo}/releases?per_page=20", token
        )
        if not isinstance(releases, list) or not releases:
            raise RuntimeError(f"{repo} : aucune release publiée")
        for release in releases:
            if not release.get("draft") and release.get("assets"):
                return release
        return releases[0]
    release, _ = api_get(f"{GITHUB_API}/repos/{repo}/releases/latest", token)
    if not isinstance(release, dict):
        raise RuntimeError(f"{repo} : réponse inattendue de l'API GitHub")
    return release


def fetch_release_any(
    app: dict,
    include_prerelease: bool,
    token: str | None,
    pattern: str | None = None,
) -> dict:
    """Dernière release publiée, sur GitHub ou sur une instance Forgejo/Gitea."""
    host = str(app.get("host") or "github.com").strip()
    repo = str(app.get("repo") or "")
    if host == "github.com":
        return fetch_release(repo, include_prerelease, token)

    # Jamais de jeton GitHub vers un hôte tiers.
    releases, _ = api_get(f"https://{host}/api/v1/repos/{repo}/releases?limit=20", None)
    if not isinstance(releases, list) or not releases:
        raise RuntimeError(f"{repo} : aucune release publiée sur {host}")
    published = [release for release in releases if not release.get("draft")]
    if not include_prerelease:
        stable = [release for release in published if not release.get("prerelease")]
        published = stable or published
    # Une même instance publie plusieurs releases (Windows, Linux, macOS) :
    # on prend la plus récente qui contient un asset correspondant au motif.
    if pattern:
        for release in published:
            if pick_asset(release, pattern) is not None:
                return release
    # Les releases de CI n'ont souvent aucun asset : on garde la plus récente.
    for release in published:
        if release.get("assets"):
            return release
    return published[0] if published else releases[0]


def score_asset(name: str) -> int:
    lowered = name.lower()
    score = 0
    if any(token in lowered for token in ("x86_64", "x86-64", "x64", "amd64")):
        score += 20
    if "linux" in lowered:
        score += 8
    if "appimage" in lowered:
        score += 10
    if any(token in lowered for token in ("aarch64", "arm64", "armv7", "armhf")):
        score -= 40
    if any(token in lowered for token in ("windows", "win64", "macos", "darwin", "osx")):
        score -= 60
    if any(token in lowered for token in ("dbg", "debug")):
        score -= 50
    if any(token in lowered for token in ("source", "src", "symbols")):
        score -= 15
    return score


def pick_asset(release: dict, pattern: str | None) -> dict | None:
    candidates = [
        asset
        for asset in release.get("assets", [])
        if asset.get("name")
        and not asset["name"].lower().endswith(SKIP_SUFFIXES)
    ]
    if pattern:
        try:
            regex = re.compile(pattern)
        except re.error as error:
            raise RuntimeError(f"asset_pattern invalide « {pattern} » : {error}") from error
        candidates = [asset for asset in candidates if regex.search(asset["name"])]
    if not candidates:
        return None
    return max(candidates, key=lambda asset: score_asset(asset["name"]))


def http_last_modified(url: str) -> str:
    """Date de dernière modification d'un fichier direct (build nightly)."""
    request = urllib.request.Request(
        url, method="HEAD", headers={"User-Agent": USER_AGENT}
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return str(response.headers.get("Last-Modified") or "")
    except Exception:  # noqa: BLE001 - l'en-tête est facultatif
        return ""


def rolling_direct_tag(url: str) -> str:
    """Version datée d'un fichier direct qui change chaque jour."""
    parsed = None
    stamp = http_last_modified(url)
    if stamp:
        try:
            parsed = email.utils.parsedate_to_datetime(stamp)
        except (TypeError, ValueError):
            parsed = None
    day = (parsed or datetime.now(timezone.utc)).strftime("%Y-%m-%d")
    return f"nightly-{day}"


def download_asset(url: str, destination: Path, token: str | None) -> tuple[int, str]:
    """Télécharge et renvoie (taille, sha256) en un seul passage."""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/octet-stream"}
    if token and url.startswith(GITHUB_API):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    digest = hashlib.sha256()
    size = 0
    with urllib.request.urlopen(request, timeout=300) as response, destination.open(
        "wb"
    ) as handle:
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
            handle.write(chunk)
            size += len(chunk)
    return size, digest.hexdigest()


def gh_available() -> bool:
    return shutil.which("gh") is not None


def gh(*args: str, token: str | None) -> subprocess.CompletedProcess:
    environment = dict(os.environ)
    if token:
        environment["GH_TOKEN"] = token
        environment["GITHUB_TOKEN"] = token
    return subprocess.run(
        ["gh", *args], capture_output=True, text=True, env=environment, timeout=600
    )


def ensure_release(
    mirror_repo: str, tag: str, title: str, notes: str, token: str | None
) -> None:
    """Crée la release `tag` si elle n'existe pas encore."""
    if gh_available():
        view = gh("release", "view", tag, "--repo", mirror_repo, token=token)
        if view.returncode == 0:
            return
        created = gh(
            "release", "create", tag,
            "--repo", mirror_repo,
            "--title", title,
            "--notes", notes,
            token=token,
        )
        if created.returncode != 0:
            raise RuntimeError(
                created.stderr.strip() or f"création de la release {tag} impossible"
            )
        return

    if not token:
        raise RuntimeError("ni gh ni GITHUB_TOKEN : impossible de créer la release")
    try:
        api_get(f"{GITHUB_API}/repos/{mirror_repo}/releases/tags/{tag}", token)
        return
    except urllib.error.HTTPError as error:
        if error.code != 404:
            raise
    body = json.dumps({"tag_name": tag, "name": title, "body": notes}).encode("utf-8")
    request = urllib.request.Request(
        f"{GITHUB_API}/repos/{mirror_repo}/releases",
        data=body,
        method="POST",
        headers={
            "User-Agent": USER_AGENT,
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        json.load(response)


def rest_upload(
    repo: str,
    tag: str,
    file_path: Path,
    name: str,
    token: str | None,
) -> None:
    if not token:
        raise RuntimeError("GITHUB_TOKEN manquant pour l'upload")
    release, _ = api_get(f"{GITHUB_API}/repos/{repo}/releases/tags/{tag}", token)
    if not isinstance(release, dict) or "id" not in release:
        raise RuntimeError(f"release {tag} introuvable")
    for asset in release.get("assets") or []:
        if asset.get("name") == name:
            delete = urllib.request.Request(
                f"{GITHUB_API}/repos/{repo}/releases/assets/{asset['id']}",
                method="DELETE",
                headers={
                    "User-Agent": USER_AGENT,
                    "Authorization": f"Bearer {token}",
                    "Accept": "application/vnd.github+json",
                },
            )
            with urllib.request.urlopen(delete, timeout=60):
                pass
    payload = file_path.read_bytes()
    upload_url = (
        f"https://uploads.github.com/repos/{repo}/releases/{release['id']}/assets"
        f"?name={urllib.parse.quote(name)}"
    )
    request = urllib.request.Request(
        upload_url,
        data=payload,
        method="POST",
        headers={
            "User-Agent": USER_AGENT,
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/octet-stream",
            "Content-Length": str(len(payload)),
        },
    )
    with urllib.request.urlopen(request, timeout=900) as response:
        json.load(response)


def upload_to_release(
    repo: str,
    tag: str,
    title: str,
    notes: str,
    file_path: Path,
    token: str | None,
) -> None:
    """Envoie (ou remplace) un asset dans une release fixe."""
    ensure_release(repo, tag, title, notes, token)
    if gh_available():
        uploaded = gh(
            "release", "upload", tag, str(file_path),
            "--repo", repo,
            "--clobber",
            token=token,
        )
        if uploaded.returncode == 0:
            return
    rest_upload(repo, tag, file_path, file_path.name, token)


def api_delete(url: str, token: str | None) -> None:
    if not token:
        raise RuntimeError("GITHUB_TOKEN manquant")
    request = urllib.request.Request(
        url,
        method="DELETE",
        headers={
            "User-Agent": USER_AGENT,
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
        },
    )
    with urllib.request.urlopen(request, timeout=60):
        pass


def prune_assets(
    repo: str, tag: str, keep: set[str], token: str | None, dry_run: bool = False
) -> int:
    """Retire d'une release tout asset absent du catalogue."""
    try:
        release, _ = api_get(f"{GITHUB_API}/repos/{repo}/releases/tags/{tag}", token)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return 0
        raise
    removed = 0
    for asset in release.get("assets") or []:
        name = str(asset.get("name") or "")
        if not name or name in keep:
            continue
        if dry_run:
            log(f"  [dry-run] supprimerait {tag}/{name}")
        else:
            api_delete(
                f"{GITHUB_API}/repos/{repo}/releases/assets/{asset['id']}", token
            )
            log(f"  supprime {tag}/{name}")
        removed += 1
    return removed


def prune_releases(repo: str, token: str | None, dry_run: bool = False) -> int:
    """Supprime toutes les releases sauf `latest`, `backup` et `addons`."""
    releases, _ = api_get(f"{GITHUB_API}/repos/{repo}/releases?per_page=100", token)
    if not isinstance(releases, list):
        return 0
    removed = 0
    for release in releases:
        tag = str(release.get("tag_name") or "")
        if not tag or tag in ALLOWED_RELEASES:
            continue
        if dry_run:
            log(f"  [dry-run] supprimerait la release {tag}")
        else:
            api_delete(f"{GITHUB_API}/repos/{repo}/releases/{release['id']}", token)
            try:
                api_delete(
                    f"{GITHUB_API}/repos/{repo}/git/refs/tags/"
                    f"{urllib.parse.quote(tag)}",
                    token,
                )
            except urllib.error.HTTPError:
                pass
            log(f"  supprime la release {tag}")
        removed += 1
    return removed


def mirror_filename(original: str) -> str:
    """Nom d'asset propre : nom amont, espaces et caractères gênants remplacés."""
    name = re.sub(r"\s+", "-", original.strip())
    name = re.sub(r"[^A-Za-z0-9._+-]", "-", name)
    name = re.sub(r"-{2,}", "-", name)
    return name.strip(".-") or "asset"


def unique_mirror_name(app_id: str, name: str, catalog: dict) -> str:
    """Évite deux assets de même nom dans `latest` : préfixe par l'id au besoin."""
    for other_id, entry in catalog.get("entries", {}).items():
        if other_id == app_id:
            continue
        for asset in entry.get("assets") or []:
            if asset.get("mirror_file") == name:
                return f"{app_id}-{name}"
    return name


def mirror_url_for(mirror_repo: str, tag: str, filename: str) -> str:
    """URL de téléchargement d'un asset dans une release fixe du miroir."""
    return (
        f"https://github.com/{mirror_repo}/releases/download/"
        f"{tag}/{urllib.parse.quote(filename)}"
    )


def sync_app(
    app: dict,
    defaults: dict,
    catalog: dict,
    options: argparse.Namespace,
) -> tuple[str, str]:
    """Traite une application. Retourne (statut, message)."""
    app_id = app["id"]
    repo = app.get("repo")
    direct_url = str(app.get("url") or "").strip()
    if not repo and not direct_url:
        if app.get("flatpak_id"):
            return "skip", "Flatpak uniquement (aucun asset à mirrorer)"
        return "skip", "aucun dépôt (BIOS / externe)"

    existing = catalog["entries"].get(app_id)
    include_prerelease = bool(
        app.get("include_prerelease", defaults.get("include_prerelease", False))
    )
    release: dict = {}
    asset: dict | None = None

    if direct_url:
        # Téléchargement direct (pas d'API de releases), version manuelle ou
        # datée pour un build nightly qui change tous les jours.
        tag = str(app.get("version") or "").strip()
        if app.get("rolling"):
            tag = rolling_direct_tag(direct_url)
        if not tag:
            return "error", "`version` manquante pour un téléchargement direct"
        asset = {
            "name": Path(urllib.parse.urlparse(direct_url).path).name,
            "browser_download_url": direct_url,
            "size": int(app.get("size") or 0),
            "updated_at": None,
        }
    else:
        try:
            release = fetch_release_any(
                app, include_prerelease, options.token, app.get("asset_pattern")
            )
        except urllib.error.HTTPError as error:
            if error.code == 404:
                if existing:
                    # Le dépôt a disparu : on garde le dernier asset connu.
                    existing["frozen"] = True
                    existing["frozen_reason"] = "dépôt ou release indisponible"
                    save_catalog(catalog)
                    return "warn", "dépôt indisponible — dernier asset conservé"
                return "warn", "aucune release publiée pour ce dépôt"
            return "error", f"API de releases : {error}"
        except Exception as error:  # noqa: BLE001 - on isole chaque application
            return "error", f"API de releases : {error}"

        tag = str(release.get("tag_name") or "").strip()
        if not tag:
            return "error", "release sans tag"

        asset = pick_asset(release, app.get("asset_pattern"))
        if asset is None and app.get("url_regex"):
            # CI Forgejo : la release ne porte pas d'asset, mais son corps
            # contient les liens de téléchargement.
            match = re.search(str(app["url_regex"]), str(release.get("body") or ""))
            if match:
                url = match.group(0)
                asset = {
                    "name": Path(urllib.parse.urlparse(url).path).name,
                    "browser_download_url": url,
                    "size": 0,
                    "updated_at": release.get("published_at"),
                }
        if asset is None:
            return "warn", (
                f"aucun asset ne correspond à « {app.get('asset_pattern')} » ({tag}) "
                "— l'entrée reste dans la liste"
            )

    # Version affichée / comparée : le tag, sauf pour les releases roulantes.
    version = tag
    rolling = (
        bool(app.get("rolling"))
        or tag.lower() in ROLLING_TAGS
        or tag.startswith("build-")
    )
    if rolling:
        stamp = str(asset.get("updated_at") or release.get("published_at") or "")[:10]
        if stamp:
            version = f"{tag}-{stamp}"

    # Un catalogue encore pointé vers les anciennes releases `assets-*` est
    # repris une fois pour migrer les fichiers dans `latest`.
    # Un ancien schéma de nommage force aussi une republication.
    migration = bool(existing) and (
        existing.get("mirror_tag") != LATEST_TAG
        or existing.get("naming") != NAMING_SCHEME
    )
    if (
        existing
        and existing.get("version") == version
        and existing.get("assets")
        and not options.force
        and not migration
    ):
        return "skip", f"déjà à jour ({version})"

    declared_size = int(asset.get("size") or 0)
    if declared_size > options.max_size:
        return "warn", (
            f"asset trop volumineux ({declared_size} octets > {options.max_size}), "
            "non mirroré"
        )

    cleaned = unique_mirror_name(
        app_id, mirror_filename(str(asset["name"])), catalog
    )
    if options.dry_run:
        return "dry", f"{tag} → {cleaned} ({declared_size} octets)"

    with tempfile.TemporaryDirectory(prefix=f"emu-center-{app_id}-") as temporary:
        destination = Path(temporary) / cleaned
        try:
            size, digest = download_asset(
                asset["browser_download_url"], destination, options.token
            )
        except Exception as error:  # noqa: BLE001
            return "error", f"téléchargement : {error}"

        mirror_ok = False
        backup_ok = False
        mirror_url = None
        backup_url = None
        mirror_error = None

        if app.get("mirror", defaults.get("mirror", True)):
            try:
                upload_to_release(
                    options.repo,
                    LATEST_TAG,
                    "Derniers assets",
                    "Dernières versions de tous les logiciels suivis par Gaming Center.",
                    destination,
                    options.token,
                )
                mirror_ok = True
                mirror_url = mirror_url_for(options.repo, LATEST_TAG, destination.name)
            except Exception as error:  # noqa: BLE001
                mirror_error = str(error)
            try:
                upload_to_release(
                    options.repo,
                    BACKUP_TAG,
                    "Sauvegarde des derniers assets",
                    "Copie de secours conservée même si un dépôt upstream disparaît.",
                    destination,
                    options.token,
                )
                backup_ok = True
                backup_url = mirror_url_for(options.repo, BACKUP_TAG, destination.name)
            except Exception as error:  # noqa: BLE001
                if mirror_error is None:
                    mirror_error = f"backup : {error}"

    platform = defaults.get("platform", "linux-x86_64")
    catalog["entries"][app_id] = {
        "version": version,
        "naming": NAMING_SCHEME,
        "tag": tag,
        "published_at": release.get("published_at"),
        "notes_url": release.get("html_url") or app.get("homepage"),
        "mirror_tag": LATEST_TAG if mirror_ok else None,
        "backup_tag": BACKUP_TAG if backup_ok else None,
        "frozen": False,
        "assets": [
            {
                "platform": platform,
                "file": asset["name"],
                "mirror_file": destination.name,
                "size": size,
                "sha256": digest,
                "mirror_url": mirror_url,
                "backup_url": backup_url,
                "upstream_url": asset["browser_download_url"],
                "mirrored_at": now() if mirror_ok else None,
                "mirror_ok": mirror_ok,
            }
        ],
    }
    save_catalog(catalog)

    if mirror_error:
        return "error", f"{tag} : miroir impossible ({mirror_error}) — upstream seul"
    if mirror_ok:
        return "ok", f"{tag} → {asset['name']} ({size} octets) mirroré"
    return "ok", f"{tag} → {asset['name']} ({size} octets), miroir désactivé"


def write_summary(results: list[tuple[str, str, str]]) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return
    counts = {"ok": 0, "skip": 0, "dry": 0, "warn": 0, "error": 0}
    for status, _app_id, _message in results:
        counts[status] = counts.get(status, 0) + 1
    lines = [
        "## Sync assets Gaming Center",
        "",
        f"- ✅ mis à jour : **{counts['ok']}**",
        f"- ⏭ ignorés : **{counts['skip']}**",
        f"- 👀 dry-run : **{counts['dry']}**",
        f"- ⚠ sans asset : **{counts['warn']}**",
        f"- ❌ erreurs : **{counts['error']}**",
        "",
    ]
    for status, app_id, message in results:
        icon = {"ok": "✅", "skip": "⏭", "dry": "👀", "warn": "⚠", "error": "❌"}.get(
            status, "•"
        )
        lines.append(f"- {icon} `{app_id}` — {message}")
    with open(summary_path, "a", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


ICON_URL = "https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/{app_id}.png"
ICONS_DIR = PLUGINS_DIR / "icons"


def fetch_icons(apps: list[dict]) -> int:
    """Icônes Flathub des entrées Flatpak, écrites dans plugins/icons/<id>.png."""
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    downloaded = 0
    for app in apps:
        flatpak_id = str(app.get("flatpak_id") or "").strip()
        if not flatpak_id:
            continue
        target = ICONS_DIR / f"{app['id']}.png"
        if target.is_file():
            continue
        try:
            size, _digest = download_asset(ICON_URL.format(app_id=flatpak_id), target, None)
        except Exception:  # noqa: BLE001 - une icône manquante n'est pas bloquante
            target.unlink(missing_ok=True)
            continue
        if size:
            downloaded += 1
        else:
            target.unlink(missing_ok=True)
    if downloaded:
        log(f"✔ {downloaded} icônes Flathub téléchargées")
    return downloaded


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit-plugins", action="store_true",
                        help="génère seulement les plugins (aucun réseau)")
    parser.add_argument("--only", action="append", default=[], metavar="ID",
                        help="limite la synchro à un ou plusieurs ids")
    parser.add_argument("--dry-run", action="store_true",
                        help="n'écrit rien et ne publie rien")
    parser.add_argument("--force", action="store_true",
                        help="retraite même si la version est déjà connue")
    parser.add_argument("--max-size", type=int, default=2 * 1024 * 1024 * 1024,
                        help="taille maximale d'un asset mirroré (octets)")
    parser.add_argument("--token", default=os.environ.get("GITHUB_TOKEN") or None)
    parser.add_argument("--repo", default=DEFAULT_REPO,
                        help="dépôt qui héberge les miroirs")
    options = parser.parse_args()

    defaults, all_apps = load_sources()
    log(f"→ {len(all_apps)} entrées dans sources.yml")

    apps = all_apps
    if options.only:
        unknown = set(options.only) - {app["id"] for app in all_apps}
        if unknown:
            log(f"⚠ ids inconnus : {', '.join(sorted(unknown))}")
        apps = [app for app in all_apps if app["id"] in options.only]

    # L'index des plugins doit toujours refléter sources.yml en entier,
    # même avec --only : on génère donc toutes les entrées.
    emit_plugins(defaults, all_apps, dry_run=options.dry_run)

    if not options.dry_run:
        fetch_icons(all_apps)

    if options.emit_plugins:
        return 0

    catalog = load_catalog()
    results: list[tuple[str, str, str]] = []
    for app in apps:
        status, message = sync_app(app, defaults, catalog, options)
        icon = {"ok": "✅", "skip": "⏭", "dry": "👀", "warn": "⚠", "error": "❌"}[
            status
        ]
        log(f"{icon} {app['id']} — {message}")
        results.append((status, app["id"], message))

    if not options.dry_run:
        save_catalog(catalog)
        try:
            ensure_release(
                options.repo, ADDONS_TAG, "Addons", ADDONS_NOTES, options.token
            )
        except Exception as error:  # noqa: BLE001
            log(f"⚠ release addons : {error}")

        # Nettoyage : seuls les assets du catalogue restent dans latest/backup,
        # et le dépôt ne garde que les trois releases du miroir.
        keep = {
            str(asset["mirror_file"])
            for entry in catalog["entries"].values()
            for asset in entry.get("assets") or []
            if asset.get("mirror_file")
        }
        for tag in (LATEST_TAG, BACKUP_TAG):
            try:
                removed = prune_assets(
                    options.repo, tag, keep, options.token, dry_run=options.dry_run
                )
            except Exception as error:  # noqa: BLE001
                log(f"⚠ nettoyage {tag} : {error}")
                continue
            if removed:
                log(f"✔ {removed} ancien(s) asset(s) retiré(s) de {tag}")
        try:
            removed = prune_releases(
                options.repo, options.token, dry_run=options.dry_run
            )
        except Exception as error:  # noqa: BLE001
            log(f"⚠ nettoyage des releases : {error}")
        else:
            if removed:
                log(f"✔ {removed} release(s) en trop supprimée(s)")

    errors = sum(1 for status, _i, _m in results if status == "error")
    warnings = sum(1 for status, _i, _m in results if status == "warn")
    write_summary(results)
    log(
        f"— terminé : {len(results)} traités, {warnings} sans asset, "
        f"{errors} erreur(s) —"
    )
    # Succès partiel volontaire : un dépôt cassé ne doit pas bloquer les autres.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Emu Center — validation des plugins générés.

Vérifie, sans dépendance externe :

- la présence des champs requis et les valeurs autorisées ;
- l'unicité des identifiants et la correspondance dossier / kind ;
- l'absence de dépôt et d'URL de téléchargement pour les BIOS ;
- la cohérence de plugins/index.json (fichiers, versions, empreintes).

Sortie : code 0 si tout est valide, 1 sinon.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS_DIR = ROOT / "plugins"
INDEX_FILE = PLUGINS_DIR / "index.json"
SCHEMA_FILE = PLUGINS_DIR / "schema" / "plugin.schema.json"

KIND_DIRS = {
    "emulator": "emulators",
    "frontend": "frontends",
    "pcapp": "pcapps",
    "tool": "tools",
    "bios": "bios",
}
MODES = {"appimage", "archive", "flatpak", "script", "rpm", "external"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
HEX12_RE = re.compile(r"^[a-f0-9]{12}$")
URL_RE = re.compile(r"^[a-z]+://", re.IGNORECASE)

errors: list[str] = []
warnings: list[str] = []


def error(message: str) -> None:
    errors.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def check_plugin(path: Path, data: object) -> None:
    label = path.relative_to(ROOT).as_posix()
    if not isinstance(data, dict):
        error(f"{label} : le plugin doit être un objet JSON")
        return

    for field in ("schema", "id", "plugin_version", "kind", "name", "install"):
        if field not in data:
            error(f"{label} : champ requis manquant « {field} »")

    if data.get("schema") != 1:
        error(f"{label} : schema doit valoir 1")

    plugin_id = data.get("id")
    if not isinstance(plugin_id, str) or not ID_RE.match(plugin_id):
        error(f"{label} : id invalide « {plugin_id} »")
    elif path.stem != plugin_id:
        error(f"{label} : le nom de fichier doit être « {plugin_id}.json »")

    version = data.get("plugin_version")
    if not isinstance(version, str) or not HEX12_RE.match(version):
        error(f"{label} : plugin_version doit être 12 caractères hexadécimaux")

    kind = data.get("kind")
    if kind not in KIND_DIRS:
        error(f"{label} : kind inconnu « {kind} »")
    elif path.parent.name != KIND_DIRS[kind]:
        error(
            f"{label} : dossier incorrect pour kind={kind} "
            f"(attendu « {KIND_DIRS[kind]}/ »)"
        )

    install = data.get("install") or {}
    mode = install.get("mode")
    if mode not in MODES:
        error(f"{label} : install.mode invalide « {mode} »")
    if mode in {"appimage", "archive"} and not install.get("binary_name"):
        warn(f"{label} : install.binary_name vide pour mode={mode}")

    release = data.get("release") or {}
    pattern = release.get("asset_pattern")
    if mode in {"appimage", "archive", "rpm"} and not pattern:
        error(f"{label} : release.asset_pattern manquant pour mode={mode}")
    if isinstance(pattern, str):
        try:
            re.compile(pattern)
        except re.error as exc:
            error(f"{label} : asset_pattern invalide ({exc})")

    repo = data.get("repo")
    if kind == "bios":
        if repo:
            error(f"{label} : un BIOS ne doit pas avoir de dépôt (repo)")
        if mode != "external":
            error(f"{label} : un BIOS doit utiliser install.mode = external")
        if data.get("mirror") is not False:
            error(f"{label} : un BIOS doit avoir mirror: false")
        bios = data.get("bios") or {}
        for entry in bios.get("files") or []:
            value = str(entry.get("path") or "")
            if URL_RE.match(value):
                error(f"{label} : chemin de BIOS en forme d'URL interdit ({value})")
            if value.startswith(("http", "www.")):
                error(f"{label} : aucun lien de téléchargement de BIOS n'est autorisé")
    else:
        source = data.get("source") or {}
        direct_url = str(source.get("url") or "")
        # Téléchargement direct accepté quand l'upstream n'a pas de releases.
        install = data.get("install") or {}
        exec_block = data.get("exec") or {}
        flatpak_only = install.get("mode") == "flatpak" and bool(exec_block.get("flatpak_id"))
        if not repo and not direct_url and not flatpak_only:
            error(f"{label} : repo, source.url ou flatpak_id manquant pour kind={kind}")
        if repo and not re.match(r"^[\w.-]+/[\w.-]+$", str(repo)):
            error(f"{label} : repo doit être au format owner/name (« {repo} »)")
        if direct_url and not URL_RE.match(direct_url):
            error(f"{label} : source.url invalide (« {direct_url} »)")

    links = data.get("links")
    if links is not None:
        if not isinstance(links, list):
            error(f"{label} : links doit être une liste")
        else:
            for item in links:
                if not isinstance(item, dict):
                    error(f"{label} : chaque lien doit être un objet")
                    continue
                value = str(item.get("url") or "")
                if not URL_RE.match(value):
                    error(f"{label} : lien invalide « {value} »")
                if not str(item.get("label") or ""):
                    error(f"{label} : lien sans label « {value} »")

    dirs = data.get("dirs") or {}
    for key in ("config", "data", "bios"):
        value = dirs.get(key)
        if value is not None and not isinstance(value, str):
            error(f"{label} : dirs.{key} doit être une chaîne ou null")


def main() -> int:
    if not PLUGINS_DIR.is_dir():
        error("dossier plugins/ introuvable")
        return report()

    if not SCHEMA_FILE.is_file():
        warn("plugins/schema/plugin.schema.json introuvable")

    plugin_files = sorted(
        path for path in PLUGINS_DIR.glob("*/*.json")
        if path.parent.name in KIND_DIRS.values()
    )
    if not plugin_files:
        error("aucun plugin généré : lancez tools/sync_assets.py --emit-plugins")

    seen: dict[str, str] = {}
    digests: dict[str, str] = {}
    for path in plugin_files:
        try:
            raw = path.read_bytes()
            data = json.loads(raw.decode("utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            error(f"{path.relative_to(ROOT)} : JSON illisible ({exc})")
            continue
        check_plugin(path, data)
        plugin_id = str(data.get("id") or path.stem)
        if plugin_id in seen:
            error(f"id en double : {plugin_id} ({seen[plugin_id]} et {path.name})")
        seen[plugin_id] = path.name
        digests[path.relative_to(ROOT).as_posix()] = hashlib.sha256(raw).hexdigest()
        if data.get("plugin_version") != hashlib.sha256(
            json.dumps(
                {k: v for k, v in data.items() if k != "plugin_version"},
                sort_keys=True,
                ensure_ascii=False,
                separators=(",", ":"),
            ).encode("utf-8")
        ).hexdigest()[:12]:
            warn(f"{path.name} : plugin_version ne correspond pas au contenu")

    # --- Cohérence de plugins/index.json -------------------------------------
    if not INDEX_FILE.is_file():
        error("plugins/index.json introuvable (--emit-plugins requis)")
        return report()

    try:
        index = json.loads(INDEX_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        error(f"plugins/index.json illisible ({exc})")
        return report()

    if index.get("schema") != 1:
        error("plugins/index.json : schema doit valoir 1")
    entries = index.get("plugins")
    if not isinstance(entries, list) or not entries:
        error("plugins/index.json : liste `plugins` vide ou invalide")
        return report()

    indexed_paths: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            error("plugins/index.json : entrée invalide")
            continue
        path_text = entry.get("path")
        if not isinstance(path_text, str):
            error("plugins/index.json : `path` manquant")
            continue
        indexed_paths.add(path_text)
        if path_text not in digests:
            error(f"plugins/index.json référence un fichier absent : {path_text}")
            continue
        if entry.get("sha256") != digests[path_text]:
            error(f"plugins/index.json : empreinte périmée pour {path_text}")
        data = json.loads((ROOT / path_text).read_text(encoding="utf-8"))
        if entry.get("plugin_version") != data.get("plugin_version"):
            error(f"plugins/index.json : version périmée pour {path_text}")
        if entry.get("id") != data.get("id") or entry.get("kind") != data.get("kind"):
            error(f"plugins/index.json : id/kind incohérents pour {path_text}")

    for path_text in digests:
        if path_text not in indexed_paths:
            error(f"plugin non référencé dans plugins/index.json : {path_text}")

    return report()


def report() -> int:
    for message in warnings:
        print(f"⚠ {message}")
    for message in errors:
        print(f"✖ {message}")
    if errors:
        print(f"\n{len(errors)} erreur(s), {len(warnings)} avertissement(s)")
        return 1
    print(f"✔ plugins valides ({len(warnings)} avertissement(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())

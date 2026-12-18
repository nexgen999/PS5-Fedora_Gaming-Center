"""Chemins XDG, constantes et configuration d'Emu Center."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

APP_NAME = "PS5 Fedora - Gaming Center"
APP_SHORT = "Gaming Center"
APP_ID = "io.github.nexgen999.EmuCenter"
APP_SLUG = "emu-center"
REPO_SLUG = "nexgen999/PS5-Fedora_Gaming-Center"
BRANCH = "main"

APP_DIR = Path(__file__).resolve().parent.parent
REPO_DIR = APP_DIR.parent


def _read_version() -> str:
    try:
        return (APP_DIR / "version.txt").read_text(encoding="utf-8").strip() or "0.0.0"
    except OSError:
        return "0.0.0"


APP_VERSION = _read_version()


def changelog_file(english: bool = False) -> Path:
    """Notes de version : CHANGELOG.en.md en anglais, sinon CHANGELOG.md."""
    names = ("CHANGELOG.en.md", "CHANGELOG.md") if english else ("CHANGELOG.md",)
    for base in (APP_DIR, REPO_DIR):
        for name in names:
            candidate = base / name
            if candidate.is_file():
                return candidate
    return REPO_DIR / "CHANGELOG.md"


def _xdg(name: str, fallback: str) -> Path:
    value = os.environ.get(name, "").strip()
    return Path(value).expanduser() if value else Path(fallback).expanduser()


DATA_HOME = _xdg("XDG_DATA_HOME", "~/.local/share") / APP_SLUG
CONFIG_HOME = _xdg("XDG_CONFIG_HOME", "~/.config") / APP_SLUG
STATE_HOME = _xdg("XDG_STATE_HOME", "~/.local/state") / APP_SLUG

APPS_DIR = DATA_HOME / "apps"
PLUGINS_DIR = DATA_HOME / "plugins"
CACHE_DIR = DATA_HOME / "cache"
DOWNLOADS_DIR = CACHE_DIR / "downloads"
ADDONS_DIR = DATA_HOME / "addons"
LOG_DIR = STATE_HOME / "logs"
CONFIG_FILE = CONFIG_HOME / "config.json"
CATALOG_CACHE = CACHE_DIR / "catalog.json"
CATALOG_BACKUP = CACHE_DIR / "catalog-backup.json"

RAW_BASE = f"https://raw.githubusercontent.com/{REPO_SLUG}/{BRANCH}"
DEFAULT_CATALOG_URL = f"{RAW_BASE}/catalog/index.json"
DEFAULT_PLUGINS_URL = f"{RAW_BASE}/plugins/index.json"
RELEASES_API = f"https://api.github.com/repos/{REPO_SLUG}/releases/latest"
RELEASES_LIST_API = f"https://api.github.com/repos/{REPO_SLUG}/releases?per_page=50"
REPO_URL = f"https://github.com/{REPO_SLUG}"
SITE_URL = "https://nexgen999.github.io/PS5-Fedora_Gaming-Center/"
WIKI_URL = f"{SITE_URL}wiki/"

# Releases du miroir : tous les assets dans `latest`, copie de secours dans
# `backup`, packs fournis par l'utilisateur dans `addons`.
LATEST_TAG = "latest"
BACKUP_TAG = "backup"
ADDONS_TAG = "addons"
MIRROR_TAGS = (LATEST_TAG, BACKUP_TAG)
ADDONS_RELEASE_API = f"https://api.github.com/repos/{REPO_SLUG}/releases/tags/{ADDONS_TAG}"

DEFAULT_CONFIG: dict[str, Any] = {
    "language": "fr",
    "source": "mirror",
    "check_updates": True,
    "auto_update": True,
    # Apparence : "system" suit GNOME, puis light/dark et une couleur d'accent.
    "theme": "system",
    "accent": "system",
    "animations": True,
}


def ensure_dirs() -> None:
    """Crée l'arborescence XDG de l'application (idempotent)."""
    for path in (
        DATA_HOME,
        APPS_DIR,
        PLUGINS_DIR,
        CACHE_DIR,
        DOWNLOADS_DIR,
        ADDONS_DIR,
        CONFIG_HOME,
        LOG_DIR,
    ):
        path.mkdir(parents=True, exist_ok=True)


USER_VARS = (
    ("XDG_DATA_HOME", lambda: _xdg("XDG_DATA_HOME", "~/.local/share")),
    ("XDG_CONFIG_HOME", lambda: _xdg("XDG_CONFIG_HOME", "~/.config")),
    ("XDG_STATE_HOME", lambda: _xdg("XDG_STATE_HOME", "~/.local/state")),
    ("HOME", Path.home),
)


def expand(value: str | None) -> Path | None:
    """Développe ``~`` et les variables du compte courant d'un chemin de plugin.

    ``$HOME`` et ``$XDG_DATA_HOME`` sont résolus ici, même quand la variable
    n'est pas exportée : les chemins restent justes pour tout utilisateur.
    """
    if not value:
        return None
    text = str(value)
    for name, resolver in USER_VARS:
        pattern = re.compile(r"\$\{?" + name + r"\}?(?![A-Za-z0-9_])")
        text = pattern.sub(str(resolver()), text)
    return Path(os.path.expandvars(text)).expanduser()


def load_config() -> dict[str, Any]:
    config = dict(DEFAULT_CONFIG)
    try:
        data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return config
    if isinstance(data, dict):
        config.update({key: value for key, value in data.items() if key in DEFAULT_CONFIG})
    return config


def save_config(config: dict[str, Any]) -> None:
    ensure_dirs()
    CONFIG_FILE.write_text(
        json.dumps(config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def catalog_url() -> str:
    return os.environ.get("EMU_CENTER_CATALOG_URL") or DEFAULT_CATALOG_URL


def plugins_index_url() -> str:
    return os.environ.get("EMU_CENTER_PLUGINS_INDEX_URL") or DEFAULT_PLUGINS_URL


def baseline_plugins_dir() -> Path:
    """Plugins embarqués à l'installation, sinon ceux du dépôt (mode dev)."""
    bundled = APP_DIR / "bundled" / "plugins"
    return bundled if bundled.is_dir() else REPO_DIR / "plugins"


def baseline_catalog_file() -> Path:
    """Catalogue embarqué à l'installation, sinon celui du dépôt (mode dev)."""
    bundled = APP_DIR / "bundled" / "catalog" / "index.json"
    return bundled if bundled.is_file() else REPO_DIR / "catalog" / "index.json"


def installed_dir(plugin_id: str) -> Path:
    return APPS_DIR / plugin_id


def install_manifest(plugin_id: str) -> Path:
    return installed_dir(plugin_id) / "install.json"


def desktop_entry_path(plugin_id: str) -> Path:
    data_home = _xdg("XDG_DATA_HOME", "~/.local/share")
    return data_home / "applications" / f"{APP_SLUG}-{plugin_id}.desktop"


def user_icon_path(name: str) -> Path:
    """Icône utilisateur au format hicolor, visible dans le dock et le menu."""
    data_home = _xdg("XDG_DATA_HOME", "~/.local/share")
    return data_home / "icons" / "hicolor" / "256x256" / "apps" / f"{name}.png"

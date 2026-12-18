"""Catalogue des assets résolus par le workflow GitHub."""

from __future__ import annotations

import datetime as dt
import json
import os
from dataclasses import dataclass, field
from typing import Any

from . import net, paths

PLATFORM = "linux-x86_64"
# Le catalogue et les plugins sont actualisés toutes les 6 heures en fond.
REFRESH_INTERVAL = 6 * 60 * 60


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def version_of(generated_at: str | None) -> str:
    """Version lisible du catalogue, tirée de sa date UTC : ``2026.12.14-1849``."""
    if not generated_at:
        return ""
    try:
        parsed = dt.datetime.fromisoformat(str(generated_at).replace("Z", "+00:00"))
    except ValueError:
        return str(generated_at)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    return parsed.astimezone(dt.timezone.utc).strftime("%Y.%m.%d-%H%M")


@dataclass
class Catalog:
    entries: dict[str, dict[str, Any]] = field(default_factory=dict)
    generated_at: str | None = None
    origin: str = "absent"
    checked_at: str | None = None

    @property
    def catalog_version(self) -> str:
        """Version du catalogue lui-même (date de génération compacte)."""
        return version_of(self.generated_at)

    def entry(self, plugin_id: str) -> dict[str, Any]:
        return self.entries.get(plugin_id) or {}

    def version(self, plugin_id: str) -> str:
        return str(self.entry(plugin_id).get("version") or "")

    def assets(self, plugin_id: str) -> list[dict[str, Any]]:
        assets = self.entry(plugin_id).get("assets")
        return list(assets) if isinstance(assets, list) else []

    def asset(self, plugin_id: str, platform: str = PLATFORM) -> dict[str, Any] | None:
        assets = self.assets(plugin_id)
        if not assets:
            return None
        for asset in assets:
            if asset.get("platform") == platform:
                return asset
        return assets[0]


def _read(path, origin: str = "cache") -> Catalog | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict):
        return None
    entries = data.get("entries")
    return Catalog(
        entries=entries if isinstance(entries, dict) else {},
        generated_at=data.get("generated_at"),
        origin=origin,
        checked_at=data.get("checked_at"),
    )


def load() -> Catalog:
    """Catalogue en cache s'il est renseigné, sinon catalogue embarqué."""
    cached = _read(paths.CATALOG_CACHE, "cache")
    if cached and cached.entries:
        return cached
    bundled = _read(paths.baseline_catalog_file(), "bundled")
    if bundled:
        return bundled
    return Catalog()


def load_backup() -> Catalog | None:
    """Catalogue de secours : version précédente conservée lors d'une mise à jour."""
    backup = _read(paths.CATALOG_BACKUP, "backup")
    if backup and backup.entries:
        return backup
    return None


def _write_backup(new_generated_at: str | None) -> None:
    """Copie le catalogue en cache vers le catalogue de secours avant écrasement.

    La sauvegarde garde la version précédente. Si elle n'existe pas encore, le
    catalogue courant est copié même quand le dépôt n'a pas changé.
    """
    existing = _read(paths.CATALOG_CACHE, "cache")
    if not existing or not existing.entries:
        return
    same = existing.generated_at == new_generated_at
    if paths.CATALOG_BACKUP.is_file() and same:
        return
    try:
        paths.CATALOG_BACKUP.write_text(
            paths.CATALOG_CACHE.read_text(encoding="utf-8"), encoding="utf-8"
        )
    except OSError:
        pass


def refresh(journal=None) -> Catalog:
    """Récupère ``catalog/index.json`` depuis le dépôt et le met en cache."""
    try:
        data = net.fetch_json(paths.catalog_url())
    except net.NetError as exc:
        if journal:
            journal.emit(f"Catalogue distant inaccessible : {exc}", "warning")
        return load()
    if not data or not isinstance(data.get("entries"), dict):
        if journal:
            journal.emit("Catalogue distant vide ou invalide", "warning")
        return load()
    paths.ensure_dirs()
    generated_at = data.get("generated_at")
    _write_backup(generated_at)
    checked_at = utc_now()
    payload = {
        "schema": data.get("schema", 1),
        "generated_at": generated_at,
        "checked_at": checked_at,
        "repo": data.get("repo", paths.REPO_SLUG),
        "entries": data["entries"],
    }
    temporary = paths.CATALOG_CACHE.with_name(paths.CATALOG_CACHE.name + ".tmp")
    temporary.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    os.replace(temporary, paths.CATALOG_CACHE)
    if journal:
        version = version_of(generated_at)
        suffix = f" (version {version})" if version else ""
        journal.emit(
            f"Catalogue actualisé — {len(payload['entries'])} entrées{suffix}", "done"
        )
    return Catalog(
        entries=payload["entries"],
        generated_at=generated_at,
        origin="remote",
        checked_at=checked_at,
    )

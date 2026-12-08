"""Page d'une catégorie (émulateurs, front-ends, PC, utilitaires) en grille."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from ..i18n import T  # noqa: E402
from ..sections import EMULATOR_FAMILIES  # noqa: E402
from . import common, store  # noqa: E402


def family_of(plugin) -> str:
    """`playstation` et `sony` désignent la même famille, idem `xbox`."""
    category = plugin.category or "other"
    return {"playstation": "sony", "xbox": "microsoft"}.get(category, category)


def build(window, kind: str, title: str) -> Adw.NavigationPage:
    entries = [plugin for plugin in window.plugins.values() if plugin.kind == kind]
    entries.sort(
        key=lambda plugin: (common.category_label(plugin.category).lower(), plugin.name.lower())
    )

    filters: list[tuple[str, str]] | None = None
    match = None
    if kind == "emulator":
        present = {family_of(plugin) for plugin in entries}
        families = [family for family in EMULATOR_FAMILIES if family in present]
        if len(families) > 1:
            filters = [("all", T("store.all"))] + [
                (family, common.category_label(family)) for family in families
            ]
            match = lambda plugin, key: key == "all" or family_of(plugin) == key

    return store.grid_page(
        window,
        title,
        T("collection.count", count=len(entries)),
        entries,
        filters=filters,
        match=match,
    )

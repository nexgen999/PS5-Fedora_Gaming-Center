"""Page d'une catégorie (émulateurs, PC, utilitaires) en grille."""

from __future__ import annotations

import gi

gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from ..i18n import T  # noqa: E402
from ..sections import (
    EMULATOR_FAMILIES,
    PCAPP_GROUPS,
    PCAPP_OTHERS_KEY,
    pcapp_group,
)  # noqa: E402
from . import common, store  # noqa: E402

# La page Émulateurs réunit les émulateurs et leurs front-ends.
EMULATOR_KINDS = ("emulator", "frontend")
FRONTEND_FILTER = "frontend"

# Ordre des groupes de la page PC / Gaming.
PCAPP_ORDER = {key: index for index, (key, _label, _ids) in enumerate(PCAPP_GROUPS)}
PCAPP_ORDER[PCAPP_OTHERS_KEY] = len(PCAPP_ORDER)


def family_of(plugin) -> str:
    """`playstation` et `sony` désignent la même famille, idem `xbox`."""
    category = plugin.category or "other"
    return {"playstation": "sony", "xbox": "microsoft"}.get(category, category)


def build(window, kind: str, title: str) -> Adw.NavigationPage:
    kinds = EMULATOR_KINDS if kind == "emulator" else (kind,)
    entries = [plugin for plugin in window.plugins.values() if plugin.kind in kinds]
    entries.sort(
        key=lambda plugin: (common.category_label(plugin.category).lower(), plugin.name.lower())
    )

    if kind == "pcapp":
        return _pcapps(window, title, entries)

    filters: list[tuple[str, str]] | None = None
    match = None
    if kind == "emulator":
        present = {
            family_of(plugin) for plugin in entries if plugin.kind == "emulator"
        }
        families = [family for family in EMULATOR_FAMILIES if family in present]
        filters = [("all", T("store.all"))] + [
            (family, common.category_label(family)) for family in families
        ]
        if any(plugin.kind == "frontend" for plugin in entries):
            filters.append((FRONTEND_FILTER, T("section.frontends")))

        def match(plugin, key: str) -> bool:
            if key == "all":
                return True
            if key == FRONTEND_FILTER:
                return plugin.kind == "frontend"
            return plugin.kind == "emulator" and family_of(plugin) == key

    return store.grid_page(
        window,
        title,
        T("collection.count", count=len(entries)),
        entries,
        filters=filters,
        match=match,
    )


def _pcapps(window, title: str, entries: list) -> Adw.NavigationPage:
    """PC / Gaming : filtres par groupe (front-ends, launchers, proton, autres)."""
    labels = [
        ("all", T("store.all")),
        ("frontends", T("pcapps.frontends")),
        ("launchers", T("pcapps.launchers")),
        ("proton", T("pcapps.proton")),
        (PCAPP_OTHERS_KEY, T(PCAPP_OTHERS_KEY)),
    ]
    present = {pcapp_group(plugin.id) for plugin in entries}
    filters = [(key, label) for key, label in labels if key == "all" or key in present]

    entries.sort(
        key=lambda plugin: (
            PCAPP_ORDER.get(pcapp_group(plugin.id), len(PCAPP_ORDER)),
            plugin.name.lower(),
        )
    )

    def match(plugin, key: str) -> bool:
        return key == "all" or pcapp_group(plugin.id) == key

    return store.grid_page(
        window,
        title,
        T("collection.count", count=len(entries)),
        entries,
        filters=filters,
        match=match,
    )

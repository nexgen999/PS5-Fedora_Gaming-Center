"""Page d'une catégorie (émulateurs, front-ends, PC, utilitaires) en grille."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from ..i18n import T  # noqa: E402
from ..sections import (
    EMULATOR_FAMILIES,
    PCAPP_GROUPS,
    PCAPP_OTHERS_KEY,
    pcapp_group,
)  # noqa: E402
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

    if kind == "pcapp":
        return _pcapps(window, title, entries)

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


def _pcapps(window, title: str, entries: list) -> Adw.NavigationPage:
    """PC / Gaming en sous-groupes : front-ends, launchers, proton, autres."""
    groups: list[tuple[str, list]] = []
    known = {key for key, _label, _ids in PCAPP_GROUPS}
    for key, label_key, _ids in PCAPP_GROUPS:
        items = sorted(
            (plugin for plugin in entries if pcapp_group(plugin.id) == key),
            key=lambda plugin: plugin.name.lower(),
        )
        if items:
            groups.append((label_key, items))
    others = sorted(
        (plugin for plugin in entries if pcapp_group(plugin.id) not in known),
        key=lambda plugin: plugin.name.lower(),
    )
    if others:
        groups.append((PCAPP_OTHERS_KEY, others))

    body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    for label_key, items in groups:
        heading = Gtk.Label(label=T(label_key), xalign=0)
        heading.add_css_class("title-4")
        heading.set_margin_start(18)
        heading.set_margin_end(18)
        heading.set_margin_top(16)
        body.append(heading)
        body.append(common.flow_grid(window, items))

    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(body)
    return common.page(title, scroller, T("collection.count", count=len(entries)))

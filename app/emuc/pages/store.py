"""Découvrir : store visuel façon Bazaar, avec filtres par catégorie."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from ..i18n import T  # noqa: E402
from . import common  # noqa: E402

# Ordre d'affichage des catégories dans le store.
KIND_ORDER = {"emulator": 0, "frontend": 1, "pcapp": 2, "bios": 3, "tool": 4}
KIND_LABELS = {
    "emulator": "section.emulators",
    "frontend": "section.frontends",
    "pcapp": "section.pcapps",
    "bios": "section.bios",
    "tool": "section.tools",
}


def grid_page(
    window,
    title: str,
    subtitle: str,
    plugins: list,
    *,
    filters: list[tuple[str, str]] | None = None,
    match=None,
) -> Adw.NavigationPage:
    """Page défilante : filtres optionnels et grille de cartes."""
    matcher = match or (lambda plugin, key: key == "all" or plugin.kind == key)

    body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)

    flow = common.flow_grid(window, plugins)

    if filters and len(filters) > 1:
        chips = common.filter_chips(
            filters,
            lambda key: common.fill_flow(
                flow, window, [plugin for plugin in plugins if matcher(plugin, key)]
            ),
        )
        chips.set_margin_start(18)
        chips.set_margin_end(18)
        chips.set_margin_top(14)
        body.append(chips)

    body.append(flow)

    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(body)
    return common.page(title, scroller, subtitle)


def build(window) -> Adw.NavigationPage:
    entries = sorted(
        window.plugins.values(),
        key=lambda plugin: (KIND_ORDER.get(plugin.kind, 9), plugin.name.lower()),
    )
    present = {plugin.kind for plugin in entries}
    filters = [("all", T("store.all"))]
    filters += [
        (kind, T(label)) for kind, label in KIND_LABELS.items() if kind in present
    ]
    return grid_page(
        window,
        T("store.title"),
        T("store.subtitle", count=len(entries)),
        entries,
        filters=filters,
    )

"""Page en grille (cartes avec filtres), partagée par les catégories."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from ..i18n import T  # noqa: E402
from . import common  # noqa: E402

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

"""Page en grille (cartes avec filtres et recherche), partagée par les catégories."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def _matches(plugin, query: str) -> bool:
    """Le nom de l'application contient chaque mot de la recherche."""
    if not query:
        return True
    name = (plugin.name or "").lower()
    return all(word in name for word in query.split())


def grid_page(
    window,
    title: str,
    subtitle: str,
    plugins: list,
    *,
    filters: list[tuple[str, str]] | None = None,
    match=None,
) -> Adw.NavigationPage:
    """Page défilante : recherche, filtres optionnels et grille de cartes."""
    matcher = match or (lambda plugin, key: key == "all" or plugin.kind == key)
    state = {"filter": "all", "query": ""}

    body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)

    flow = common.flow_grid(window, [])

    def refresh() -> None:
        query = state["query"].strip().lower()
        selected = [
            plugin
            for plugin in plugins
            if matcher(plugin, state["filter"]) and _matches(plugin, query)
        ]
        empty = T("search.no_result", query=state["query"].strip()) if query else ""
        common.fill_flow(flow, window, selected, empty_text=empty)

    search = Gtk.SearchEntry(placeholder_text=T("search.apps"))
    search.set_width_chars(18)
    search.set_max_width_chars(24)
    search.set_valign(Gtk.Align.CENTER)
    search.connect(
        "search-changed",
        lambda entry: (state.update(query=entry.get_text()), refresh()),
    )

    if filters and len(filters) > 1:
        chips = common.filter_chips(
            filters,
            lambda key: (state.update(filter=key), refresh()),
        )
        chips.set_margin_start(18)
        chips.set_margin_end(18)
        chips.set_margin_top(14)
        body.append(chips)

    body.append(flow)
    refresh()

    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(body)
    return common.page(title, scroller, subtitle, end_widgets=[search])

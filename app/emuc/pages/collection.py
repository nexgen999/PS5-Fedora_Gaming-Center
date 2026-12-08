"""Page générique d'une catégorie (émulateurs, front-ends, utilitaires)."""

from __future__ import annotations

from collections import defaultdict

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from .. import installer  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402

CATEGORY_KEYS = {
    "playstation": "category.playstation",
    "nintendo": "category.nintendo",
    "sega": "category.sega",
    "xbox": "category.xbox",
    "arcade": "category.arcade",
    "multi": "category.multi",
    "frontend": "category.frontend",
    "outil": "category.outil",
    "bios": "category.bios",
}


def category_label(value: str) -> str:
    key = CATEGORY_KEYS.get(value)
    return T(key) if key else (value.capitalize() if value else T("category.other"))


def build(window, kind: str, title: str) -> Adw.NavigationPage:
    page = common.preferences_page()
    entries = sorted(
        (plugin for plugin in window.plugins.values() if plugin.kind == kind),
        key=lambda plugin: plugin.name.lower(),
    )

    if not entries:
        empty = common.group()
        empty.add(common.row(T("collection.empty"), T("collection.empty_sub"), "dialog-information-symbolic"))
        page.add(empty)
        return Adw.NavigationPage(child=page, title=title)

    grouped: dict[str, list] = defaultdict(list)
    for plugin in entries:
        grouped[plugin.category or "other"].append(plugin)

    for category in sorted(grouped, key=lambda item: category_label(item).lower()):
        group = common.group(category_label(category))
        for plugin in grouped[category]:
            group.add(_plugin_row(window, plugin))
        page.add(group)

    return Adw.NavigationPage(child=page, title=title)


def _plugin_row(window, plugin) -> Adw.ActionRow:
    installed = installer.is_installed(plugin.id)
    current = installer.installed_version(plugin.id)
    available = window.catalog.version(plugin.id)
    update = bool(installed and available and current != available)

    parts: list[str] = []
    if plugin.systems:
        parts.append(" · ".join(plugin.systems))
    if installed:
        parts.append(T("collection.installed_version", version=current or "?"))
    elif available:
        parts.append(T("collection.available_version", version=available))
    else:
        parts.append(T("collection.not_in_catalog"))

    action_row = common.row(plugin.name, " · ".join(parts), _icon(plugin))
    action_row.set_activatable(True)
    action_row.connect("activated", lambda *_: window.open_detail(plugin))
    action_row.add_suffix(common.status_label(installed, update))

    if installed:
        action_row.add_suffix(
            common.suffix_button(
                "media-playback-start-symbolic",
                T("action.launch"),
                lambda: window.launch_plugin(plugin),
            )
        )
    if update:
        action_row.add_suffix(
            common.suffix_button(
                "folder-download-symbolic",
                T("action.update"),
                lambda: window.quick_install(plugin),
                suggested=True,
            )
        )
    elif not installed and plugin.kind != "bios":
        action_row.add_suffix(
            common.suffix_button(
                "folder-download-symbolic",
                T("action.install"),
                lambda: window.quick_install(plugin),
                suggested=True,
            )
        )
    return action_row


def _icon(plugin) -> str:
    return {
        "emulator": "applications-games-symbolic",
        "frontend": "applications-multimedia-symbolic",
        "tool": "applications-utilities-symbolic",
        "bios": "drive-harddisk-symbolic",
    }.get(plugin.kind, "application-x-executable-symbolic")


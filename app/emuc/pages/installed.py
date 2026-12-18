"""Applications installées : lancer, mettre à jour, ouvrir les dossiers, désinstaller."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from .. import icons, installer, updater  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402

METHOD_LABELS = {
    "appimage": "detail.method.appimage",
    "archive": "detail.method.archive",
    "flatpak": "detail.method.flatpak",
    "rpm": "detail.method.rpm",
}


def _method_label(plugin) -> str:
    method = installer.method_of(plugin)
    if method == "flatpak" and not installer.read_manifest(plugin.id):
        return T("installed.flatpak_external")
    key = METHOD_LABELS.get(method)
    return T(key) if key else "—"


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()

    entries = sorted(
        (plugin for plugin in window.plugins.values() if installer.is_present(plugin)),
        key=lambda plugin: plugin.name.lower(),
    )
    pending = updater.pending_updates(window.plugins, window.catalog)

    if pending:
        updates = common.group(T("installed.updates"), T("installed.updates_sub", count=len(pending)))
        updates.add(
            common.row(
                T("action.update_all"),
                T("home.update_all_sub"),
                "software-update-available-symbolic",
                activatable=True,
                callback=lambda: window.update_all(pending),
            )
        )
        page.add(updates)

    group = common.group(
        T("installed.list"), T("installed.subtitle", count=len(entries))
    )
    if not entries:
        group.add(
            common.row(
                T("installed.empty"),
                T("installed.empty_sub"),
                "system-software-install-symbolic",
            )
        )
        page.add(group)
        return common.page(T("section.installed"), page)

    for plugin in entries:
        update = installer.needs_update(plugin, window.catalog)
        available = window.catalog.version(plugin.id)
        current = installer.installed_version(plugin.id) or (
            T("format.flatpak") if installer.method_of(plugin) == "flatpak" else ""
        )

        parts = [_method_label(plugin)]
        parts.append(current)
        if update and available:
            parts.append(T("installed.update_available", version=available))

        action_row = common.row(plugin.name, " · ".join(parts))
        action_row.add_prefix(icons.widget(plugin, 32))
        action_row.set_activatable(True)
        action_row.connect("activated", lambda *_args, plugin=plugin: window.open_detail(plugin))

        action_row.add_suffix(
            common.suffix_button(
                "media-playback-start-symbolic",
                T("action.launch"),
                lambda plugin=plugin: window.launch_plugin(plugin),
                suggested=True,
            )
        )
        if update:
            action_row.add_suffix(
                common.suffix_button(
                    "folder-download-symbolic",
                    T("action.update"),
                    lambda plugin=plugin: window.install_from(
                        plugin,
                        installer.method_of(plugin) or plugin.mode,
                        window.preferred_source(),
                    ),
                )
            )
        action_row.add_suffix(
            common.suffix_button(
                "folder-open-symbolic",
                T("action.open_folder"),
                lambda plugin=plugin: window.open_folder(plugin, "install"),
            )
        )
        bios_dir = plugin.dir_path("bios")
        if bios_dir is not None:
            action_row.add_suffix(
                common.suffix_button(
                    "drive-harddisk-symbolic",
                    T("installed.bios_folder"),
                    lambda plugin=plugin: window.open_folder(plugin, "bios"),
                )
            )
        action_row.add_suffix(
            common.suffix_button(
                "user-trash-symbolic",
                T("action.uninstall"),
                lambda plugin=plugin: common.confirm_uninstall(window, plugin),
                destructive=True,
            )
        )
        group.add(action_row)

    page.add(group)
    return common.page(T("section.installed"), page)

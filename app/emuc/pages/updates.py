"""Page Mises à jour : application et applications installées à mettre à jour."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from .. import icons, installer, paths, updater  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402

METHOD_KEYS = {
    "appimage": "detail.method.appimage",
    "archive": "detail.method.archive",
    "flatpak": "detail.method.flatpak",
    "rpm": "detail.method.rpm",
}


def _method_label(plugin) -> str:
    method = installer.method_of(plugin)
    key = METHOD_KEYS.get(method)
    return T(key) if key else ""


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()
    pending = updater.pending_updates(window.plugins, window.catalog)
    app_update = window.app_update
    progress = common.ProgressView()

    # --- Application Gaming Center -----------------------------------------
    app_group = common.group(T("updates.app"), T("updates.app_sub"))
    if app_update.available:
        app_row = common.row(
            T("updates.app_row", version=app_update.version),
            T("updates.app_row_sub", current=paths.APP_VERSION),
            "system-software-update-symbolic",
        )
        app_row.add_suffix(
            common.text_button(
                T("action.update"),
                lambda: _run_app_update(window, progress),
                suggested=True,
            )
        )
        app_group.add(app_row)
        if app_update.notes_url:
            app_group.add(
                common.row(
                    T("updates.notes"),
                    app_update.version,
                    "document-open-recent-symbolic",
                    activatable=True,
                    callback=lambda: common.open_url(app_update.notes_url),
                )
            )
        page.add(app_group)
        page.add(progress.group)
    else:
        app_group.add(
            common.row(
                T("updates.app_current", version=paths.APP_VERSION),
                T("updates.app_current_sub", version=paths.APP_VERSION),
                "emblem-ok-symbolic",
            )
        )
        page.add(app_group)

    # --- Applications installées -------------------------------------------
    apps_group = common.group(T("updates.apps"), T("updates.apps_sub", count=len(pending)))
    if pending:
        all_row = common.row(
            T("action.update_all"),
            T("updates.all_sub"),
            "software-update-available-symbolic",
        )
        all_row.add_suffix(
            common.text_button(
                T("action.update_all"),
                lambda: window.update_all(pending),
                suggested=True,
            )
        )
        apps_group.add(all_row)
        for plugin, current, available in pending:
            parts = [T("home.update_from_to", current=current, available=available)]
            method = _method_label(plugin)
            if method:
                parts.append(method)
            action_row = common.row(plugin.name, " · ".join(parts))
            action_row.add_prefix(icons.widget(plugin, 32))
            action_row.set_activatable(True)
            action_row.connect(
                "activated", lambda *_args, plugin=plugin: window.open_detail(plugin)
            )
            action_row.add_suffix(
                common.suffix_button(
                    "folder-download-symbolic",
                    T("action.update"),
                    lambda plugin=plugin: window.install_from(
                        plugin,
                        installer.method_of(plugin) or plugin.mode,
                        window.preferred_source(),
                    ),
                    suggested=True,
                )
            )
            apps_group.add(action_row)
    else:
        apps_group.add(
            common.row(
                T("updates.apps_empty"),
                T("updates.apps_empty_sub"),
                "emblem-ok-symbolic",
            )
        )
    page.add(apps_group)

    return common.page(T("section.updates"), page)


def _run_app_update(window, progress) -> None:
    progress.start(T("manager.update_app"))
    window.update_app(progress=progress)

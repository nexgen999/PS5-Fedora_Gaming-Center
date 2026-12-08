"""Page Manager : mise à jour de l'application, catalogue, réglages."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import i18n, paths, updater  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()

    app_group = common.group(T("manager.app"), T("manager.app_sub"))
    app_group.add(common.row(T("manager.version"), paths.APP_VERSION, "system-software-update-symbolic"))

    update = window.app_update
    status_row = common.row(
        T("manager.available"),
        T("manager.update_found", version=update.version)
        if update and update.available
        else T("manager.up_to_date"),
        "software-update-available-symbolic",
    )
    app_group.add(status_row)

    check_row = common.row(T("manager.check"), T("manager.check_sub"), "view-refresh-symbolic")
    check_row.add_suffix(
        common.text_button(T("action.check"), window.check_app_update, suggested=True)
    )
    app_group.add(check_row)

    update_row = common.row(T("manager.update_app"), T("manager.update_app_sub"), "folder-download-symbolic")
    update_row.add_suffix(
        common.text_button(T("action.update"), window.update_app, suggested=True)
    )
    app_group.add(update_row)

    uninstall_row = common.row(
        T("manager.uninstall_app"), T("manager.uninstall_app_sub"), "user-trash-symbolic"
    )
    uninstall_row.add_suffix(
        common.suffix_button(
            "user-trash-symbolic",
            T("action.uninstall"),
            lambda: window.confirm_uninstall_self(),
            destructive=True,
        )
    )
    app_group.add(uninstall_row)
    page.add(app_group)

    catalog_group = common.group(T("manager.catalog"), T("manager.catalog_sub"))
    catalog_group.add(
        common.row(
            T("manager.catalog_date"),
            common.human_date(window.catalog.generated_at),
            "view-refresh-symbolic",
        )
    )
    refresh_row = common.row(T("manager.refresh_catalog"), T("manager.refresh_catalog_sub"), "view-refresh-symbolic")
    refresh_row.add_suffix(common.text_button(T("action.refresh"), window.refresh_catalog))
    catalog_group.add(refresh_row)

    plugins_row = common.row(T("manager.refresh_plugins"), T("manager.refresh_plugins_sub"), "application-x-addon-symbolic")
    plugins_row.add_suffix(common.text_button(T("action.refresh"), window.refresh_plugins))
    catalog_group.add(plugins_row)
    page.add(catalog_group)

    settings = common.group(T("manager.settings"))
    source = window.config.get("source", "mirror")
    source_row = common.row(T("manager.source"), T("manager.source_sub"))
    source_row.add_suffix(
        common.dropdown(
            [T("detail.source.mirror"), T("detail.source.upstream")],
            0 if source != "upstream" else 1,
            lambda index: window.set_config("source", "upstream" if index == 1 else "mirror"),
        )
    )
    settings.add(source_row)

    languages = i18n.available_languages()
    codes = list(languages)
    current_index = codes.index(window.config.get("language", "fr")) if window.config.get("language") in codes else 0
    language_row = common.row(T("manager.language"), T("manager.language_sub"))
    language_row.add_suffix(
        common.dropdown(
            [languages[code] for code in codes],
            current_index,
            lambda index: window.set_language(codes[index]),
        )
    )
    settings.add(language_row)

    auto_row = common.row(T("manager.auto_check"), T("manager.auto_check_sub"))
    auto_switch = Gtk.Switch(active=bool(window.config.get("check_updates", True)), valign=Gtk.Align.CENTER)
    auto_switch.connect(
        "notify::active",
        lambda switch, _param: window.set_config("check_updates", bool(switch.get_active())),
    )
    auto_row.add_suffix(auto_switch)
    settings.add(auto_row)
    page.add(settings)

    pending = updater.pending_updates(window.plugins, window.catalog)
    pending_group = common.group(T("manager.pending"))
    if pending:
        for plugin, current, available in pending:
            pending_row = common.row(
                plugin.name,
                T("home.update_from_to", current=current, available=available),
                "software-update-available-symbolic",
            )
            pending_row.add_suffix(
                common.suffix_button(
                    "folder-download-symbolic",
                    T("action.update"),
                    lambda plugin=plugin: window.quick_install(plugin),
                    suggested=True,
                )
            )
            pending_group.add(pending_row)
        pending_group.add(
            common.row(
                T("action.update_all"),
                T("home.update_all_sub"),
                "software-update-available-symbolic",
                activatable=True,
                callback=lambda: window.update_all(pending),
            )
        )
    else:
        pending_group.add(common.row(T("manager.pending_none"), T("manager.pending_none_sub"), "emblem-ok-symbolic"))
    page.add(pending_group)

    return Adw.NavigationPage(child=page, title=T("section.manager"))


"""Page d'accueil : état global et accès rapides."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import installer, paths, updater  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()

    installed = sum(1 for plugin in window.plugins.values() if installer.is_installed(plugin.id))
    pending = updater.pending_updates(window.plugins, window.catalog)

    state = common.group(T("home.status"))
    state.add(common.row(T("home.installed"), T("home.installed_sub", count=installed), "system-software-install-symbolic"))
    state.add(
        common.row(
            T("home.updates"),
            T("home.updates_sub", count=len(pending)) if pending else T("manager.pending_none"),
            "software-update-available-symbolic",
        )
    )
    state.add(
        common.row(
            T("home.catalog"),
            T("home.catalog_sub", date=common.human_date(window.catalog.generated_at)),
            "view-refresh-symbolic",
        )
    )
    page.add(state)

    if pending:
        updates = common.group(T("manager.pending"))
        for plugin, current, available in pending:
            action = common.row(
                plugin.name,
                T("home.update_from_to", current=current, available=available),
                "software-update-available-symbolic",
            )
            action.add_suffix(
                common.suffix_button(
                    "folder-download-symbolic",
                    T("action.update"),
                    lambda plugin=plugin: window.quick_install(plugin),
                    suggested=True,
                )
            )
            updates.add(action)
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

    quick = common.group(T("home.quick"))
    quick.add(
        common.row(
            T("home.quick_manager"),
            T("home.quick_manager_sub"),
            "system-software-update-symbolic",
            activatable=True,
            callback=lambda: window.select_section("manager"),
        )
    )
    quick.add(
        common.row(
            T("home.quick_wiki"),
            paths.WIKI_URL,
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.WIKI_URL),
        )
    )
    quick.add(
        common.row(
            T("home.quick_repo"),
            paths.REPO_URL,
            "text-x-generic-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.REPO_URL),
        )
    )
    page.add(quick)

    if installed == 0:
        warning = common.group()
        warning.add(
            common.row(
                T("home.welcome_title"),
                T("home.welcome_sub"),
                "dialog-information-symbolic",
            )
        )
        page.add(warning)

    return Adw.NavigationPage(child=page, title=T("section.home"))

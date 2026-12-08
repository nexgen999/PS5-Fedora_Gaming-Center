"""Accueil : l'identité de l'application et sa gestion (mise à jour, langue…)."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import i18n, installer, paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def build(window) -> Adw.NavigationPage:
    body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
    body.append(_hero(window))
    for group in (
        _application_group(window),
        _changelog_group(window),
        _settings_group(window),
        _data_group(window),
        _links_group(window),
    ):
        group.set_margin_start(18)
        group.set_margin_end(18)
        body.append(group)
    body.set_margin_bottom(24)

    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(body)
    return common.page(T("section.home"), scroller)


def _hero(window) -> Gtk.Widget:
    """Grande icône, nom de l'application et version, centrés."""
    inner = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    inner.set_halign(Gtk.Align.CENTER)
    inner.set_hexpand(True)

    icon_file = paths.APP_DIR / "icons" / "128" / "emu-center.png"
    if icon_file.is_file():
        image = Gtk.Image.new_from_file(str(icon_file))
        image.set_pixel_size(112)
        inner.append(image)

    title = Gtk.Label(label=paths.APP_NAME)
    title.add_css_class("title-1")
    title.set_justify(Gtk.Justification.CENTER)
    inner.append(title)

    subtitle = Gtk.Label(label=T("home.hero_sub", version=paths.APP_VERSION))
    subtitle.add_css_class("dim-label")
    subtitle.set_justify(Gtk.Justification.CENTER)
    inner.append(subtitle)

    installed = sum(
        1 for plugin in window.plugins.values() if installer.is_present(plugin)
    )
    if installed:
        count = Gtk.Label(label=T("home.hero_installed", count=installed))
        count.add_css_class("caption")
        count.add_css_class("dim-label")
        inner.append(count)

    wrapper = Gtk.Box()
    wrapper.set_halign(Gtk.Align.FILL)
    wrapper.set_margin_start(18)
    wrapper.set_margin_end(18)
    wrapper.set_margin_top(26)
    wrapper.set_margin_bottom(8)
    wrapper.append(inner)
    return wrapper


def _application_group(window) -> Adw.PreferencesGroup:
    group = common.group(T("home.app"), T("home.app_sub"))
    group.add(
        common.row(T("manager.version"), paths.APP_VERSION, "system-software-update-symbolic")
    )

    update = window.app_update
    group.add(
        common.row(
            T("manager.available"),
            T("manager.update_found", version=update.version)
            if update and update.available
            else T("manager.up_to_date"),
            "software-update-available-symbolic",
        )
    )

    check_row = common.row(T("manager.check"), T("manager.check_sub"), "view-refresh-symbolic")
    check_row.add_suffix(
        common.text_button(T("action.check"), window.check_app_update, suggested=True)
    )
    group.add(check_row)

    update_row = common.row(
        T("manager.update_app"), T("manager.update_app_sub"), "folder-download-symbolic"
    )
    update_row.add_suffix(common.text_button(T("action.update"), window.update_app))
    group.add(update_row)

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
    group.add(uninstall_row)
    return group


def _changelog_group(window) -> Adw.PreferencesGroup:
    group = common.group(T("home.changelog"), T("home.changelog_sub"))
    group.add(
        common.row(
            T("home.changelog_title"),
            T("home.changelog_row_sub", version=paths.APP_VERSION),
            "document-open-recent-symbolic",
            activatable=True,
            callback=lambda: window.open_changelog(),
        )
    )
    return group


def _settings_group(window) -> Adw.PreferencesGroup:
    group = common.group(T("home.settings"))

    languages = i18n.available_languages()
    codes = list(languages)
    current = window.config.get("language", "fr")
    language_row = common.row(T("manager.language"), T("manager.language_sub"))
    language_row.add_suffix(
        common.dropdown(
            [languages[code] for code in codes],
            codes.index(current) if current in codes else 0,
            lambda index: window.set_language(codes[index]),
        )
    )
    group.add(language_row)

    auto_row = common.row(T("manager.auto_check"), T("manager.auto_check_sub"))
    auto_switch = Gtk.Switch(
        active=bool(window.config.get("check_updates", True)), valign=Gtk.Align.CENTER
    )
    auto_switch.connect(
        "notify::active",
        lambda switch, _param: window.set_config("check_updates", bool(switch.get_active())),
    )
    auto_row.add_suffix(auto_switch)
    group.add(auto_row)

    update_row = common.row(T("manager.auto_update"), T("manager.auto_update_sub"))
    update_switch = Gtk.Switch(
        active=bool(window.config.get("auto_update", True)), valign=Gtk.Align.CENTER
    )
    update_switch.connect(
        "notify::active",
        lambda switch, _param: window.set_config("auto_update", bool(switch.get_active())),
    )
    update_row.add_suffix(update_switch)
    group.add(update_row)
    return group


def _data_group(window) -> Adw.PreferencesGroup:
    group = common.group(T("manager.catalog"), T("manager.catalog_sub"))
    group.add(
        common.row(
            T("manager.catalog_date"),
            common.human_date(window.catalog.generated_at),
            "view-refresh-symbolic",
        )
    )

    refresh_row = common.row(
        T("manager.refresh_catalog"), T("manager.refresh_catalog_sub"), "view-refresh-symbolic"
    )
    refresh_row.add_suffix(common.text_button(T("action.refresh"), window.refresh_catalog))
    group.add(refresh_row)

    plugins_row = common.row(
        T("manager.refresh_plugins"), T("manager.refresh_plugins_sub"), "application-x-addon-symbolic"
    )
    plugins_row.add_suffix(common.text_button(T("action.refresh"), window.refresh_plugins))
    group.add(plugins_row)
    return group


def _links_group(window) -> Adw.PreferencesGroup:
    group = common.group(T("home.links"))
    group.add(
        common.row(
            T("home.quick_wiki"),
            paths.WIKI_URL,
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.WIKI_URL),
        )
    )
    group.add(
        common.row(
            T("home.quick_repo"),
            paths.REPO_URL,
            "text-x-generic-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.REPO_URL),
        )
    )
    group.add(
        common.row(
            T("section.journal"),
            T("journal.subtitle"),
            "utilities-terminal-symbolic",
            activatable=True,
            callback=lambda: window.select_section("journal"),
        )
    )
    return group

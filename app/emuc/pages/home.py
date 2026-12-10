"""Accueil : identité de l'application, mises à jour et réglages en onglets.

Trois onglets remplacent l'ancienne page unique : « Informations »,
« Mises à jour » et « Réglages ». Le bandeau du haut garde le logo et le nom.
"""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import i18n, installer, paths  # noqa: E402
from ..i18n import T  # noqa: E402
from ..theme import ACCENT_ORDER  # noqa: E402
from . import common  # noqa: E402

THEME_MODES = ("system", "light", "dark")


def build(window) -> Adw.NavigationPage:
    stack = Adw.ViewStack()
    pages = (
        ("info", "home.tab.info", "dialog-information-symbolic", _information(window)),
        ("updates", "home.tab.updates", "software-update-available-symbolic", _updates(window)),
        ("settings", "home.tab.settings", "emblem-system-symbolic", _settings(window)),
    )
    for name, label_key, icon, content in pages:
        page = stack.add_titled(_scroll(content), name, T(label_key))
        try:
            page.set_icon_name(icon)
        except AttributeError:  # Libadwaita < 1.2
            pass

    switcher = Adw.ViewSwitcher(stack=stack)
    switcher.set_policy(Adw.ViewSwitcherPolicy.WIDE)
    switcher.set_halign(Gtk.Align.CENTER)
    bar = Gtk.Box(halign=Gtk.Align.CENTER)
    bar.set_margin_bottom(10)
    bar.append(switcher)

    # Bandeau et onglets dans une colonne étroite, comme les fiches.
    top = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
    top.append(_hero(window))
    top.append(bar)

    outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
    outer.append(_clamp(top))
    outer.append(stack)
    return common.page(T("section.home"), outer)


def _clamp(content: Gtk.Widget) -> Adw.Clamp:
    """Colonne centrée : même largeur de lecture que les pages d'application."""
    clamp = Adw.Clamp(maximum_size=820, tightening_threshold=600)
    clamp.set_child(content)
    return clamp


# ---------------------------------------------------------------------- bandeau


def _hero(window) -> Gtk.Widget:
    """Logo, nom et version sur une seule ligne, avec l'état des installations."""
    box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=14)
    box.set_margin_start(18)
    box.set_margin_end(18)
    box.set_margin_top(12)

    icon_file = paths.APP_DIR / "icons" / "128" / "emu-center.png"
    if icon_file.is_file():
        image = Gtk.Image.new_from_file(str(icon_file))
        image.set_pixel_size(56)
        image.set_valign(Gtk.Align.CENTER)
        box.append(image)

    text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
    text.set_valign(Gtk.Align.CENTER)
    title = Gtk.Label(label=paths.APP_NAME, xalign=0)
    title.add_css_class("emu-hero-title")
    text.append(title)
    subtitle = Gtk.Label(
        label=T("home.hero_sub", version=paths.APP_VERSION), xalign=0, wrap=True
    )
    subtitle.add_css_class("caption")
    subtitle.add_css_class("dim-label")
    text.append(subtitle)
    box.append(text)

    installed = sum(
        1 for plugin in window.plugins.values() if installer.is_present(plugin)
    )
    pills = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    pills.set_valign(Gtk.Align.CENTER)
    pills.append(
        common.pill(
            T("home.hero_installed", count=installed),
            "installed" if installed else "muted",
        )
    )
    update = window.app_update
    if update and update.available:
        pills.append(common.pill(T("state.update"), "update"))
    box.append(pills)
    return box


# ------------------------------------------------------------------ conteneurs


def _scroll(content: Gtk.Widget) -> Gtk.Widget:
    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(_clamp(content))
    return scroller


def _column() -> Gtk.Box:
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
    box.set_margin_top(6)
    box.set_margin_bottom(24)
    return box


def _add(box: Gtk.Box, group: Adw.PreferencesGroup) -> None:
    group.set_margin_start(18)
    group.set_margin_end(18)
    box.append(group)


def _index(codes: tuple[str, ...], value: str) -> int:
    return codes.index(value) if value in codes else 0


# ----------------------------------------------------------------- informations


def _information(window) -> Gtk.Widget:
    box = _column()

    about = common.group(T("home.app"), T("home.app_sub"))
    about.add(
        common.row(T("manager.version"), paths.APP_VERSION, "system-software-update-symbolic")
    )
    update = window.app_update
    about.add(
        common.row(
            T("manager.available"),
            T("manager.update_found", version=update.version)
            if update and update.available
            else T("manager.up_to_date"),
            "software-update-available-symbolic",
        )
    )
    about.add(
        common.row(
            T("home.changelog_title"),
            T("home.changelog_row_sub", version=paths.APP_VERSION),
            "document-open-recent-symbolic",
            activatable=True,
            callback=lambda: window.open_changelog(),
        )
    )
    _add(box, about)

    links = common.group(T("home.links"))
    links.add(
        common.row(
            T("home.quick_wiki"),
            paths.WIKI_URL,
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.WIKI_URL),
        )
    )
    links.add(
        common.row(
            T("home.quick_repo"),
            paths.REPO_URL,
            "text-x-generic-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.REPO_URL),
        )
    )
    links.add(
        common.row(
            T("section.journal"),
            T("journal.subtitle"),
            "utilities-terminal-symbolic",
            activatable=True,
            callback=lambda: window.open_journal(),
        )
    )
    _add(box, links)

    maintenance = common.group(T("home.maintenance"), T("home.maintenance_sub"))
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
    maintenance.add(uninstall_row)
    _add(box, maintenance)
    return box


# --------------------------------------------------------------------- mises à jour


def _updates(window) -> Gtk.Widget:
    box = _column()
    progress = common.ProgressView()

    app_group = common.group(T("home.updates"), T("home.updates_app_sub"))
    app_group.add(
        common.row(T("manager.version"), paths.APP_VERSION, "system-software-update-symbolic")
    )
    update = window.app_update
    app_group.add(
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
    app_group.add(check_row)

    update_row = common.row(
        T("manager.update_app"), T("manager.update_app_sub"), "folder-download-symbolic"
    )
    update_row.add_suffix(
        common.text_button(
            T("action.update"), lambda: _run_update(window, progress), suggested=True
        )
    )
    app_group.add(update_row)
    _add(box, app_group)
    _add(box, progress.group)

    catalog = common.group(T("manager.catalog"), T("manager.catalog_sub"))
    catalog.add(
        common.row(
            T("manager.catalog_date"),
            common.human_date(window.catalog.generated_at),
            "view-refresh-symbolic",
        )
    )
    catalog_row = common.row(
        T("manager.refresh_catalog"), T("manager.refresh_catalog_sub"), "view-refresh-symbolic"
    )
    catalog_row.add_suffix(common.text_button(T("action.refresh"), window.refresh_catalog))
    catalog.add(catalog_row)

    plugins_row = common.row(
        T("manager.refresh_plugins"),
        T("manager.refresh_plugins_sub"),
        "application-x-addon-symbolic",
    )
    plugins_row.add_suffix(common.text_button(T("action.refresh"), window.refresh_plugins))
    catalog.add(plugins_row)
    _add(box, catalog)
    return box


def _run_update(window, progress) -> None:
    progress.start(T("manager.update_app"))
    window.update_app(progress=progress)


# ----------------------------------------------------------------------- réglages


def _settings(window) -> Gtk.Widget:
    box = _column()
    _add(box, _appearance_group(window))
    _add(box, _general_group(window))
    return box


def _appearance_group(window) -> Adw.PreferencesGroup:
    group = common.group(T("home.appearance"), T("home.appearance_sub"))

    theme_row = common.row(T("home.theme"), T("home.theme_sub"))
    theme_row.add_suffix(
        common.dropdown(
            [T(f"theme.{mode}") for mode in THEME_MODES],
            _index(THEME_MODES, str(window.config.get("theme") or "system")),
            lambda index: window.set_config("theme", THEME_MODES[index]),
        )
    )
    group.add(theme_row)

    accents = ("system", *ACCENT_ORDER)
    accent_row = common.row(T("home.accent"), T("home.accent_sub"))
    accent_row.add_suffix(
        common.dropdown(
            [T(f"accent.{name}") for name in accents],
            _index(accents, str(window.config.get("accent") or "system")),
            lambda index: window.set_config("accent", accents[index]),
        )
    )
    group.add(accent_row)

    animations_row = common.row(T("home.animations"), T("home.animations_sub"))
    switch = Gtk.Switch(
        active=bool(window.config.get("animations", True)), valign=Gtk.Align.CENTER
    )
    switch.connect(
        "notify::active",
        lambda widget, _param: window.set_config("animations", bool(widget.get_active())),
    )
    animations_row.add_suffix(switch)
    group.add(animations_row)
    return group


def _general_group(window) -> Adw.PreferencesGroup:
    group = common.group(T("home.settings"))

    languages = i18n.available_languages()
    codes = list(languages)
    current = window.config.get("language", "fr")
    language_row = common.row(T("manager.language"), T("manager.language_sub"))
    language_row.add_suffix(
        common.dropdown(
            [languages[code] for code in codes],
            _index(tuple(codes), str(current)),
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

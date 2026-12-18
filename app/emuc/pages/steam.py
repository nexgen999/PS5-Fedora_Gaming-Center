"""Plugins Steam : grille de tuiles (Millennium, Decky Loader…), une fiche par plugin."""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Callable

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk, Pango  # noqa: E402

from .. import icons, steam_plugins  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402

MILLENNIUM_GITHUB = "https://github.com/SteamClientHomebrew/Millennium"
MILLENNIUM_DOCS = "https://docs.steambrew.app/users/getting-started/installation"
MILLENNIUM_THEMES = "https://steambrew.app/themes"
MILLENNIUM_PLUGINS = "https://steambrew.app/plugins"
DECKY_SITE = "https://decky.xyz"
DECKY_GITHUB = "https://github.com/SteamDeckHomebrew/decky-loader"
DECKY_WIKI = (
    "https://nexgen999.github.io/PS5-Fedora-Wiki/applications/gaming/steam/"
    "addon-decky-loader/installation/"
)


@dataclass(frozen=True)
class SteamApp:
    """Un plugin Steam : sa tuile et sa fiche (même modèle que les applications)."""

    id: str
    name: str
    summary_key: str
    repo: str
    repo_url: str
    installed: Callable[[], bool]
    installed_key: str
    missing_key: str
    install_rows: Callable  # (window, refresh) -> list[Adw.ActionRow]
    link_rows: Callable  # (window, refresh) -> list[Adw.ActionRow]


def _shim(app: SteamApp) -> SimpleNamespace:
    """Objet léger pour l'icône (plugins/icons/<id>.png) et la source GitHub."""
    return SimpleNamespace(
        id=app.id,
        name=app.name,
        mode="github",
        repo=app.repo,
        flatpak_id=None,
        homepage=None,
    )


# --------------------------------------------------------------------------- pages


def build(window) -> Adw.NavigationPage:
    """Page de la section : une tuile par plugin Steam."""
    flow = Gtk.FlowBox()
    flow.set_selection_mode(Gtk.SelectionMode.SINGLE)
    flow.set_activate_on_single_click(True)
    flow.set_homogeneous(True)
    flow.set_valign(Gtk.Align.START)
    flow.set_max_children_per_line(4)
    flow.set_min_children_per_line(2)
    flow.set_column_spacing(12)
    flow.set_row_spacing(12)
    flow.set_margin_top(6)
    flow.set_margin_bottom(18)
    flow.set_margin_start(18)
    flow.set_margin_end(18)
    flow.connect("child-activated", _on_child_activated)
    flow.emu_window = window  # type: ignore[attr-defined]

    for app in STEAM_APPS:
        child = Gtk.FlowBoxChild()
        child.app_id = app.id  # type: ignore[attr-defined]
        child.set_child(_card(app))
        flow.append(child)

    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(flow)
    return common.page(
        T("section.steam"), scroller, T("steam.count", count=len(STEAM_APPS))
    )


def _on_child_activated(flow: Gtk.FlowBox, child: Gtk.FlowBoxChild) -> None:
    app_id = getattr(child, "app_id", None)
    window = getattr(flow, "emu_window", None)
    flow.unselect_all()
    if window is not None and app_id:
        window.open_steam(app_id)


def build_app(window, app_id: str) -> Adw.NavigationPage:
    """Fiche d'un plugin Steam : bandeau, installation et liens."""
    app = _find(app_id)
    if app is None:
        return build(window)

    def refresh() -> None:
        window.nav.replace([build_app(window, app_id)])

    installed = app.installed()
    body = _body()
    body.append(_hero(app, installed))

    install_group = common.group(T("detail.install"))
    install_group.add(_state_row(installed, app.installed_key, app.missing_key))
    for row in app.install_rows(window, refresh):
        install_group.add(row)
    body.append(install_group)

    links_group = common.group(T("steam.links"))
    for row in app.link_rows(window, refresh):
        links_group.add(row)
    body.append(links_group)

    return common.page(app.name, _scrolled(_center(body)), T("steam.kind"))


# --------------------------------------------------------------------------- widgets


def _card(app: SteamApp) -> Gtk.Widget:
    """Tuile de la grille : icône, nom, résumé, type, source et état."""
    shim = _shim(app)
    installed = app.installed()

    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
    box.add_css_class("card")
    box.set_margin_top(2)
    box.set_margin_bottom(2)
    box.set_margin_start(2)
    box.set_margin_end(2)
    box.set_size_request(250, -1)

    top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
    top.set_margin_top(14)
    top.set_margin_start(14)
    top.set_margin_end(14)

    icon = icons.widget(shim, 44)
    icon.set_margin_start(2)
    icon.set_margin_top(2)
    top.append(icon)

    text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
    name = Gtk.Label(label=app.name, xalign=0, wrap=False)
    name.add_css_class("heading")
    name.set_ellipsize(Pango.EllipsizeMode.END)
    text.append(name)

    summary = Gtk.Label(label=T(app.summary_key), xalign=0, wrap=True, lines=2)
    summary.add_css_class("caption")
    summary.add_css_class("dim-label")
    summary.set_ellipsize(Pango.EllipsizeMode.END)
    text.append(summary)
    top.append(text)
    box.append(top)

    chips = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    chips.set_margin_start(14)
    chips.set_margin_end(14)
    chips.append(common.pill(T("steam.kind")))
    chips.append(common.source_chip(shim))
    box.append(chips)

    footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    footer.set_margin_start(12)
    footer.set_margin_end(10)
    footer.set_margin_top(2)
    footer.set_margin_bottom(10)
    if installed:
        footer.append(common.pill(T("state.installed"), "installed"))
    else:
        footer.append(common.pill(T("state.not_installed"), "muted"))
    footer.append(Gtk.Box(hexpand=True))
    box.append(footer)
    return box


def _body() -> Gtk.Box:
    """Colonne verticale, mêmes marges que les fiches d'applications."""
    body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
    body.set_margin_top(18)
    body.set_margin_bottom(24)
    body.set_margin_start(18)
    body.set_margin_end(18)
    return body


def _center(body: Gtk.Widget) -> Gtk.Widget:
    clamp = Adw.Clamp(maximum_size=760, tightening_threshold=600)
    clamp.set_child(body)
    return clamp


def _scrolled(content: Gtk.Widget) -> Gtk.Widget:
    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(content)
    return scroller


def _state_row(installed: bool, installed_key: str, missing_key: str) -> Adw.ActionRow:
    return common.row(
        T(installed_key if installed else missing_key),
        "",
        "emblem-ok-symbolic" if installed else "system-software-install-symbolic",
    )


def _hero(app: SteamApp, installed: bool) -> Gtk.Widget:
    """Bandeau de la fiche : icône GitHub, type, nom, état et bouton GitHub."""
    shim = _shim(app)
    box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=18)
    box.add_css_class("card")
    box.set_margin_top(2)
    box.set_margin_start(2)
    box.set_margin_end(2)

    icon = icons.widget(shim, 88)
    icon.set_margin_top(14)
    icon.set_margin_bottom(14)
    icon.set_margin_start(16)
    box.append(icon)

    text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3, hexpand=True)
    text.set_margin_top(14)
    text.set_margin_bottom(14)
    text.set_valign(Gtk.Align.CENTER)

    kind = Gtk.Label(label=T("steam.kind").upper(), xalign=0)
    kind.add_css_class("caption")
    kind.add_css_class("dim-label")
    text.append(kind)

    name = Gtk.Label(label=app.name, xalign=0, wrap=True)
    name.add_css_class("title-1")
    text.append(name)

    subtitle = Gtk.Label(label=T(app.summary_key), xalign=0, wrap=True)
    subtitle.add_css_class("dim-label")
    text.append(subtitle)

    badges = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    badges.set_margin_top(6)
    if installed:
        badges.append(common.pill(T("state.installed"), "installed"))
    else:
        badges.append(common.pill(T("state.not_installed"), "muted"))
    badges.append(common.source_chip(shim))
    text.append(badges)
    box.append(text)

    button = Gtk.Button(valign=Gtk.Align.CENTER, tooltip_text=app.repo_url)
    button.add_css_class("flat")
    button.set_margin_end(12)
    content = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    logo = icons.source_widget(shim, 16)
    if logo is not None:
        content.append(logo)
    content.append(Gtk.Label(label=T("steam.github")))
    button.set_child(content)
    button.connect("clicked", lambda *_: common.open_url(app.repo_url))
    box.append(button)

    return box


# --------------------------------------------------------------------------- actions


def _run_terminal(window, script: str, refresh) -> None:
    """Lance un script d'installation dans un terminal (mot de passe possible)."""
    ok, command = steam_plugins.run_in_terminal(script)
    if ok:
        window.toast(T("steam.terminal_started"))
        refresh()
        return
    window.journal.emit(command)
    window.toast(T("steam.terminal_missing"))


def _millennium(window, refresh) -> None:
    _run_terminal(window, steam_plugins.MILLENNIUM_INSTALL, refresh)


def _decky_script(window, refresh) -> None:
    _run_terminal(window, steam_plugins.DECKY_INSTALL, refresh)


def _download_decky(window, refresh) -> None:
    def task(journal):
        path = steam_plugins.download_decky_installer(journal)
        return True, T("steam.decky_downloaded", path=str(path))

    window.run_task(T("steam.decky_installer"), task, lambda *_: refresh())


def _launch_decky(window, _refresh) -> None:
    ok, message = steam_plugins.launch_decky_installer()
    if ok:
        window.toast(T("steam.decky_launching"))
    else:
        window.toast(message)


def _decky_fix(window, refresh) -> None:
    def task(journal):
        return steam_plugins.add_decky_fix(journal)

    window.run_task(T("steam.decky_fix"), task, lambda *_: refresh())


# --------------------------------------------------------------------------- fiches


def _millennium_install_rows(window, refresh) -> list[Adw.ActionRow]:
    rows: list[Adw.ActionRow] = [
        common.row(
            T("steam.millennium_no_flatpak"),
            T("steam.millennium_no_flatpak_sub"),
            "dialog-warning-symbolic",
        )
    ]
    install_row = common.row(
        T("steam.millennium_install"),
        T("steam.millennium_install_sub"),
        "folder-download-symbolic",
    )
    install_row.add_suffix(
        common.text_button(
            T("steam.install"), lambda: _millennium(window, refresh), suggested=True
        )
    )
    rows.append(install_row)
    return rows


def _millennium_link_rows(_window, _refresh) -> list[Adw.ActionRow]:
    return [
        common.row(
            T("steam.millennium_docs"),
            "docs.steambrew.app",
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_DOCS),
        ),
        common.row(
            T("steam.millennium_themes"),
            "steambrew.app/themes",
            "applications-graphics-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_THEMES),
        ),
        common.row(
            T("steam.millennium_plugins"),
            "steambrew.app/plugins",
            "application-x-addon-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_PLUGINS),
        ),
        common.row(
            T("steam.millennium_github"),
            "SteamClientHomebrew/Millennium",
            "text-x-generic-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_GITHUB),
        ),
    ]


def _decky_install_rows(window, refresh) -> list[Adw.ActionRow]:
    rows: list[Adw.ActionRow] = []

    installer_row = common.row(
        T("steam.decky_installer"),
        T("steam.decky_installer_sub"),
        "folder-download-symbolic",
    )
    installer_row.add_suffix(
        common.suffix_button(
            "folder-download-symbolic",
            T("steam.decky_download"),
            lambda: _download_decky(window, refresh),
        )
    )
    installer_row.add_suffix(
        common.text_button(T("steam.decky_launch"), lambda: _launch_decky(window, refresh))
    )
    rows.append(installer_row)

    script_row = common.row(
        T("steam.decky_script"),
        T("steam.decky_script_sub"),
        "utilities-terminal-symbolic",
    )
    script_row.add_suffix(
        common.text_button(T("steam.install"), lambda: _decky_script(window, refresh))
    )
    rows.append(script_row)

    fix_row = common.row(
        T("steam.decky_fix"),
        T("steam.decky_fix_sub"),
        "emblem-system-symbolic",
    )
    fix_row.add_suffix(
        common.text_button(T("steam.decky_fix_button"), lambda: _decky_fix(window, refresh))
    )
    rows.append(fix_row)
    return rows


def _decky_link_rows(_window, _refresh) -> list[Adw.ActionRow]:
    return [
        common.row(
            T("steam.decky_site"),
            "decky.xyz",
            "web-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_SITE),
        ),
        common.row(
            T("steam.decky_github"),
            "SteamDeckHomebrew/decky-loader",
            "text-x-generic-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_GITHUB),
        ),
        common.row(
            T("steam.decky_wiki"),
            T("steam.decky_wiki_sub"),
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_WIKI),
        ),
    ]


STEAM_APPS: tuple[SteamApp, ...] = (
    SteamApp(
        id="millennium",
        name="Millennium",
        summary_key="steam.millennium_sub",
        repo="SteamClientHomebrew/Millennium",
        repo_url=MILLENNIUM_GITHUB,
        installed=steam_plugins.millennium_installed,
        installed_key="steam.millennium_installed",
        missing_key="steam.millennium_missing",
        install_rows=_millennium_install_rows,
        link_rows=_millennium_link_rows,
    ),
    SteamApp(
        id="decky",
        name="Decky Loader",
        summary_key="steam.decky_sub",
        repo="SteamDeckHomebrew/decky-loader",
        repo_url=DECKY_GITHUB,
        installed=steam_plugins.decky_installed,
        installed_key="steam.decky_installed",
        missing_key="steam.decky_missing",
        install_rows=_decky_install_rows,
        link_rows=_decky_link_rows,
    ),
)


def _find(app_id: str) -> SteamApp | None:
    return next((app for app in STEAM_APPS if app.id == app_id), None)

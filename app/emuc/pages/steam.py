"""Page Plugins Steam : fiches Millennium et Decky Loader (icône, état, actions, liens)."""

from __future__ import annotations

from types import SimpleNamespace

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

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

# Objets légers pour réutiliser l'icône (plugins/icons/<id>.png) et la
# pastille de source (logo GitHub) des fiches d'applications.
MILLENNIUM = SimpleNamespace(
    id="millennium",
    name="Millennium",
    mode="github",
    repo="SteamClientHomebrew/Millennium",
    flatpak_id=None,
    homepage=None,
)
DECKY = SimpleNamespace(
    id="decky",
    name="Decky Loader",
    mode="github",
    repo="SteamDeckHomebrew/decky-loader",
    flatpak_id=None,
    homepage=None,
)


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


def _hero(app, installed: bool, subtitle_key: str, repo_url: str) -> Gtk.Widget:
    """Bandeau de l'application : icône GitHub, type, nom, état et bouton GitHub."""
    box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=18)
    box.add_css_class("card")
    box.set_margin_top(2)
    box.set_margin_start(2)
    box.set_margin_end(2)

    icon = icons.widget(app, 88)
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

    subtitle = Gtk.Label(label=T(subtitle_key), xalign=0, wrap=True)
    subtitle.add_css_class("dim-label")
    text.append(subtitle)

    badges = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    badges.set_margin_top(6)
    if installed:
        badges.append(common.pill(T("state.installed"), "installed"))
    else:
        badges.append(common.pill(T("state.not_installed"), "muted"))
    badges.append(common.source_chip(app))
    text.append(badges)

    box.append(text)

    button = Gtk.Button(valign=Gtk.Align.CENTER, tooltip_text=repo_url)
    button.add_css_class("flat")
    button.set_margin_end(12)
    content = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    logo = icons.source_widget(app, 16)
    if logo is not None:
        content.append(logo)
    content.append(Gtk.Label(label=T("steam.github")))
    button.set_child(content)
    button.connect("clicked", lambda *_: common.open_url(repo_url))
    box.append(button)

    return box


def build(window) -> Adw.NavigationPage:
    body = _body()

    # --- Millennium ---------------------------------------------------------
    millennium_installed = steam_plugins.millennium_installed()
    body.append(
        _hero(MILLENNIUM, millennium_installed, "steam.millennium_sub", MILLENNIUM_GITHUB)
    )

    millennium_install = common.group(T("detail.install"))
    millennium_install.add(
        common.row(
            T("steam.millennium_no_flatpak"),
            T("steam.millennium_no_flatpak_sub"),
            "dialog-warning-symbolic",
        )
    )
    millennium_install.add(
        _state_row(
            millennium_installed,
            "steam.millennium_installed",
            "steam.millennium_missing",
        )
    )
    install_row = common.row(
        T("steam.millennium_install"),
        T("steam.millennium_install_sub"),
        "folder-download-symbolic",
    )
    install_row.add_suffix(
        common.text_button(T("steam.install"), lambda: _millennium(window), suggested=True)
    )
    millennium_install.add(install_row)
    body.append(millennium_install)

    millennium_links = common.group(T("steam.links"))
    millennium_links.add(
        common.row(
            T("steam.millennium_docs"),
            "docs.steambrew.app",
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_DOCS),
        )
    )
    millennium_links.add(
        common.row(
            T("steam.millennium_themes"),
            "steambrew.app/themes",
            "applications-graphics-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_THEMES),
        )
    )
    millennium_links.add(
        common.row(
            T("steam.millennium_plugins"),
            "steambrew.app/plugins",
            "application-x-addon-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_PLUGINS),
        )
    )
    millennium_links.add(
        common.row(
            T("steam.millennium_github"),
            "SteamClientHomebrew/Millennium",
            "text-x-generic-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_GITHUB),
        )
    )
    body.append(millennium_links)

    # --- Decky Loader -------------------------------------------------------
    decky_installed = steam_plugins.decky_installed()
    body.append(_hero(DECKY, decky_installed, "steam.decky_sub", DECKY_GITHUB))

    decky_install = common.group(T("detail.install"))
    decky_install.add(
        _state_row(
            decky_installed, "steam.decky_installed", "steam.decky_missing"
        )
    )
    installer_row = common.row(
        T("steam.decky_installer"),
        T("steam.decky_installer_sub"),
        "folder-download-symbolic",
    )
    installer_row.add_suffix(
        common.suffix_button(
            "folder-download-symbolic",
            T("steam.decky_download"),
            lambda: _download_decky(window),
        )
    )
    installer_row.add_suffix(
        common.text_button(T("steam.decky_launch"), lambda: _launch_decky(window))
    )
    decky_install.add(installer_row)
    script_row = common.row(
        T("steam.decky_script"),
        T("steam.decky_script_sub"),
        "utilities-terminal-symbolic",
    )
    script_row.add_suffix(
        common.text_button(T("steam.install"), lambda: _decky_script(window))
    )
    decky_install.add(script_row)
    fix_row = common.row(
        T("steam.decky_fix"),
        T("steam.decky_fix_sub"),
        "emblem-system-symbolic",
    )
    fix_row.add_suffix(
        common.text_button(T("steam.decky_fix_button"), lambda: _decky_fix(window))
    )
    decky_install.add(fix_row)
    body.append(decky_install)

    decky_links = common.group(T("steam.links"))
    decky_links.add(
        common.row(
            T("steam.decky_site"),
            "decky.xyz",
            "web-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_SITE),
        )
    )
    decky_links.add(
        common.row(
            T("steam.decky_github"),
            "SteamDeckHomebrew/decky-loader",
            "text-x-generic-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_GITHUB),
        )
    )
    decky_links.add(
        common.row(
            T("steam.decky_wiki"),
            T("steam.decky_wiki_sub"),
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_WIKI),
        )
    )
    body.append(decky_links)

    return common.page(T("section.steam"), _scrolled(_center(body)))


# --------------------------------------------------------------------------- actions


def _run_terminal(window, script: str) -> None:
    """Lance un script d'installation dans un terminal (mot de passe possible)."""
    ok, command = steam_plugins.run_in_terminal(script)
    if ok:
        window.toast(T("steam.terminal_started"))
        return
    window.journal.emit(command)
    window.toast(T("steam.terminal_missing"))


def _millennium(window) -> None:
    _run_terminal(window, steam_plugins.MILLENNIUM_INSTALL)


def _decky_script(window) -> None:
    _run_terminal(window, steam_plugins.DECKY_INSTALL)


def _download_decky(window) -> None:
    def task(journal):
        path = steam_plugins.download_decky_installer(journal)
        return True, T("steam.decky_downloaded", path=str(path))

    window.run_task(T("steam.decky_installer"), task, lambda *_: window.refresh_section())


def _launch_decky(window) -> None:
    ok, message = steam_plugins.launch_decky_installer()
    if ok:
        window.toast(T("steam.decky_launching"))
    else:
        window.toast(message)


def _decky_fix(window) -> None:
    def task(journal):
        return steam_plugins.add_decky_fix(journal)

    window.run_task(T("steam.decky_fix"), task, lambda *_: window.refresh_section())

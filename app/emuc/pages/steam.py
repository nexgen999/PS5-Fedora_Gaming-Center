"""Page Plugins Steam : Millennium (thèmes, plugins) et Decky Loader (installateur, fix)."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from .. import steam_plugins  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402

MILLENNIUM_DOCS = "https://docs.steambrew.app/users/getting-started/installation"
MILLENNIUM_THEMES = "https://steambrew.app/themes"
MILLENNIUM_PLUGINS = "https://steambrew.app/plugins"
DECKY_SITE = "https://decky.xyz"
DECKY_GITHUB = "https://github.com/SteamDeckHomebrew/decky-loader"
DECKY_WIKI = (
    "https://nexgen999.github.io/PS5-Fedora-Wiki/applications/gaming/steam/"
    "addon-decky-loader/installation/"
)


def _state_row(installed: bool, installed_key: str, missing_key: str) -> Adw.ActionRow:
    return common.row(
        T(installed_key if installed else missing_key),
        "",
        "emblem-ok-symbolic" if installed else "system-software-install-symbolic",
    )


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()

    # --- Millennium ---------------------------------------------------------
    millennium = common.group(T("steam.millennium"), T("steam.millennium_sub"))
    millennium.add(
        common.row(
            T("steam.millennium_no_flatpak"),
            T("steam.millennium_no_flatpak_sub"),
            "dialog-warning-symbolic",
        )
    )
    millennium.add(
        _state_row(
            steam_plugins.millennium_installed(),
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
    millennium.add(install_row)
    millennium.add(
        common.row(
            T("steam.millennium_docs"),
            "docs.steambrew.app",
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_DOCS),
        )
    )
    millennium.add(
        common.row(
            T("steam.millennium_themes"),
            "steambrew.app/themes",
            "applications-graphics-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_THEMES),
        )
    )
    millennium.add(
        common.row(
            T("steam.millennium_plugins"),
            "steambrew.app/plugins",
            "application-x-addon-symbolic",
            activatable=True,
            callback=lambda: common.open_url(MILLENNIUM_PLUGINS),
        )
    )
    page.add(millennium)

    # --- Decky Loader -------------------------------------------------------
    decky = common.group(T("steam.decky"), T("steam.decky_sub"))
    decky.add(
        _state_row(
            steam_plugins.decky_installed(), "steam.decky_installed", "steam.decky_missing"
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
    decky.add(installer_row)
    script_row = common.row(
        T("steam.decky_script"),
        T("steam.decky_script_sub"),
        "utilities-terminal-symbolic",
    )
    script_row.add_suffix(
        common.text_button(T("steam.install"), lambda: _decky_script(window))
    )
    decky.add(script_row)
    fix_row = common.row(
        T("steam.decky_fix"),
        T("steam.decky_fix_sub"),
        "emblem-system-symbolic",
    )
    fix_row.add_suffix(
        common.text_button(T("steam.decky_fix_button"), lambda: _decky_fix(window))
    )
    decky.add(fix_row)
    decky.add(
        common.row(
            T("steam.decky_site"),
            "decky.xyz",
            "web-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_SITE),
        )
    )
    decky.add(
        common.row(
            T("steam.decky_github"),
            "SteamDeckHomebrew/decky-loader",
            "web-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_GITHUB),
        )
    )
    decky.add(
        common.row(
            T("steam.decky_wiki"),
            T("steam.decky_wiki_sub"),
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(DECKY_WIKI),
        )
    )
    page.add(decky)

    return common.page(T("section.steam"), page)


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

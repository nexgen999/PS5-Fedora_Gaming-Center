"""Page À propos : version, licence, liens et langue."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from .. import i18n, paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()

    about = common.group(T("about.title"), T("about.description"))
    about.add(common.row(T("about.version"), paths.APP_VERSION, "application-x-executable-symbolic"))
    about.add(common.row(T("about.license"), "MIT"))
    about.add(common.row(T("about.author"), "nexgen999"))
    page.add(about)

    links = common.group(T("about.links"))
    links.add(
        common.row(
            T("about.repo"),
            paths.REPO_URL,
            "text-x-generic-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.REPO_URL),
        )
    )
    links.add(
        common.row(
            T("about.wiki"),
            paths.WIKI_URL,
            "help-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.WIKI_URL),
        )
    )
    links.add(
        common.row(
            T("about.site"),
            paths.SITE_URL,
            "web-browser-symbolic",
            activatable=True,
            callback=lambda: common.open_url(paths.SITE_URL),
        )
    )
    page.add(links)

    languages = i18n.available_languages()
    codes = list(languages)
    current = window.config.get("language", "fr")
    index = codes.index(current) if current in codes else 0
    language_row = common.row(T("about.language"), T("about.language_sub"))
    language_row.add_suffix(
        common.dropdown(
            [languages[code] for code in codes],
            index,
            lambda selected: window.set_language(codes[selected]),
        )
    )
    page.add(language_row)

    credits = common.group()
    credits.add(common.row(T("about.credits_title"), T("about.credits"), "emblem-favorite-symbolic"))
    credits.add(common.row(T("about.disclaimer_title"), T("about.disclaimer"), "dialog-warning-symbolic"))
    page.add(credits)

    return Adw.NavigationPage(child=page, title=T("section.about"))

"""Addons : packs (BIOS, jeux, patchs) publiés dans la release `addons` du dépôt."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from .. import addons, paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()

    intro = common.group(T("addons.title"), T("addons.subtitle"))
    intro.add(
        common.row(
            T("addons.folder"),
            str(paths.ADDONS_DIR),
            "folder-symbolic",
            activatable=True,
            callback=lambda: common.open_url(f"file://{paths.ADDONS_DIR}"),
        )
    )
    intro.add(
        common.row(
            T("addons.refresh"),
            T("addons.refresh_sub"),
            "view-refresh-symbolic",
            activatable=True,
            callback=lambda: window.refresh_section(),
        )
    )
    page.add(intro)

    packs, error = addons.list_packs()
    group = common.group(T("addons.packs"), T("addons.packs_sub"))

    if error:
        group.add(common.row(T("addons.error"), error, "dialog-warning-symbolic"))
    elif not packs:
        group.add(common.row(T("addons.empty"), T("addons.empty_sub"), "application-x-addon-symbolic"))

    for pack in packs:
        installed = addons.installed_path(pack)
        subtitle = common.human_size(pack.size)
        if installed is not None:
            subtitle = f"{subtitle} · {T('addons.installed')}"
        action_row = common.row(pack.name, subtitle, "application-x-addon-symbolic")
        if installed is not None:
            action_row.add_suffix(
                common.suffix_button(
                    "folder-open-symbolic",
                    T("action.open_folder"),
                    lambda path=installed: common.open_url(f"file://{path}"),
                )
            )
        else:
            action_row.add_suffix(
                common.suffix_button(
                    "folder-download-symbolic",
                    T("action.download"),
                    lambda pack=pack: _download(window, pack),
                    suggested=True,
                )
            )
        group.add(action_row)

    page.add(group)
    return Adw.NavigationPage(child=page, title=T("section.addons"))


def _download(window, pack) -> None:
    def task(journal):
        return addons.download(pack, journal)

    window.run_task(pack.name, task, lambda *_: window.refresh_section())

"""Page Journal : dernières lignes, fenêtre de log et dossier des journaux."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw  # noqa: E402

from .. import paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()

    actions = common.group(T("journal.title"), T("journal.subtitle"))
    open_row = common.row(T("journal.open"), T("journal.open_sub"), "utilities-terminal-symbolic")
    open_row.add_suffix(
        common.text_button(T("journal.open_button"), window.open_log_window, suggested=True)
    )
    actions.add(open_row)

    folder_row = common.row(T("journal.path"), str(paths.LOG_DIR), "folder-symbolic")
    folder_row.add_suffix(
        common.suffix_button(
            "folder-open-symbolic",
            T("action.open_folder"),
            lambda: common.open_url(str(paths.LOG_DIR)),
        )
    )
    actions.add(folder_row)

    clear_row = common.row(T("journal.clear"), T("journal.clear_sub"), "edit-clear-symbolic")
    clear_row.add_suffix(
        common.text_button(T("action.clear"), window.clear_journal, destructive=True)
    )
    actions.add(clear_row)
    page.add(actions)

    lines = window.journal.lines()[-15:]
    preview = common.group(T("journal.preview"))
    if not lines:
        preview.add(common.row(T("journal.empty"), "", "dialog-information-symbolic"))
    else:
        for line in lines:
            item = common.row(line)
            item.set_subtitle_selectable(True)
            preview.add(item)
    page.add(preview)

    return Adw.NavigationPage(child=page, title=T("section.journal"))

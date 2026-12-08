"""Page BIOS : fichiers attendus, présence et dossiers (aucun téléchargement)."""

from __future__ import annotations

from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def build(window) -> Adw.NavigationPage:
    page = common.preferences_page()
    intro = common.group(T("section.bios"), T("bios.subtitle"))
    intro.add(common.row(T("bios.no_download"), T("bios.no_download_sub"), "dialog-warning-symbolic"))
    page.add(intro)

    entries = sorted(
        (plugin for plugin in window.plugins.values() if plugin.kind == "bios"),
        key=lambda plugin: plugin.name.lower(),
    )

    if not entries:
        empty = common.group()
        empty.add(common.row(T("bios.empty"), T("bios.empty_sub"), "dialog-information-symbolic"))
        page.add(empty)
        return Adw.NavigationPage(child=page, title=T("section.bios"))

    for plugin in entries:
        group = common.group(plugin.name, plugin.description)
        base = plugin.dir_path("bios")
        if base is not None:
            group.add(
                common.folder_row(
                    base,
                    T("bios.folder"),
                    lambda plugin=plugin: window.open_folder(plugin, "bios"),
                )
            )
        block = plugin.bios or {}
        for item in block.get("files") or []:
            if not isinstance(item, dict):
                continue
            pattern = str(item.get("path") or "")
            state = _presence(base, pattern)
            file_row = common.row(pattern, str(item.get("note") or ""), "text-x-generic-symbolic")
            file_row.add_suffix(_presence_label(state))
            group.add(file_row)
        if plugin.bios_notes:
            group.add(common.row(T("bios.notes"), plugin.bios_notes, "dialog-information-symbolic"))
        page.add(group)

    return Adw.NavigationPage(child=page, title=T("section.bios"))


def _presence(base: Path | None, pattern: str) -> bool | None:
    """True présent, False absent, None indéterminé (motif non vérifiable)."""
    if base is None or not pattern or "…" in pattern or pattern.endswith("/"):
        return None
    try:
        if any(char in pattern for char in "*?["):
            return any(base.glob(pattern))
        return (base / pattern).exists()
    except (OSError, ValueError):
        return None


def _presence_label(state: bool | None) -> Gtk.Label:
    if state is True:
        marker, css, tip = "●", "success", T("bios.present")
    elif state is False:
        marker, css, tip = "○", "dim-label", T("bios.missing")
    else:
        marker, css, tip = "?", "dim-label", T("bios.unknown")
    label = Gtk.Label(label=marker, valign=Gtk.Align.CENTER, tooltip_text=tip)
    label.add_css_class("caption")
    label.add_css_class(css)
    return label

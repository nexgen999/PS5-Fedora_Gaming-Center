"""Composants d'interface partagés par les pages (Libadwaita)."""

from __future__ import annotations

import datetime as dt
import subprocess
from pathlib import Path
from typing import Callable

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, GLib, Gtk  # noqa: E402

from .. import paths  # noqa: E402
from ..i18n import T  # noqa: E402


def preferences_page() -> Adw.PreferencesPage:
    return Adw.PreferencesPage()


def group(title: str | None = None, description: str | None = None) -> Adw.PreferencesGroup:
    kwargs: dict[str, str] = {}
    if title:
        kwargs["title"] = title
    if description:
        kwargs["description"] = description
    return Adw.PreferencesGroup(**kwargs)


def row(
    title: str,
    subtitle: str = "",
    icon: str | None = None,
    *,
    activatable: bool = False,
    callback: Callable | None = None,
) -> Adw.ActionRow:
    action_row = Adw.ActionRow(title=title, subtitle=subtitle)
    if icon:
        action_row.add_prefix(Gtk.Image.new_from_icon_name(icon))
    if activatable:
        action_row.set_activatable(True)
        if callback:
            action_row.connect("activated", lambda *_: callback())
    return action_row


def suffix_button(
    icon: str,
    tooltip: str,
    callback: Callable,
    *,
    suggested: bool = False,
    destructive: bool = False,
) -> Gtk.Button:
    button = Gtk.Button(icon_name=icon, tooltip_text=tooltip, valign=Gtk.Align.CENTER)
    button.add_css_class("flat")
    if suggested:
        button.add_css_class("suggested-action")
    if destructive:
        button.add_css_class("destructive-action")
    button.connect("clicked", lambda *_: callback())
    return button


def text_button(
    label: str,
    callback: Callable,
    *,
    suggested: bool = False,
    destructive: bool = False,
) -> Gtk.Button:
    button = Gtk.Button(label=label, valign=Gtk.Align.CENTER)
    if suggested:
        button.add_css_class("suggested-action")
    if destructive:
        button.add_css_class("destructive-action")
    button.connect("clicked", lambda *_: callback())
    return button


def status_label(installed: bool, update: bool) -> Gtk.Label:
    if update:
        marker, css, tip = "◐", "warning", T("state.update")
    elif installed:
        marker, css, tip = "●", "success", T("state.installed")
    else:
        marker, css, tip = "○", "dim-label", T("state.not_installed")
    label = Gtk.Label(label=marker, valign=Gtk.Align.CENTER, tooltip_text=tip)
    label.add_css_class("caption")
    label.add_css_class(css)
    return label


def dropdown(options: list[str], active: int, on_select: Callable[[int], None]) -> Gtk.DropDown:
    """Menu déroulant simple (source, langue…)."""
    widget = Gtk.DropDown.new_from_strings(options)
    widget.set_selected(max(0, min(active, len(options) - 1)))
    widget.set_valign(Gtk.Align.CENTER)
    widget.connect("notify::selected", lambda select, _param: on_select(select.get_selected()))
    return widget


def human_size(value) -> str:
    try:
        size = float(value)
    except (TypeError, ValueError):
        return T("size.unknown")
    for unit in ("o", "Ko", "Mo", "Go"):
        if size < 1024 or unit == "Go":
            return f"{size:.0f} {unit}" if unit == "o" else f"{size:.1f} {unit}"
        size /= 1024
    return T("size.unknown")


def human_date(value: str | None) -> str:
    if not value:
        return T("manager.catalog_never")
    try:
        parsed = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return str(value)
    return parsed.strftime("%d/%m/%Y %H:%M")


def open_url(url: str) -> None:
    if not url:
        return
    try:
        subprocess.Popen(
            ["xdg-open", url],
            start_new_session=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError:
        pass


def folder_row(path: Path, label: str, callback: Callable) -> Adw.ActionRow:
    action_row = row(label, str(path), "folder-symbolic")
    action_row.add_suffix(suffix_button("folder-open-symbolic", T("action.open_folder"), callback))
    return action_row


class LogWindow(Adw.Window):
    """Fenêtre de journal en direct, abonnée au journal de session."""

    def __init__(self, parent: Gtk.Window, journal, title: str) -> None:
        super().__init__(
            transient_for=parent,
            modal=False,
            title=title,
            default_width=780,
            default_height=480,
        )
        self.journal = journal
        toolbar = Adw.ToolbarView()
        toolbar.add_top_bar(Adw.HeaderBar())
        self.view = Gtk.TextView(
            editable=False,
            monospace=True,
            cursor_visible=False,
            wrap_mode=Gtk.WrapMode.WORD_CHAR,
            left_margin=12,
            right_margin=12,
            top_margin=8,
            bottom_margin=8,
        )
        self.buffer = self.view.get_buffer()
        scroller = Gtk.ScrolledWindow(child=self.view, hexpand=True, vexpand=True)
        self.scroller = scroller
        for line in journal.lines():
            self._append(line)
        journal.subscribe(self._on_line)
        toolbar.set_content(scroller)
        self.set_content(toolbar)
        self.connect("close-request", self._on_close)

    def _append(self, line: str) -> None:
        end = self.buffer.get_end_iter()
        self.buffer.insert(end, line + "\n")
        adjustment = self.scroller.get_vadjustment()
        GLib.idle_add(lambda: adjustment.set_value(adjustment.get_upper()) or False)

    def _on_line(self, line: str) -> None:
        GLib.idle_add(self._append, line)

    def _on_close(self, *_args) -> bool:
        self.journal.unsubscribe(self._on_line)
        return False


def logs_dir_text() -> str:
    return str(paths.LOG_DIR)

"""Composants d'interface partagés par les pages (Libadwaita)."""

from __future__ import annotations

import datetime as dt
import subprocess
from pathlib import Path
from typing import Callable

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, GLib, Gtk, Pango  # noqa: E402

from .. import icons, installer, paths  # noqa: E402
from ..i18n import T  # noqa: E402

CATEGORY_KEYS = {
    "playstation": "category.playstation",
    "sony": "category.sony",
    "nintendo": "category.nintendo",
    "sega": "category.sega",
    "xbox": "category.xbox",
    "microsoft": "category.microsoft",
    "neogeo": "category.neogeo",
    "arcade": "category.arcade",
    "multi": "category.multi",
    "frontend": "category.frontend",
    "pcapp": "category.pcapp",
    "outil": "category.outil",
    "bios": "category.bios",
}


def category_label(value: str) -> str:
    key = CATEGORY_KEYS.get(value)
    return T(key) if key else (value.capitalize() if value else T("category.other"))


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


# --------------------------------------------------------------------------- #
# Store visuel : cartes, filtres et choix de la source de téléchargement
# --------------------------------------------------------------------------- #

FLATPAK_LABEL = "Flatpak"


def install_choices(plugin) -> list[tuple[str, str, str, str]]:
    """(clé, libellé, méthode, source) des téléchargements possibles."""
    choices: list[tuple[str, str, str, str]] = []
    if plugin.mode in ("appimage", "archive"):
        choices.append(("upstream", T("download.upstream"), plugin.mode, "upstream"))
        choices.append(("mirror", T("download.mirror"), plugin.mode, "mirror"))
    if plugin.flatpak_id:
        choices.append(("flatpak", T("download.flatpak"), "flatpak", "mirror"))
    return choices


def install_menu(window, plugin, *, compact: bool = True) -> Gtk.Widget:
    """Bouton « Télécharger » avec le choix AppImage / miroir / Flatpak."""
    update = installer.needs_update(plugin, window.catalog)
    installed = installer.is_installed(plugin.id)
    tooltip = T("action.update") if (update or installed) else T("action.download")

    if compact:
        button: Gtk.Widget = Gtk.MenuButton(
            icon_name="folder-download-symbolic", tooltip_text=tooltip, valign=Gtk.Align.CENTER
        )
        button.add_css_class("flat")
    else:
        button = Gtk.MenuButton(label=tooltip, valign=Gtk.Align.CENTER)
        button.add_css_class("suggested-action")

    popover = Gtk.Popover()
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, margin_top=6, margin_bottom=6, margin_start=6, margin_end=6)
    choices = install_choices(plugin)
    if not choices:
        box.append(Gtk.Label(label=T("download.unavailable"), css_classes=["dim-label"], margin_start=6, margin_end=6))
    for _key, label, method, source in choices:
        item = Gtk.Button(label=label)
        item.add_css_class("flat")
        item.set_halign(Gtk.Align.FILL)
        item.connect("clicked", lambda _b, m=method, s=source: (popover.popdown(), window.install_from(plugin, m, s)))
        box.append(item)
    details = Gtk.Button(label=T("download.details"))
    details.add_css_class("flat")
    details.connect("clicked", lambda *_: (popover.popdown(), window.open_detail(plugin)))
    box.append(Gtk.Separator())
    box.append(details)

    popover.set_child(box)
    button.set_popover(popover)
    return button


def card(window, plugin) -> Gtk.Widget:
    """Carte du store : icône, nom, description, état et bouton de téléchargement."""
    installed = installer.is_installed(plugin.id)
    update = installer.needs_update(plugin, window.catalog)
    available = window.catalog.version(plugin.id)

    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    box.add_css_class("card")
    box.set_margin_top(2)
    box.set_margin_bottom(2)
    box.set_margin_start(2)
    box.set_margin_end(2)
    box.set_size_request(250, -1)

    top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
    top.append(icons.widget(plugin, 46))

    text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
    name = Gtk.Label(label=plugin.name, xalign=0, wrap=False)
    name.add_css_class("heading")
    name.set_ellipsize(Pango.EllipsizeMode.END)
    text.append(name)

    summary_text = plugin.description or " · ".join(plugin.systems) or plugin.publisher
    summary = Gtk.Label(label=summary_text, xalign=0, wrap=True, lines=2)
    summary.add_css_class("caption")
    summary.add_css_class("dim-label")
    summary.set_ellipsize(Pango.EllipsizeMode.END)
    text.append(summary)

    meta_parts = [label for label in plugin.systems[:3]]
    if available:
        meta_parts.append(available)
    if meta_parts:
        meta = Gtk.Label(label=" · ".join(meta_parts), xalign=0)
        meta.add_css_class("caption")
        meta.add_css_class("dim-label")
        meta.set_ellipsize(Pango.EllipsizeMode.END)
        text.append(meta)

    top.append(text)
    box.append(top)

    bottom = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    bottom.append(status_label(installed, update))
    if update:
        badge = Gtk.Label(label=T("state.update"), xalign=0)
        badge.add_css_class("caption")
        badge.add_css_class("warning")
        bottom.append(badge)
    elif installed:
        badge = Gtk.Label(label=T("state.installed"), xalign=0)
        badge.add_css_class("caption")
        badge.add_css_class("success")
        bottom.append(badge)
    spacer = Gtk.Box(hexpand=True)
    bottom.append(spacer)
    if plugin.kind != "bios":
        bottom.append(install_menu(window, plugin))
    box.append(bottom)

    # Le clic sur le texte ouvre la fiche ; les boutons gardent leur action.
    gesture = Gtk.GestureClick()
    gesture.connect("released", lambda *_args: window.open_detail(plugin))
    top.add_controller(gesture)
    return box


def flow_grid(window, plugins: list) -> Gtk.FlowBox:
    flow = Gtk.FlowBox()
    flow.set_selection_mode(Gtk.SelectionMode.NONE)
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
    fill_flow(flow, window, plugins)
    return flow


def fill_flow(flow: Gtk.FlowBox, window, plugins: list) -> None:
    while flow.get_first_child() is not None:
        flow.remove(flow.get_first_child())
    if not plugins:
        empty = Gtk.Label(label=T("store.empty"), margin_top=24, margin_bottom=24)
        empty.add_css_class("dim-label")
        child = Gtk.FlowBoxChild()
        # Un FlowBoxChild ne peut pas être vide : on emballe le message.
        wrapper = Gtk.Box(halign=Gtk.Align.CENTER)
        wrapper.append(empty)
        child.set_child(wrapper)
        flow.append(child)
        return
    for plugin in plugins:
        child = Gtk.FlowBoxChild()
        child.set_child(card(window, plugin))
        flow.append(child)


def filter_chips(labels: list[tuple[str, str]], on_change) -> Gtk.Widget:
    """(clé, libellé) → rangée de boutons liés ; renvoie la clé choisie."""
    box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
    box.add_css_class("linked")
    box.set_halign(Gtk.Align.START)
    buttons: dict[str, Gtk.ToggleButton] = {}

    def select(key: str) -> None:
        for other_key, button in buttons.items():
            button.set_active(other_key == key)
        on_change(key)

    for index, (key, label) in enumerate(labels):
        button = Gtk.ToggleButton(label=label)
        button.set_active(index == 0)
        button.connect("toggled", lambda widget, k=key: select(k) if widget.get_active() else None)
        buttons[key] = button
        box.append(button)
    return box


def confirm_uninstall(window, plugin) -> None:
    """Confirmation de désinstallation (partagée par la fiche et les installés)."""
    dialog = Adw.AlertDialog(
        heading=T("dialog.uninstall.title", name=plugin.name),
        body=T("dialog.uninstall.body"),
    )
    check = Gtk.CheckButton(label=T("dialog.uninstall.remove_data"))
    dialog.set_extra_child(check)
    dialog.add_response("cancel", T("action.cancel"))
    dialog.add_response("uninstall", T("action.uninstall"))
    dialog.set_response_appearance("uninstall", Adw.ResponseAppearance.DESTRUCTIVE)
    dialog.set_close_response("cancel")
    dialog.set_default_response("cancel")

    def on_response(_dialog, response: str) -> None:
        if response != "uninstall":
            return
        remove_data = check.get_active()

        def task(journal):
            result = installer.uninstall(plugin, remove_data=remove_data, journal=journal)
            return result.ok, result.message

        def after(ok: bool, _message: str) -> None:
            if ok:
                window.pop_to_root()
                window.refresh_section()

        window.run_task(T("action.uninstall"), task, after)

    dialog.connect("response", on_response)
    dialog.present(window)

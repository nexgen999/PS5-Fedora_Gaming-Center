"""Composants d'interface partagés par les pages (Libadwaita)."""

from __future__ import annotations

import datetime as dt
import subprocess
import urllib.parse
from dataclasses import dataclass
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


def page(
    title: str,
    content: Gtk.Widget,
    subtitle: str = "",
    end_widgets: list[Gtk.Widget] | None = None,
) -> Adw.NavigationPage:
    """Page de navigation avec barre de titre : bouton retour et boutons de fenêtre.

    ``end_widgets`` place des widgets à droite de la barre de titre (recherche).
    """
    toolbar = Adw.ToolbarView()
    header = Adw.HeaderBar()
    # Boutons de fenêtre explicites : fermer, réduire et agrandir sont toujours
    # visibles, même quand la page de contenu change.
    controls = getattr(Gtk, "WindowControls", None)
    if controls is not None:
        header.set_show_start_title_buttons(False)
        header.set_show_end_title_buttons(False)
        header.pack_end(controls(side=Gtk.PackType.END))
    if subtitle:
        header.set_title_widget(Adw.WindowTitle(title=title, subtitle=subtitle))
    else:
        label = Gtk.Label(label=title)
        label.add_css_class("title")
        header.set_title_widget(label)
    for widget in end_widgets or []:
        header.pack_end(widget)
    toolbar.add_top_bar(header)
    toolbar.set_content(content)
    return Adw.NavigationPage(child=toolbar, title=title)


def pill(text: str, *classes: str) -> Gtk.Label:
    """Pastille arrondie pour l'état ou le format d'un logiciel."""
    label = Gtk.Label(label=text, valign=Gtk.Align.CENTER)
    label.add_css_class("emu-pill")
    for css in classes:
        if css:
            label.add_css_class(css)
    return label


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


def catalog_version_text(catalog) -> str:
    """Version compacte du catalogue et nombre d'entrées."""
    if catalog is None or not catalog.entries:
        return T("manager.catalog_never")
    version = catalog.catalog_version or T("manager.catalog_never")
    return T("manager.catalog_version_value", version=version, count=len(catalog.entries))


def catalog_state(catalog) -> tuple[str, str]:
    """(libellé, icône) de l'état du catalogue par rapport au dépôt."""
    origin = getattr(catalog, "origin", "")
    if origin == "remote":
        return T("manager.catalog_synced"), "emblem-ok-symbolic"
    if origin == "cache":
        return T("manager.catalog_offline"), "dialog-warning-symbolic"
    if origin == "bundled":
        return T("manager.catalog_bundled"), "dialog-information-symbolic"
    return T("manager.catalog_missing"), "dialog-warning-symbolic"


def fill_catalog_group(window, container) -> None:
    """Lignes d'état : version du catalogue, date, état et catalogue de secours."""
    catalog = window.catalog
    container.add(
        row(
            T("manager.catalog_version"),
            catalog_version_text(catalog),
            "emblem-documents-symbolic",
        )
    )
    container.add(
        row(
            T("manager.catalog_date"),
            human_date(catalog.generated_at),
            "document-open-recent-symbolic",
        )
    )
    state_text, state_icon = catalog_state(catalog)
    container.add(row(T("detail.state"), state_text, state_icon))
    checked = (
        human_date(catalog.checked_at)
        if catalog.checked_at
        else T("manager.catalog_checked_never")
    )
    container.add(
        row(T("manager.catalog_checked"), checked, "document-open-recent-symbolic")
    )
    backup = getattr(window, "catalog_backup", None)
    if backup is not None and backup.entries:
        backup_text = T(
            "manager.catalog_backup_value",
            version=backup.catalog_version or "—",
            date=human_date(backup.generated_at),
            count=len(backup.entries),
        )
    else:
        backup_text = T("manager.catalog_backup_none")
    container.add(
        row(T("manager.catalog_backup"), backup_text, "folder-recent-symbolic")
    )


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


@dataclass(frozen=True)
class InstallChoice:
    """Un téléchargement possible : format, version et source exacte."""

    key: str
    method: str
    source: str
    format_label: str
    version: str
    source_label: str


def _url_host(url: str) -> str:
    try:
        return (urllib.parse.urlparse(url).hostname or "").lower()
    except ValueError:
        return ""


def _upstream_source_label(plugin, asset: dict) -> str:
    host = _url_host(str(asset.get("upstream_url") or ""))
    if host in ("github.com", "www.github.com"):
        return T("download.source.github")
    if "flathub" in host:
        return T("download.source.flathub")
    if host:
        return f"{T('download.source.site')} — {host}"
    key = icons.source_key(plugin)
    return T(f"source.{key}") if key == "flathub" else T("download.source.site")


def install_choices(window, plugin) -> list[InstallChoice]:
    """Téléchargements possibles : GitHub, Flathub, notre dépôt ou le dépôt backup."""
    choices: list[InstallChoice] = []
    # Sans URL au catalogue, une source échouerait : on ne propose que ce qui
    # marche (Flatpak, ou le build upstream seul pour RetroArch).
    asset = window.catalog.asset(plugin.id) or {}
    version = window.catalog.version(plugin.id) or T("download.version_unknown")
    if plugin.mode in ("appimage", "archive", "rpm"):
        fmt = format_label(plugin)
        if asset.get("upstream_url"):
            choices.append(
                InstallChoice(
                    "upstream",
                    plugin.mode,
                    "upstream",
                    fmt,
                    version,
                    _upstream_source_label(plugin, asset),
                )
            )
        if asset.get("mirror_url"):
            choices.append(
                InstallChoice(
                    "mirror", plugin.mode, "mirror", fmt, version, T("download.source.our_repo")
                )
            )
        if asset.get("backup_url"):
            choices.append(
                InstallChoice(
                    "backup",
                    plugin.mode,
                    "backup",
                    fmt,
                    version,
                    T("download.source.backup_repo"),
                )
            )
    if plugin.flatpak_id:
        remote = plugin.flatpak_remote
        if remote:
            # Dépôt Flatpak alternatif (ex. FlatPark) : version du catalogue
            # ou rien, la source affichée est le nom du dépôt.
            flatpak_version = window.catalog.version(plugin.id) or T(
                "download.version_flatpak_remote"
            )
            flatpak_source = T("download.source.remote", name=remote[:1].upper() + remote[1:])
        else:
            flatpak_version = window.catalog.version(plugin.id) or T("download.version_flathub")
            flatpak_source = T("download.source.flathub")
        choices.append(
            InstallChoice(
                "flatpak",
                "flatpak",
                "mirror",
                T("format.flatpak"),
                flatpak_version,
                flatpak_source,
            )
        )
    return choices


def choice_title(choice: InstallChoice) -> str:
    return f"{choice.format_label} — {choice.version}"


class ProgressView:
    """Barre de progression d'une installation : téléchargement puis pose."""

    def __init__(self) -> None:
        self.group = group(T("detail.progress"))
        self.status = Gtk.Label(label=T("detail.waiting"), xalign=0, wrap=True)
        self.status.add_css_class("heading")
        self.detail = Gtk.Label(label="", xalign=0, wrap=True)
        self.detail.add_css_class("caption")
        self.detail.add_css_class("dim-label")
        self.bar = Gtk.ProgressBar(show_text=False)
        self.bar.set_margin_top(6)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        box.set_margin_top(10)
        box.set_margin_bottom(12)
        box.set_margin_start(12)
        box.set_margin_end(12)
        box.append(self.status)
        box.append(self.detail)
        box.append(self.bar)
        self.group.add(box)
        self.group.set_visible(False)
        self._timer = 0
        self._total: int | None = None

    def start(self, label: str) -> None:
        self.group.set_visible(True)
        self.status.set_label(label)
        self.detail.set_label("")
        self._total = None
        self.bar.set_fraction(0.0)
        if not self._timer:
            self._timer = GLib.timeout_add(120, self._pulse)

    def _pulse(self) -> bool:
        if self._total is None:
            self.bar.pulse()
        return True

    def update(self, done: int, total) -> None:
        self._total = int(total) if total else None
        if self._total:
            fraction = min(1.0, max(0.0, done / self._total))
            self.bar.set_fraction(fraction)
            self.detail.set_label(
                T(
                    "detail.download_size",
                    done=human_size(done),
                    total=human_size(self._total),
                    percent=int(fraction * 100),
                )
            )
            if done >= self._total:
                self.status.set_label(T("detail.installing"))
        else:
            self.detail.set_label(T("detail.download_count", done=human_size(done)))

    def finish(self, ok: bool, message: str) -> None:
        self._stop()
        self._total = None
        self.bar.set_fraction(1.0 if ok else 0.0)
        if message:
            self.status.set_label(message)
        self.detail.set_label("")

    def _stop(self) -> None:
        if self._timer:
            GLib.source_remove(self._timer)
            self._timer = 0


def install_menu(window, plugin, *, compact: bool = True) -> Gtk.Widget:
    """Bouton « Télécharger » avec le choix AppImage / miroir / Flatpak."""
    update = installer.needs_update(plugin, window.catalog)
    installed = installer.is_present(plugin)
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
    choices = install_choices(window, plugin)
    if not choices:
        box.append(Gtk.Label(label=T("download.unavailable"), css_classes=["dim-label"], margin_start=6, margin_end=6))
    for choice in choices:
        item = Gtk.Button()
        item.add_css_class("flat")
        item.set_halign(Gtk.Align.FILL)
        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=1)
        content.set_margin_top(4)
        content.set_margin_bottom(4)
        title = Gtk.Label(label=choice_title(choice), xalign=0)
        title.add_css_class("heading")
        title.set_ellipsize(Pango.EllipsizeMode.END)
        title.set_max_width_chars(36)
        content.append(title)
        source = Gtk.Label(label=choice.source_label, xalign=0)
        source.add_css_class("caption")
        source.add_css_class("dim-label")
        source.set_ellipsize(Pango.EllipsizeMode.END)
        source.set_max_width_chars(36)
        content.append(source)
        item.set_child(content)
        item.set_tooltip_text(f"{choice.format_label} — {choice.version} — {choice.source_label}")
        item.connect(
            "clicked",
            lambda _b, c=choice: (popover.popdown(), window.install_from(plugin, c.method, c.source)),
        )
        box.append(item)
    details = Gtk.Button(label=T("download.details"))
    details.add_css_class("flat")
    details.connect("clicked", lambda *_: (popover.popdown(), window.open_detail(plugin)))
    box.append(Gtk.Separator())
    box.append(details)

    popover.set_child(box)
    button.set_popover(popover)
    return button


def format_label(plugin) -> str:
    """Format de téléchargement : AppImage, archive, Flatpak, RPM…"""
    if plugin.mode == "flatpak":
        return T("format.flatpak")
    if plugin.mode == "archive":
        return T("format.archive")
    if plugin.mode == "rpm":
        return T("format.rpm")
    if plugin.mode == "script":
        return T("format.script")
    return T("format.appimage")


def source_chip(plugin) -> Gtk.Widget:
    """Logo + nom de la source (GitHub, Flathub, site officiel…)."""
    box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4, valign=Gtk.Align.CENTER)
    image = icons.source_widget(plugin, 14)
    if image is not None:
        box.append(image)
    label = Gtk.Label(label=T(f"source.{icons.source_key(plugin)}"))
    label.add_css_class("emu-source")
    box.append(label)
    box.set_tooltip_text(T("source.tooltip"))
    return box


def card(window, plugin) -> Gtk.Widget:
    """Carte du store : icône, nom, format, source, état et téléchargement."""
    installed = installer.is_present(plugin)
    update = installer.needs_update(plugin, window.catalog)
    available = window.catalog.version(plugin.id)
    current = installer.installed_version(plugin.id)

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

    icon = icons.widget(plugin, 44)
    icon.set_margin_start(2)
    icon.set_margin_top(2)
    top.append(icon)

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

    systems = " · ".join(plugin.systems[:3])
    if systems:
        meta = Gtk.Label(label=systems, xalign=0)
        meta.add_css_class("caption")
        meta.add_css_class("dim-label")
        meta.set_ellipsize(Pango.EllipsizeMode.END)
        text.append(meta)

    top.append(text)
    box.append(top)

    chips = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    chips.set_margin_start(14)
    chips.set_margin_end(14)
    chips.append(pill(format_label(plugin)))
    chips.append(source_chip(plugin))
    box.append(chips)

    footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    footer.set_margin_start(12)
    footer.set_margin_end(10)
    footer.set_margin_top(2)
    footer.set_margin_bottom(10)
    if update:
        footer.append(pill(T("state.update"), "update"))
    elif installed:
        footer.append(pill(T("state.installed"), "installed"))
    else:
        footer.append(pill(T("state.not_installed"), "muted"))

    version = current or available
    if version:
        version_label = Gtk.Label(label=version, xalign=0, valign=Gtk.Align.CENTER)
        version_label.add_css_class("caption")
        version_label.add_css_class("dim-label")
        version_label.set_ellipsize(Pango.EllipsizeMode.END)
        footer.append(version_label)
    footer.append(Gtk.Box(hexpand=True))
    if plugin.kind != "bios":
        footer.append(install_menu(window, plugin))
    box.append(footer)
    return box


def flow_grid(window, plugins: list) -> Gtk.FlowBox:
    flow = Gtk.FlowBox()
    # Sélection simple : c'est elle qui déclenche l'ouverture de la fiche.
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
    fill_flow(flow, window, plugins)
    return flow


def _on_child_activated(flow: Gtk.FlowBox, child: Gtk.FlowBoxChild) -> None:
    """Ouvre la fiche depuis la carte ; les boutons gardent leur action."""
    window = getattr(flow, "emu_window", None)
    plugin = getattr(child, "plugin", None)
    flow.unselect_all()
    if window is not None and plugin is not None:
        window.open_detail(plugin)


def fill_flow(flow: Gtk.FlowBox, window, plugins: list, empty_text: str = "") -> None:
    while flow.get_first_child() is not None:
        flow.remove(flow.get_first_child())
    if not plugins:
        empty = Gtk.Label(
            label=empty_text or T("store.empty"), margin_top=24, margin_bottom=24
        )
        empty.add_css_class("dim-label")
        child = Gtk.FlowBoxChild()
        # Un FlowBoxChild ne peut pas être vide : on emballe le message.
        wrapper = Gtk.Box(halign=Gtk.Align.CENTER)
        wrapper.append(empty)
        child.set_child(wrapper)
        flow.append(child)
        return
    flow.emu_window = window  # type: ignore[attr-defined]
    if not getattr(flow, "detail_bound", False):
        flow.connect("child-activated", _on_child_activated)
        flow.detail_bound = True  # type: ignore[attr-defined]
    for plugin in plugins:
        child = Gtk.FlowBoxChild()
        child.plugin = plugin  # type: ignore[attr-defined]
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

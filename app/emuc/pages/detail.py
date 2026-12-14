"""Fiche d'un logiciel : page d'installation et page d'informations."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import icons, installer, launcher  # noqa: E402
from ..i18n import T, _L  # noqa: E402
from . import common  # noqa: E402

KIND_KEYS = {
    "emulator": "kind.emulator",
    "frontend": "kind.frontend",
    "pcapp": "kind.pcapp",
    "tool": "kind.tool",
    "bios": "kind.bios",
}

FORMAT_ICONS = {
    "appimage": "application-x-executable-symbolic",
    "archive": "package-x-generic-symbolic",
    "flatpak": "system-software-install-symbolic",
    "rpm": "package-x-generic-symbolic",
}


def _body() -> Gtk.Box:
    """Colonne verticale des groupes de la fiche."""
    body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
    body.set_margin_top(18)
    body.set_margin_bottom(24)
    body.set_margin_start(18)
    body.set_margin_end(18)
    return body


def _center(body: Gtk.Widget) -> Gtk.Widget:
    """Colonne unique centrée : plus lisible que deux colonnes côte à côte."""
    clamp = Adw.Clamp(maximum_size=760, tightening_threshold=600)
    clamp.set_child(body)
    return clamp


def _scrolled(content: Gtk.Widget) -> Gtk.ScrolledWindow:
    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(content)
    return scroller


def build(window, plugin) -> Adw.NavigationPage:
    """Page d'installation : état, boutons de format et progression en direct."""
    installed = installer.is_present(plugin)
    current = installer.installed_version(plugin.id)
    available = window.catalog.version(plugin.id)
    update = installer.needs_update(plugin, window.catalog)

    body = _body()
    body.append(_hero(plugin, installed, update, window))

    progress = common.ProgressView()
    body.append(progress.group)

    body.append(_install_group(window, plugin, progress))

    if installed:
        actions = common.group(T("detail.actions"))
        launch_row = common.row(
            T("action.launch"), T("detail.launch_sub"), "media-playback-start-symbolic"
        )
        launch_row.add_suffix(
            common.suffix_button(
                "media-playback-start-symbolic",
                T("action.launch"),
                lambda: window.launch_plugin(plugin),
                suggested=True,
            )
        )
        actions.add(launch_row)

        uninstall_row = common.row(
            T("action.uninstall"), T("detail.uninstall_sub"), "user-trash-symbolic"
        )
        uninstall_row.add_suffix(
            common.suffix_button(
                "user-trash-symbolic",
                T("action.uninstall"),
                lambda: common.confirm_uninstall(window, plugin),
                destructive=True,
            )
        )
        actions.add(uninstall_row)
        body.append(actions)

    state_group = common.group(T("detail.state"))
    state_group.add(
        common.row(T("detail.version_installed"), current or T("state.not_installed"))
    )
    if installed:
        state_group.add(common.row(T("detail.method_used"), _method_label(installer.method_of(plugin))))
    state_group.add(
        common.row(T("detail.version_available"), available or T("collection.not_in_catalog"))
    )
    manifest = installer.read_manifest(plugin.id) or {}
    if manifest.get("installed_at"):
        state_group.add(common.row(T("detail.installed_at"), str(manifest["installed_at"])))
    body.append(state_group)

    folders = launcher.available_folders(plugin)
    if folders:
        folder_group = common.group(T("detail.folders"))
        for key, label_text, path in folders:
            folder_group.add(
                common.folder_row(path, label_text, lambda key=key: window.open_folder(plugin, key))
            )
        body.append(folder_group)

    return common.page(plugin.name, _scrolled(_center(body)), _short_subtitle(plugin))


def build_info(window, plugin) -> Adw.NavigationPage:
    """Page d'informations : liens, licence, détails techniques et BIOS."""
    installed = installer.is_present(plugin)
    update = installer.needs_update(plugin, window.catalog)

    body = _body()
    body.append(_hero(plugin, installed, update))

    if plugin.links:
        links_group = common.group(T("detail.links"), T("detail.links_hint"))
        for item in plugin.links:
            url = str(item.get("url") or "")
            if not url:
                continue
            label = _L(
                str(item.get("label") or url),
                str(item.get("label_en") or item.get("label") or url),
            )
            links_group.add(
                common.row(
                    label,
                    url,
                    "web-browser-symbolic",
                    activatable=True,
                    callback=lambda url=url: common.open_url(url),
                )
            )
        body.append(links_group)

    about = common.group(T("detail.about"))
    if plugin.publisher:
        about.add(common.row(T("detail.publisher"), plugin.publisher))
    if plugin.license:
        about.add(common.row(T("detail.license"), plugin.license))
    if plugin.systems:
        about.add(common.row(T("detail.systems"), ", ".join(plugin.systems)))
    if plugin.repo:
        about.add(
            common.row(
                T("detail.repo"),
                plugin.repo,
                "text-x-generic-symbolic",
                activatable=True,
                callback=lambda: common.open_url(f"https://github.com/{plugin.repo}"),
            )
        )
    if plugin.homepage:
        about.add(
            common.row(
                T("detail.homepage"),
                plugin.homepage,
                "web-browser-symbolic",
                activatable=True,
                callback=lambda: common.open_url(plugin.homepage),
            )
        )
    notes = window.catalog.entry(plugin.id).get("notes_url")
    if notes:
        about.add(
            common.row(
                T("detail.notes"),
                str(notes),
                "software-update-available-symbolic",
                activatable=True,
                callback=lambda: common.open_url(str(notes)),
            )
        )
    body.append(about)

    technical = common.group(T("detail.technical"))
    technical.add(common.row(T("detail.mode"), plugin.mode))
    if plugin.flatpak_id:
        technical.add(
            common.row(T("detail.flatpak"), plugin.flatpak_id, "system-software-install-symbolic")
        )
    technical.add(common.row(T("detail.plugin_version"), plugin.version or "—"))
    manifest = installer.read_manifest(plugin.id) or {}
    if manifest:
        technical.add(common.row(T("detail.file"), str(manifest.get("file") or "—")))
        technical.add(common.row(T("detail.size"), common.human_size(manifest.get("size"))))
        sha = str(manifest.get("sha256") or "")
        technical.add(common.row(T("detail.sha"), sha[:32] + "…" if sha else "—"))
        if manifest.get("source"):
            technical.add(
                common.row(
                    T("detail.downloaded_from"),
                    str(manifest["source"]),
                    "network-transmit-receive-symbolic",
                )
            )
    body.append(technical)

    bios_files = [item for item in (plugin.bios or {}).get("files") or [] if isinstance(item, dict)]
    if bios_files:
        bios_group = common.group(T("detail.bios"), plugin.bios_notes)
        for item in bios_files:
            bios_group.add(common.row(str(item.get("path") or ""), str(item.get("note") or "")))
        body.append(bios_group)

    return common.page(T("detail.info"), _scrolled(_center(body)), plugin.name)


def _install_group(window, plugin, progress) -> Gtk.Widget:
    """Un bouton par format disponible : AppImage, archive, Flatpak…"""
    group = common.group(T("detail.install"), T("detail.install_hint"))
    choices = (
        []
        if plugin.kind == "bios" or plugin.mode == "external"
        else common.install_choices(window, plugin)
    )
    if not choices:
        group.add(common.row(T("download.unavailable")))
        return group

    row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8, homogeneous=True)
    row.set_margin_top(10)
    row.set_margin_bottom(12)
    row.set_margin_start(12)
    row.set_margin_end(12)
    for _key, _label, method, source in choices:
        row.append(_method_button(window, plugin, method, source, progress))
    group.add(row)
    return group


def _method_button(window, plugin, method: str, source: str, progress) -> Gtk.Button:
    format_name = _format_name(plugin, method)
    source_name = T(f"source.{_source_key(plugin, method, source)}")
    label = T("detail.downloading_format", format=format_name)

    button = Gtk.Button()
    button.add_css_class("emu-method")
    button.set_tooltip_text(T("detail.download_tooltip", format=format_name, source=source_name))

    content = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    content.append(
        Gtk.Image.new_from_icon_name(FORMAT_ICONS.get(method, "folder-download-symbolic"))
    )
    text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=1)
    name_label = Gtk.Label(label=format_name, xalign=0)
    name_label.add_css_class("heading")
    text.append(name_label)
    source_label = Gtk.Label(label=source_name, xalign=0)
    source_label.add_css_class("caption")
    source_label.add_css_class("dim-label")
    text.append(source_label)
    content.append(text)
    button.set_child(content)

    def on_click(_button) -> None:
        progress.start(label)
        window.install_from(plugin, method, source, progress=progress)

    button.connect("clicked", on_click)
    return button


def _format_name(plugin, method: str) -> str:
    if method == "flatpak":
        return T("format.flatpak")
    if method == "archive":
        return T("format.archive")
    if method == "rpm":
        return T("format.rpm")
    if method == "script":
        return T("format.script")
    return T("format.appimage")


def _source_key(plugin, method: str, source: str) -> str:
    if method == "flatpak":
        return "flathub"
    if source == "upstream":
        return icons.source_key(plugin)
    return "mirror"


def _kind_label(plugin) -> str:
    key = KIND_KEYS.get(plugin.kind)
    return T(key) if key else plugin.kind.capitalize()


def _hero(plugin, installed: bool, update: bool, window=None) -> Gtk.Widget:
    """Icône, type, nom et pastilles d'état. Bouton « Informations » si demandé."""
    box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=18)
    box.add_css_class("card")
    box.set_margin_top(2)
    box.set_margin_start(2)
    box.set_margin_end(2)

    icon = icons.widget(plugin, 88)
    icon.set_margin_top(14)
    icon.set_margin_bottom(14)
    icon.set_margin_start(16)
    box.append(icon)

    text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3, hexpand=True)
    text.set_margin_top(14)
    text.set_margin_bottom(14)
    text.set_valign(Gtk.Align.CENTER)

    kind = Gtk.Label(label=_kind_label(plugin).upper(), xalign=0)
    kind.add_css_class("caption")
    kind.add_css_class("dim-label")
    text.append(kind)

    name = Gtk.Label(label=plugin.name, xalign=0, wrap=True)
    name.add_css_class("title-1")
    text.append(name)

    subtitle_text = _short_subtitle(plugin)
    if subtitle_text:
        subtitle = Gtk.Label(label=subtitle_text, xalign=0, wrap=True)
        subtitle.add_css_class("dim-label")
        text.append(subtitle)

    badges = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    badges.set_margin_top(6)
    if update:
        badges.append(common.pill(T("state.update"), "update"))
    elif installed:
        badges.append(common.pill(T("state.installed"), "installed"))
    else:
        badges.append(common.pill(T("state.not_installed"), "muted"))
    badges.append(common.pill(common.format_label(plugin)))
    badges.append(common.source_chip(plugin))
    text.append(badges)

    box.append(text)

    if window is not None:
        info_button = Gtk.Button(valign=Gtk.Align.CENTER, tooltip_text=T("detail.info"))
        info_button.add_css_class("flat")
        info_button.set_margin_end(12)
        content = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        content.append(Gtk.Image.new_from_icon_name("dialog-information-symbolic"))
        content.append(Gtk.Label(label=T("detail.info")))
        info_button.set_child(content)
        info_button.connect("clicked", lambda *_: window.open_info(plugin))
        box.append(info_button)

    return box


def _short_subtitle(plugin) -> str:
    parts = [plugin.publisher] if plugin.publisher else []
    if plugin.systems:
        parts.append(" · ".join(plugin.systems[:3]))
    return " · ".join(parts[:2])


def _method_label(method: str) -> str:
    return {
        "appimage": T("detail.method.appimage"),
        "archive": T("detail.method.archive"),
        "flatpak": T("detail.method.flatpak"),
        "rpm": T("detail.method.rpm"),
    }.get(method, method or "—")

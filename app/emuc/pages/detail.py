"""Page de détail d'un logiciel : actions, source, dossiers, détails techniques."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import installer, launcher  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def _column() -> Gtk.Box:
    column = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
    column.set_hexpand(True)
    column.set_valign(Gtk.Align.START)
    return column


def build(window, plugin) -> Adw.NavigationPage:
    installed = installer.is_present(plugin)
    current = installer.installed_version(plugin.id)
    available = window.catalog.version(plugin.id)
    update = installer.needs_update(plugin, window.catalog)
    manifest = installer.read_manifest(plugin.id) or {}
    method = installer.method_of(plugin)

    left = _column()
    right = _column()

    header = common.group()
    hero = common.row(plugin.name, _subtitle(plugin), _icon(plugin))
    hero.add_suffix(common.status_label(installed, update))
    header.add(hero)
    left.append(header)

    actions = common.group(T("detail.actions"))
    if plugin.kind != "bios" and plugin.mode not in ("external",):
        label = T("action.update") if update else T("action.install")
        install_row = common.row(label, T("detail.install_sub"), "folder-download-symbolic")
        install_row.add_suffix(common.install_menu(window, plugin, compact=False))
        actions.add(install_row)

    if installed:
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
    left.append(actions)

    source_group = common.group(T("detail.source"), T("detail.source_hint"))
    source = window.config.get("source", "mirror")
    source_row = common.row(T("detail.source_preferred"), T("detail.source_sub"))
    source_row.add_suffix(
        common.dropdown(
            [T("detail.source.mirror"), T("detail.source.upstream")],
            0 if source != "upstream" else 1,
            lambda index: window.set_config("source", "upstream" if index == 1 else "mirror"),
        )
    )
    source_group.add(source_row)
    left.append(source_group)

    state_group = common.group(T("detail.state"))
    state_group.add(
        common.row(T("detail.version_installed"), current or T("state.not_installed"))
    )
    if installed:
        state_group.add(common.row(T("detail.method_used"), _method_label(method)))
    state_group.add(
        common.row(
            T("detail.version_available"),
            available or T("collection.not_in_catalog"),
        )
    )
    if manifest.get("installed_at"):
        state_group.add(common.row(T("detail.installed_at"), str(manifest["installed_at"])))
    right.append(state_group)

    folders = launcher.available_folders(plugin)
    if folders:
        folder_group = common.group(T("detail.folders"))
        for key, label_text, path in folders:
            folder_group.add(
                common.folder_row(
                    path,
                    label_text,
                    lambda key=key: window.open_folder(plugin, key),
                )
            )
        left.append(folder_group)

    if plugin.bios:
        bios_group = common.group(T("detail.bios"), plugin.bios_notes)
        for item in plugin.bios.get("files") or []:
            if not isinstance(item, dict):
                continue
            bios_group.add(common.row(str(item.get("path") or ""), str(item.get("note") or "")))
        right.append(bios_group)

    technical = common.group(T("detail.technical"))
    technical.add(common.row(T("detail.mode"), plugin.mode))
    if plugin.flatpak_id:
        technical.add(
            common.row(T("detail.flatpak"), plugin.flatpak_id, "system-software-install-symbolic")
        )
    technical.add(common.row(T("detail.plugin_version"), plugin.version or "—"))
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
    right.append(technical)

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
    right.append(about)

    columns = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=18, homogeneous=True)
    columns.set_margin_top(14)
    columns.set_margin_bottom(24)
    columns.set_margin_start(18)
    columns.set_margin_end(18)
    columns.append(left)
    columns.append(right)

    scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scroller.set_child(columns)
    return common.page(plugin.name, scroller, _short_subtitle(plugin))


def _short_subtitle(plugin) -> str:
    parts = [plugin.publisher] if plugin.publisher else []
    if plugin.systems:
        parts.append(" · ".join(plugin.systems[:3]))
    return " · ".join(parts[:2])


def _subtitle(plugin) -> str:
    parts = [plugin.publisher] if plugin.publisher else []
    if plugin.systems:
        parts.append(" · ".join(plugin.systems))
    if plugin.description:
        parts.append(plugin.description)
    return " — ".join(parts[:2]) if len(parts) > 1 else (parts[0] if parts else "")


def _method_label(method: str) -> str:
    return {
        "appimage": T("detail.method.appimage"),
        "archive": T("detail.method.archive"),
        "flatpak": T("detail.method.flatpak"),
    }.get(method, method or "—")


def _icon(plugin) -> str:
    return {
        "emulator": "applications-games-symbolic",
        "frontend": "applications-multimedia-symbolic",
        "pcapp": "input-gaming-symbolic",
        "tool": "applications-utilities-symbolic",
        "bios": "drive-harddisk-symbolic",
    }.get(plugin.kind, "application-x-executable-symbolic")

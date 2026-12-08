"""Page de détail d'un logiciel : actions, source, dossiers, détails techniques."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, GLib, Gtk  # noqa: E402

from .. import installer, launcher  # noqa: E402
from ..i18n import T  # noqa: E402
from . import common  # noqa: E402


def build(window, plugin) -> Adw.NavigationPage:
    page = common.preferences_page()
    installed = installer.is_installed(plugin.id)
    current = installer.installed_version(plugin.id)
    available = window.catalog.version(plugin.id)
    update = installer.needs_update(plugin, window.catalog)
    manifest = installer.read_manifest(plugin.id) or {}

    # AppImage prioritaire ; Flatpak proposé en plus s'il existe sur Flathub.
    methods: list[str] = []
    if plugin.mode in ("appimage", "archive"):
        methods.append(plugin.mode)
    if plugin.flatpak_id:
        methods.append("flatpak")
    method = {"value": installer.installed_method(plugin.id) or plugin.mode}
    if method["value"] not in methods:
        method["value"] = methods[0] if methods else plugin.mode

    header = common.group()
    hero = common.row(plugin.name, _subtitle(plugin), _icon(plugin))
    hero.add_suffix(common.status_label(installed, update))
    header.add(hero)
    page.add(header)

    actions = common.group(T("detail.actions"))
    progress_row = common.row(T("detail.progress"), "", "folder-download-symbolic")
    progress = Gtk.ProgressBar(hexpand=True, valign=Gtk.Align.CENTER, show_text=True)
    progress_row.add_suffix(progress)
    progress_row.set_visible(False)

    def on_progress(done: int, total: int | None) -> None:
        def update_bar() -> None:
            if total:
                progress.set_fraction(min(done / total, 1.0))
                progress.set_text(f"{common.human_size(done)} / {common.human_size(total)}")
            else:
                progress.pulse()

        GLib.idle_add(update_bar)

    def install_action() -> None:
        if window.busy:
            window.toast(T("state.busy"))
            return
        source = window.config.get("source", "mirror")

        def task(journal):
            try:
                result = installer.install(
                    plugin,
                    window.catalog,
                    source=source,
                    method=method["value"],
                    journal=journal,
                    progress=on_progress,
                )
                return result.ok, result.message
            except installer.InstallError as exc:
                return False, str(exc)

        def after(ok: bool, _message: str) -> None:
            if ok:
                window.pop_to_root()
                window.refresh_section()
            else:
                progress_row.set_visible(False)

        progress_row.set_visible(True)
        window.run_task(T("action.update") if update else T("action.install"), task, after)

    if len(methods) > 1:
        method_row = common.row(
            T("detail.method"), T("detail.method_sub"), "application-x-executable-symbolic"
        )
        method_row.add_suffix(
            common.dropdown(
                [_method_label(item) for item in methods],
                methods.index(method["value"]),
                lambda index: method.update(value=methods[index]),
            )
        )
        actions.add(method_row)

    label = T("action.update") if update else T("action.install")
    install_row = common.row(label, T("detail.install_sub"), "folder-download-symbolic")
    install_row.add_suffix(common.text_button(label, install_action, suggested=True))
    actions.add(install_row)
    actions.add(progress_row)

    if installed:
        launch_row = common.row(T("action.launch"), T("detail.launch_sub"), "media-playback-start-symbolic")
        launch_row.add_suffix(
            common.suffix_button(
                "media-playback-start-symbolic",
                T("action.launch"),
                lambda: window.launch_plugin(plugin),
                suggested=True,
            )
        )
        actions.add(launch_row)

        uninstall_row = common.row(T("action.uninstall"), T("detail.uninstall_sub"), "user-trash-symbolic")
        uninstall_row.add_suffix(
            common.suffix_button(
                "user-trash-symbolic",
                T("action.uninstall"),
                lambda: _confirm_uninstall(window, plugin),
                destructive=True,
            )
        )
        actions.add(uninstall_row)
    page.add(actions)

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
    page.add(source_group)

    state_group = common.group(T("detail.state"))
    state_group.add(common.row(T("detail.version_installed"), current or T("state.not_installed")))
    if installed:
        state_group.add(
            common.row(T("detail.method_used"), _method_label(installer.installed_method(plugin.id)))
        )
    state_group.add(
        common.row(
            T("detail.version_available"),
            available or T("collection.not_in_catalog"),
        )
    )
    if manifest.get("installed_at"):
        state_group.add(common.row(T("detail.installed_at"), str(manifest["installed_at"])))
    page.add(state_group)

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
        page.add(folder_group)

    if plugin.bios:
        bios_group = common.group(T("detail.bios"), plugin.bios_notes)
        for item in plugin.bios.get("files") or []:
            if not isinstance(item, dict):
                continue
            bios_group.add(common.row(str(item.get("path") or ""), str(item.get("note") or "")))
        page.add(bios_group)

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
    page.add(technical)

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
    page.add(about)

    return Adw.NavigationPage(child=page, title=plugin.name)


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
        "tool": "applications-utilities-symbolic",
        "bios": "drive-harddisk-symbolic",
    }.get(plugin.kind, "application-x-executable-symbolic")


def _confirm_uninstall(window, plugin) -> None:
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

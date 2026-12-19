"""Fenêtre principale : barre latérale, navigation, journal et tâches en fond."""

from __future__ import annotations

import subprocess
import sys
import threading

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
gi.require_version("Gdk", "4.0")

from gi.repository import Adw, Gdk, GLib, Gtk  # noqa: E402

from . import catalog as catalog_module  # noqa: E402
from . import installer, i18n, launcher, paths, plugins as plugins_module, updater  # noqa: E402
from .i18n import T  # noqa: E402
from .journal import Journal  # noqa: E402
from .pages import (  # noqa: E402
    addons as addons_page,
    bios,
    changelog,
    collection,
    common,
    detail,
    home,
    installed as installed_page,
    journalpage,
    steam as steam_page,
    updates as updates_page,
)
from .sections import KIND_SECTIONS, SECTIONS  # noqa: E402


def _default_window_size() -> tuple[int, int]:
    """Fenêtre 16:9 dimensionnée pour l'écran (≈ 1280×720 sur un écran 1080p)."""
    try:
        display = Gdk.Display.get_default()
        monitor = display.get_monitors().get_item(0) if display is not None else None
        if monitor is not None:
            area = monitor.get_workarea()
            # Largeur généreuse : les pages de détail passent en deux colonnes.
            width = min(max(1200, int(area.width * 0.94)), 1800, area.width)
            height = int(width * 9 / 16)
            limit = int(area.height * 0.92)
            if height > limit:
                height = limit
                width = min(int(height * 16 / 9), area.width)
            return width, height
    except (AttributeError, TypeError):
        pass
    return 1360, 765


class MainWindow(Adw.ApplicationWindow):
    def __init__(self, application, config: dict, theme) -> None:
        width, height = _default_window_size()
        super().__init__(
            application=application,
            title=paths.APP_NAME,
            default_width=width,
            default_height=height,
        )
        self.config = config
        self.theme = theme
        self.journal = Journal()
        self.plugins = plugins_module.load()
        self.catalog = catalog_module.load()
        self.catalog_backup = catalog_module.load_backup()
        self.app_update = updater.AppUpdate()
        self.busy = False
        self.active_section = "home"
        self.sidebar_rows: dict[str, Adw.ActionRow] = {}
        self.updates_badge: Gtk.Label | None = None
        self.log_window = None
        self._auto_update_version = ""
        self._catalog_timer = 0
        self._catalog_sync_running = False

        self.spinner = Gtk.Spinner(valign=Gtk.Align.CENTER)
        self.overlay = Adw.ToastOverlay()
        self.split = Adw.NavigationSplitView()
        # Largeur juste ce qu'il faut pour les libellés, sans espace perdu.
        self.split.set_min_sidebar_width(205)
        self.split.set_max_sidebar_width(260)

        breakpoint = Adw.Breakpoint.new(Adw.BreakpointCondition.parse("max-width: 720sp"))
        breakpoint.add_setter(self.split, "collapsed", True)
        self.add_breakpoint(breakpoint)

        self.split.set_sidebar(self._build_sidebar())
        self.split.set_content(self._build_content())
        self.overlay.set_child(self.split)
        self.set_content(self.overlay)

        self._select_section("home")
        self._refresh_updates_indicator()
        # Le catalogue et les plugins se synchronisent toujours au lancement.
        self.start_background_checks()
        self.connect("close-request", self._on_window_close)

    # ------------------------------------------------------------------ sidebar

    def _build_sidebar(self) -> Adw.NavigationPage:
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)

        header = Adw.HeaderBar()
        # Les boutons de fenêtre (fermer, réduire, agrandir) restent dans la
        # barre de titre de la page de contenu, qui reçoit aussi le retour.
        header.set_show_end_title_buttons(False)
        header.set_show_start_title_buttons(False)

        # Logo de l'application puis nom court, pour gagner de la place.
        brand = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8, valign=Gtk.Align.CENTER)
        logo_file = paths.APP_DIR / "icons" / "128" / "emu-center.png"
        if logo_file.is_file():
            logo = Gtk.Image.new_from_file(str(logo_file))
            logo.set_pixel_size(24)
            brand.append(logo)
        self.header_title = Gtk.Label(label=paths.APP_SHORT, css_classes=["title"])
        brand.append(self.header_title)
        header.set_title_widget(brand)
        header.pack_start(self.spinner)
        box.append(header)

        self.sidebar_list = Gtk.ListBox(css_classes=["navigation-sidebar"])
        self.sidebar_list.set_selection_mode(Gtk.SelectionMode.SINGLE)
        self.sidebar_list.connect("row-activated", self._on_row_activated)

        previous_group = 1
        for section in SECTIONS:
            if section.group != previous_group:
                separator = Gtk.Separator(
                    orientation=Gtk.Orientation.HORIZONTAL,
                    valign=Gtk.Align.CENTER,
                    vexpand=False,
                )
                separator_row = Gtk.ListBoxRow(
                    selectable=False, activatable=False, focusable=False
                )
                separator_row.set_child(separator)
                separator_row.is_separator = True  # type: ignore[attr-defined]
                self.sidebar_list.append(separator_row)
                previous_group = section.group

            row = Adw.ActionRow(title=T(section.label_key) or section.id, activatable=True)
            row.add_prefix(Gtk.Image.new_from_icon_name(section.icon))
            row.section_id = section.id  # type: ignore[attr-defined]
            row.label_key = section.label_key  # type: ignore[attr-defined]
            if section.id == "updates":
                badge = Gtk.Label(valign=Gtk.Align.CENTER)
                badge.add_css_class("caption")
                badge.add_css_class("dim-label")
                row.add_suffix(badge)
                self.updates_badge = badge
            self.sidebar_rows[section.id] = row
            self.sidebar_list.append(row)

        scroll = Gtk.ScrolledWindow(child=self.sidebar_list, hexpand=True, vexpand=True)
        box.append(scroll)
        return Adw.NavigationPage(child=box, title=paths.APP_NAME)

    def _on_row_activated(self, _list_box, row: Gtk.ListBoxRow) -> None:
        section_id = getattr(row, "section_id", None)
        if section_id:
            self._select_section(section_id)
            self.split.set_show_content(True)

    # ------------------------------------------------------------------ content

    def _build_content(self) -> Adw.NavigationPage:
        self.nav = Adw.NavigationView()
        return Adw.NavigationPage(child=self.nav, title=paths.APP_NAME)

    def _build_section_page(self, section_id: str):
        if section_id in KIND_SECTIONS:
            return collection.build(
                self, KIND_SECTIONS[section_id], T(f"section.{section_id}")
            )
        if section_id == "home":
            return home.build(self)
        if section_id == "installed":
            return installed_page.build(self)
        if section_id == "updates":
            return updates_page.build(self)
        if section_id == "bios":
            return bios.build(self)
        if section_id == "steam":
            return steam_page.build(self)
        if section_id == "addons":
            return addons_page.build(self)
        if section_id == "journal":
            return journalpage.build(self)
        return home.build(self)

    def _select_section(self, section_id: str) -> None:
        self.active_section = section_id
        page = self._build_section_page(section_id)
        row = self.sidebar_rows.get(section_id)
        if row is not None:
            self.sidebar_list.select_row(row)
        self.nav.replace([page])

    def select_section(self, section_id: str) -> None:
        self._select_section(section_id)
        self.split.set_show_content(True)

    def refresh_section(self) -> None:
        self.plugins = plugins_module.load()
        self._refresh_updates_indicator()
        stack = self.nav.get_navigation_stack()
        if stack.get_n_items() <= 1:
            self._select_section(self.active_section)

    def updates_count(self) -> int:
        """Nombre de mises à jour disponibles : application + applications."""
        pending = updater.pending_updates(self.plugins, self.catalog)
        return len(pending) + (1 if self.app_update.available else 0)

    def _refresh_updates_indicator(self) -> None:
        """Affiche le menu Mises à jour seulement quand une mise à jour existe."""
        count = self.updates_count()
        row = self.sidebar_rows.get("updates")
        if row is not None:
            row.set_visible(count > 0)
        if self.updates_badge is not None:
            self.updates_badge.set_label(str(count))
            self.updates_badge.set_visible(count > 0)
        if self.active_section == "updates" and count == 0:
            self._select_section("installed")

    def preferred_source(self) -> str:
        source = str(self.config.get("source") or "mirror")
        return source if source in ("mirror", "backup", "upstream") else "mirror"

    def pop_to_root(self) -> None:
        while self.nav.get_navigation_stack().get_n_items() > 1:
            self.nav.pop()

    def open_detail(self, plugin) -> None:
        self.nav.push(detail.build(self, plugin))

    def open_steam(self, app_id: str) -> None:
        """Ouvre la fiche d'un plugin Steam et rafraîchit la grille au retour."""
        self.nav.push(steam_page.build_app(self, app_id))
        if not getattr(self, "_steam_popped_bound", False):
            self.nav.connect("popped", self._on_nav_popped)
            self._steam_popped_bound = True

    def open_steam_maintenance(self) -> None:
        """Ouvre l'entretien des plugins Steam : installer, désinstaller, relancer."""
        self.nav.push(steam_page.build_maintenance(self))
        if not getattr(self, "_steam_popped_bound", False):
            self.nav.connect("popped", self._on_nav_popped)
            self._steam_popped_bound = True

    def _on_nav_popped(self, view, _popped) -> None:
        if self.active_section != "steam":
            return
        if view.get_navigation_stack().get_n_items() <= 1:
            GLib.idle_add(self._refresh_steam_root)

    def _refresh_steam_root(self) -> bool:
        if self.active_section == "steam":
            self._select_section("steam")
        return False

    def open_info(self, plugin) -> None:
        self.nav.push(detail.build_info(self, plugin))

    def open_changelog(self) -> None:
        self.nav.push(changelog.build(self))

    def open_journal(self) -> None:
        """Page journal, empilée : elle garde la flèche de retour."""
        self.nav.push(journalpage.build(self))

    # ------------------------------------------------------------------ actions

    def toast(self, message: str) -> None:
        if not message:
            return
        toast = Adw.Toast(title=message, timeout=4)
        self.overlay.add_toast(toast)

    def run_task(self, title: str, task, on_done=None, progress=None) -> None:
        """Lance une tâche en fond.

        ``progress`` est la barre affichée dans la page : elle remplace la
        fenêtre de journal, et reçoit l'avancement du téléchargement.
        """
        if self.busy:
            self.toast(T("state.busy"))
            return
        self.busy = True
        self.spinner.start()
        if progress is None:
            self.open_log_window(title)

        def report(done: int, total) -> None:
            GLib.idle_add(progress.update, done, total)

        def worker() -> None:
            try:
                if progress is not None:
                    ok, message = task(self.journal, report)
                else:
                    ok, message = task(self.journal)
            except Exception as exc:  # noqa: BLE001 - remonté dans le journal et le toast
                self.journal.emit(str(exc), "error")
                ok, message = False, str(exc)
            GLib.idle_add(self._finish_task, ok, message, on_done, progress)

        threading.Thread(target=worker, daemon=True).start()

    def _finish_task(self, ok: bool, message: str, on_done, progress=None) -> bool:
        self.busy = False
        self.spinner.stop()
        self.toast(message)
        if progress is not None:
            try:
                progress.finish(ok, message)
            except Exception as exc:  # noqa: BLE001
                self.journal.emit(str(exc), "error")
        if on_done:
            try:
                on_done(ok, message)
            except Exception as exc:  # noqa: BLE001
                self.journal.emit(str(exc), "error")
        return False

    def open_log_window(self, title: str | None = None) -> None:
        if self.log_window is not None:
            self.log_window.present()
            return
        self.log_window = common.LogWindow(self, self.journal, title or T("journal.title"))
        self.log_window.connect("destroy", self._on_log_destroyed)
        self.log_window.present()

    def _on_log_destroyed(self, *_args) -> None:
        self.log_window = None

    def clear_journal(self) -> None:
        self.journal.clear()
        self.refresh_section()

    def set_config(self, key: str, value) -> None:
        self.config[key] = value
        paths.save_config(self.config)
        # Apparence : appliqué tout de suite, sans redémarrer.
        if key in {"theme", "accent", "animations"}:
            self.theme.apply(self.config)

    def set_language(self, code: str) -> None:
        i18n.set_language(code)
        self.set_config("language", code)
        self._apply_language()

    def _apply_language(self) -> None:
        self.header_title.set_label(paths.APP_SHORT)
        for section in SECTIONS:
            row = self.sidebar_rows.get(section.id)
            if row is not None:
                row.set_title(T(section.label_key) or section.id)
        self._select_section(self.active_section)

    # ------------------------------------------------------------------ plugins

    def install_from(
        self, plugin, method: str | None = None, source: str = "mirror", progress=None
    ) -> None:
        """Installe depuis la source et la méthode choisies (AppImage, Flatpak, miroir)."""

        def task(journal, report):
            try:
                result = installer.install(
                    plugin,
                    self.catalog,
                    source=source,
                    method=method,
                    journal=journal,
                    progress=report,
                )
                return result.ok, result.message
            except installer.InstallError as exc:
                return False, str(exc)

        def after(ok: bool, _message: str) -> None:
            if ok:
                self.pop_to_root()
                self.refresh_section()

        self.run_task(T("action.download"), task, after, progress=progress)

    def quick_install(self, plugin) -> None:
        self.install_from(plugin, plugin.mode, self.preferred_source())

    def launch_plugin(self, plugin) -> None:
        ok, message = launcher.launch(plugin)
        self.toast(message)

    def open_folder(self, plugin, key: str) -> None:
        ok, message = launcher.open_folder(plugin, key)
        if not ok:
            self.toast(message)

    def update_all(self, pending) -> None:
        if not pending:
            self.toast(T("manager.pending_none"))
            return
        source = self.preferred_source()

        def task(journal):
            successes = 0
            failures: list[str] = []
            for plugin, _current, _available in pending:
                try:
                    result = installer.install(plugin, self.catalog, source=source, journal=journal)
                    if result.ok:
                        successes += 1
                    else:
                        failures.append(plugin.name)
                except installer.InstallError as exc:
                    journal.emit(f"{plugin.name} : {exc}", "error")
                    failures.append(plugin.name)
            if not failures:
                return True, T("home.update_done", count=successes)
            return False, T("home.update_partial", count=successes, failed=len(failures))

        self.run_task(T("action.update_all"), task, lambda *_: self.refresh_section())

    # ------------------------------------------------------------------ manager

    def check_app_update(self) -> None:
        def task(journal):
            self.app_update = updater.check(journal)
            if self.app_update.error:
                return False, self.app_update.error
            if self.app_update.available:
                return True, T("manager.update_found", version=self.app_update.version)
            return True, T("manager.up_to_date")

        self.run_task(T("manager.check"), task, lambda *_: self.refresh_section())

    def update_app(self, progress=None) -> None:
        def task(journal, report=None):
            return updater.apply(journal, progress=report)

        def after(ok: bool, _message: str) -> None:
            if ok:
                GLib.timeout_add(1500, self.restart_application)

        self.run_task(T("manager.update_app"), task, after, progress=progress)

    def confirm_uninstall_self(self) -> None:
        dialog = Adw.AlertDialog(
            heading=T("dialog.uninstall_self.title"),
            body=T("dialog.uninstall_self.body"),
        )
        dialog.add_response("cancel", T("action.cancel"))
        dialog.add_response("uninstall", T("action.uninstall"))
        dialog.set_response_appearance("uninstall", Adw.ResponseAppearance.DESTRUCTIVE)
        dialog.set_close_response("cancel")
        dialog.set_default_response("cancel")

        def on_response(_dialog, response: str) -> None:
            if response != "uninstall":
                return

            def task(_journal):
                return updater.uninstall_self()

            def after(ok: bool, _message: str) -> None:
                if ok:
                    self.get_application().quit()

            self.run_task(T("action.uninstall"), task, after)

        dialog.connect("response", on_response)
        dialog.present(self)

    def refresh_catalog(self) -> None:
        def task(journal):
            self.catalog = catalog_module.refresh(journal)
            return True, T("manager.catalog_refreshed")

        def after(ok: bool, _message: str) -> None:
            if ok:
                self._apply_catalog(self.catalog)
            self.refresh_section()

        self.run_task(T("manager.refresh_catalog"), task, after)

    def refresh_plugins(self) -> None:
        def task(journal):
            updated = plugins_module.refresh(journal)
            return True, T("manager.plugins_refreshed", count=updated)

        self.run_task(T("manager.refresh_plugins"), task, lambda *_: self.refresh_section())

    def _apply_catalog(self, catalog) -> None:
        """Adopte le catalogue actualisé et relit sa copie de secours."""
        self.catalog = catalog
        self.catalog_backup = catalog_module.load_backup()

    def _on_window_close(self, *_args) -> bool:
        if self._catalog_timer:
            GLib.source_remove(self._catalog_timer)
            self._catalog_timer = 0
        return False

    def start_background_checks(self) -> None:
        """Synchronise catalogue et plugins au lancement, puis toutes les 6 h."""
        check_app = bool(self.config.get("check_updates", True))

        def worker() -> None:
            catalog = catalog_module.refresh(self.journal)
            plugins_module.refresh(self.journal)
            app_update = updater.check(self.journal) if check_app else None
            GLib.idle_add(self._finish_background_checks, catalog, app_update)

        threading.Thread(target=worker, daemon=True).start()
        if not self._catalog_timer:
            self._catalog_timer = GLib.timeout_add_seconds(
                catalog_module.REFRESH_INTERVAL, self._on_catalog_timer
            )

    def _finish_background_checks(self, catalog, app_update) -> bool:
        self._apply_catalog(catalog)
        if app_update is not None:
            self.app_update = app_update
        self.refresh_section()
        if self.app_update.available and self.config.get("auto_update", True):
            self._auto_update_once()
        return False

    def _on_catalog_timer(self) -> bool:
        """Toutes les 6 heures : actualisation silencieuse en arrière-plan."""
        self._sync_catalogs_in_background()
        return True

    def _sync_catalogs_in_background(self) -> None:
        if self._catalog_sync_running:
            return
        self._catalog_sync_running = True

        def worker() -> None:
            catalog = catalog_module.refresh(self.journal)
            plugins_module.refresh(self.journal)
            GLib.idle_add(self._finish_catalog_sync, catalog)

        threading.Thread(target=worker, daemon=True).start()

    def _finish_catalog_sync(self, catalog) -> bool:
        self._catalog_sync_running = False
        self._apply_catalog(catalog)
        self.refresh_section()
        return False

    def _auto_update_once(self) -> bool:
        """Une seule mise à jour automatique par version et par session."""
        version = self.app_update.version
        if not version or self._auto_update_version == version:
            return False
        self._auto_update_version = version
        self.auto_update(version)
        return False

    def auto_update(self, version: str) -> None:
        """Installe la nouvelle version en arrière-plan, sans fenêtre de journal."""
        self.toast(T("state.updating", version=version))

        def worker() -> None:
            try:
                ok, message = updater.apply(self.journal)
            except Exception as exc:  # noqa: BLE001 - remonté dans un toast
                self.journal.emit(str(exc), "error")
                ok, message = False, str(exc)
            GLib.idle_add(self._finish_auto_update, ok, message)

        threading.Thread(target=worker, daemon=True).start()

    def _finish_auto_update(self, ok: bool, message: str) -> bool:
        self.toast(message)
        if ok:
            GLib.timeout_add(1800, self.restart_application)
        return False

    def restart_application(self) -> bool:
        """Ferme l'application et démarre la version qui vient d'être installée."""
        launcher = paths.APP_DIR / "emu-center"
        command = [sys.executable, str(launcher)] if launcher.is_file() else [str(launcher)]
        try:
            subprocess.Popen(
                command,
                start_new_session=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        except OSError:
            pass
        self.get_application().quit()
        return False


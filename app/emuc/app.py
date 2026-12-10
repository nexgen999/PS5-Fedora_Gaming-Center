"""Point d'entrée GTK4 / Libadwaita d'Emu Center."""

from __future__ import annotations

import argparse
import sys

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gio, Gtk  # noqa: E402

from . import i18n, paths  # noqa: E402
from .theme import ThemeSync  # noqa: E402
from .window import MainWindow  # noqa: E402


class EmuCenterApplication(Adw.Application):
    def __init__(self) -> None:
        super().__init__(
            application_id=paths.APP_ID,
            flags=Gio.ApplicationFlags.DEFAULT_FLAGS,
        )
        self.window: MainWindow | None = None

    def do_activate(self) -> None:  # noqa: N802 - API GTK
        paths.ensure_dirs()
        config = paths.load_config()
        i18n.set_language(str(config.get("language") or "fr"))
        theme = ThemeSync()
        theme.apply(config)
        try:
            Gtk.Window.set_default_icon_name("emu-center")
        except AttributeError:  # GTK sans icône par défaut
            pass
        if self.window is None:
            self.window = MainWindow(self, config, theme)
        self.window.present()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="emu-center",
        description="Installer et gérer les émulateurs, front-ends, BIOS et utilitaires.",
    )
    parser.add_argument("--version", action="store_true", help="affiche la version et quitte")
    args, remaining = parser.parse_known_args(argv)

    if args.version:
        print(paths.APP_VERSION)
        return 0

    application = EmuCenterApplication()
    return application.run([sys.argv[0], *remaining])

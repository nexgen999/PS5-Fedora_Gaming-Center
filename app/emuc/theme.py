"""Synchronisation de l'accentuation et du mode clair/sombre avec GNOME."""

from __future__ import annotations

import subprocess

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gdk, Gtk  # noqa: E402

# Couleurs d'accent GNOME (accent-color) : (fond, survol).
ACCENTS: dict[str, tuple[str, str]] = {
    "blue": ("#3584e4", "#1c71d8"),
    "teal": ("#2190a4", "#19788a"),
    "green": ("#3a944a", "#2f7d3d"),
    "yellow": ("#c88800", "#a87300"),
    "orange": ("#ed5b00", "#d14f00"),
    "red": ("#e62d42", "#c6263a"),
    "pink": ("#d56199", "#bc5288"),
    "purple": ("#9141ac", "#7d3995"),
    "slate": ("#6f8396", "#5f7284"),
}

# Styles propres à l'application : pastilles d'état et de format.
APP_CSS = """
.emu-pill {
    border-radius: 999px;
    padding: 1px 9px;
    font-size: smaller;
    background-color: alpha(@window_fg_color, 0.08);
}
.emu-pill.installed {
    background-color: alpha(@accent_bg_color, 0.20);
    color: @accent_color;
}
.emu-pill.update {
    background-color: alpha(#e5a50a, 0.22);
}
.emu-pill.muted {
    color: alpha(@window_fg_color, 0.55);
}
.emu-method {
    padding: 10px 14px;
}
.emu-method image {
    -gtk-icon-size: 20px;
    opacity: 0.85;
}
.emu-source {
    font-size: smaller;
    color: alpha(@window_fg_color, 0.6);
}
.emu-release {
    font-size: 1.15em;
    font-weight: 700;
}
.emu-release-card {
    padding: 14px 16px;
}
.emu-bullet {
    font-size: smaller;
}
"""


def _gsettings(schema: str, key: str) -> str:
    try:
        result = subprocess.run(
            ["gsettings", "get", schema, key],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout.strip().strip("'\"") if result.returncode == 0 else ""


class ThemeSync:
    """Aligne l'application sur les réglages GNOME, même lancée via pkexec."""

    def __init__(self) -> None:
        self.style_manager = Adw.StyleManager.get_default()
        self._provider: Gtk.CssProvider | None = None
        self._app_provider: Gtk.CssProvider | None = None

    def apply(self) -> None:
        scheme = _gsettings("org.gnome.desktop.interface", "color-scheme")
        if scheme == "prefer-dark":
            self.style_manager.set_color_scheme(Adw.ColorScheme.PREFER_DARK)
        elif scheme == "prefer-light":
            self.style_manager.set_color_scheme(Adw.ColorScheme.PREFER_LIGHT)
        else:
            self.style_manager.set_color_scheme(Adw.ColorScheme.DEFAULT)

        accent = _gsettings("org.gnome.desktop.interface", "accent-color") or "blue"
        base, hover = ACCENTS.get(accent, ACCENTS["blue"])
        css = f"""
        @define-color accent_bg_color {base};
        @define-color accent_color {base};
        @define-color accent_fg_color #ffffff;
        @define-color accent_hover_color {hover};
        """
        display = Gdk.Display.get_default()
        if display is None:
            return
        self._provider = self._load(display, self._provider, css)
        self._app_provider = self._load(display, self._app_provider, APP_CSS)

    @staticmethod
    def _load(
        display: Gdk.Display, provider: Gtk.CssProvider | None, css: str
    ) -> Gtk.CssProvider:
        if provider is None:
            provider = Gtk.CssProvider()
            try:
                provider.load_from_string(css)
            except AttributeError:  # GTK < 4.12
                provider.load_from_data(css.encode("utf-8"))
            Gtk.StyleContext.add_provider_for_display(
                display, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
            )
            return provider
        try:
            provider.load_from_string(css)
        except AttributeError:
            provider.load_from_data(css.encode("utf-8"))
        return provider

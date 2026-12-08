"""Icônes des logiciels : PNG du dépôt (plugins/icons) ou avatar d'initiales."""

from __future__ import annotations

from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from . import paths  # noqa: E402


def icon_path(plugin) -> Path | None:
    """PNG embarqué (plugins/icons/<id>.png) ou icône mise en cache."""
    for base in (
        paths.baseline_plugins_dir() / "icons",
        paths.CACHE_DIR / "icons",
    ):
        candidate = base / f"{plugin.id}.png"
        if candidate.is_file():
            return candidate
    return None


def widget(plugin, size: int = 48) -> Gtk.Widget:
    """Image si une icône est disponible, sinon avatar avec les initiales."""
    path = icon_path(plugin)
    if path is not None:
        image = Gtk.Image.new_from_file(str(path))
        image.set_pixel_size(size)
        image.set_valign(Gtk.Align.CENTER)
        return image

    initials = "".join(word[0] for word in plugin.name.split()[:2]).upper()
    avatar = Adw.Avatar(
        text=initials or "?", size=size, show_initials=True, valign=Gtk.Align.CENTER
    )
    return avatar

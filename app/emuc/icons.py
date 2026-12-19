"""Icônes des logiciels : PNG du dépôt (plugins/icons) ou avatar d'initiales."""

from __future__ import annotations

from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
gi.require_version("GdkPixbuf", "2.0")

from gi.repository import Adw, GdkPixbuf, Gtk  # noqa: E402

from . import paths  # noqa: E402

# Logos de la source de téléchargement (SVG embarqués, gris neutre).
SOURCE_LOGOS = {
    "github": "github.svg",
    "flathub": "flathub.svg",
}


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


def source_key(plugin) -> str:
    """Source principale : ``github``, ``gitlab``, ``flathub``, ``site`` ou ``mirror``."""
    forced = getattr(plugin, "forced_source", None)
    if forced:
        return forced
    if plugin.mode == "flatpak":
        return "flathub"
    if plugin.repo:
        return "github"
    if plugin.flatpak_id:
        return "flathub"
    if plugin.homepage:
        return "site"
    return "mirror"


def _drawable(path: Path, size: int) -> Gtk.Widget | None:
    """Charge un SVG (via GdkPixbuf) ou un PNG, redimensionné à ``size``."""
    try:
        pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(str(path), size, size, True)
    except Exception:  # noqa: BLE001 - logo absent ou format non pris en charge
        return None
    image = Gtk.Image.new_from_pixbuf(pixbuf)
    image.set_valign(Gtk.Align.CENTER)
    return image


def source_widget(plugin, size: int = 14) -> Gtk.Widget | None:
    """Petit logo de la source (GitHub, Flathub…) ou icône symbolique de repli."""
    logo = SOURCE_LOGOS.get(source_key(plugin))
    if logo:
        image = _drawable(paths.APP_DIR / "icons" / "sources" / logo, size)
        if image is not None:
            return image
    fallback = {
        "site": "web-browser-symbolic",
        "mirror": "folder-remote-symbolic",
        "gitlab": "folder-remote-symbolic",
    }.get(source_key(plugin))
    if fallback:
        image = Gtk.Image.new_from_icon_name(fallback)
        image.set_pixel_size(size)
        image.set_valign(Gtk.Align.CENTER)
        return image
    return None

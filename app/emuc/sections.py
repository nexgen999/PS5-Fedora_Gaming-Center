"""Registre des sections affichées dans la barre latérale."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Section:
    id: str
    icon: str
    label_key: str
    group: int


SECTIONS: list[Section] = [
    Section("home", "go-home-symbolic", "section.home", 1),
    Section("store", "starred-symbolic", "section.store", 1),
    Section("installed", "system-software-install-symbolic", "section.installed", 1),
    Section("emulators", "applications-games-symbolic", "section.emulators", 2),
    Section("frontends", "applications-multimedia-symbolic", "section.frontends", 2),
    Section("pcapps", "input-gaming-symbolic", "section.pcapps", 2),
    Section("bios", "drive-harddisk-symbolic", "section.bios", 2),
    Section("tools", "applications-utilities-symbolic", "section.tools", 2),
    Section("addons", "application-x-addon-symbolic", "section.addons", 3),
    Section("journal", "utilities-terminal-symbolic", "section.journal", 3),
]

KIND_SECTIONS = {
    "emulators": "emulator",
    "frontends": "frontend",
    "tools": "tool",
    "pcapps": "pcapp",
}

# Familles proposées en filtres dans la section Émulateurs.
EMULATOR_FAMILIES = ["sony", "nintendo", "sega", "microsoft", "neogeo", "arcade", "multi"]

# Sous-groupes de la section « Applications PC / Gaming » :
# (clé, clé de traduction, identifiants des logiciels).
PCAPP_GROUPS: list[tuple[str, str, tuple[str, ...]]] = [
    (
        "frontends",
        "pcapps.frontends",
        ("universe", "lutris", "heroic", "fightcade", "quiver", "recomplauncher"),
    ),
    ("launchers", "pcapps.launchers", ("steam", "epic-games", "itch", "minigalaxy")),
    ("proton", "pcapps.proton", ("protonup-qt", "protonplus")),
]
PCAPP_OTHERS_KEY = "pcapps.others"


def pcapp_group(plugin_id: str) -> str:
    """Groupe d'un logiciel PC : front-end, launcher, proton ou autres."""
    for key, _label, ids in PCAPP_GROUPS:
        if plugin_id in ids:
            return key
    return "others"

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
    Section("emulators", "applications-games-symbolic", "section.emulators", 2),
    Section("frontends", "applications-multimedia-symbolic", "section.frontends", 2),
    Section("bios", "drive-harddisk-symbolic", "section.bios", 2),
    Section("tools", "applications-utilities-symbolic", "section.tools", 2),
    Section("manager", "system-software-update-symbolic", "section.manager", 3),
    Section("journal", "utilities-terminal-symbolic", "section.journal", 3),
    Section("about", "help-about-symbolic", "section.about", 3),
]

KIND_SECTIONS = {
    "emulators": "emulator",
    "frontends": "frontend",
    "tools": "tool",
}

---
title: Inventory
---

# Inventory of the catalogue

This page lists every entry of the application, by category. For each entry the table gives the system, the installation format and the available sources.

## Legend

| Column | Meaning |
| --- | --- |
| Format | Type of download: AppImage, Flatpak, RPM, archive (tar.gz, tar.xz, zip). |
| Flathub | A Flatpak package exists on Flathub. |
| Upstream | The project publishes the file on GitHub or on its own site. |
| Our mirror | The file is copied into the `latest` and `backup` releases of the project. |
| Icon | The entry has its own 128×128 PNG icon. |

A `—` means the source does not exist for this entry. The version comes from `catalog/index.json`. The mirror link goes to the `latest` release of the project.

## Summary

| Category | Entries | Mirror | Flatpak | No icon |
| --- | :---: | :---: | :---: | :---: |
| Sony | 8 | 6 | 6 | 0 |
| Nintendo | 29 | 18 | 17 | 0 |
| Sega | 8 | 6 | 3 | 0 |
| Microsoft | 4 | 4 | 1 | 0 |
| Arcade | 4 | 3 | 2 | 0 |
| Multi-system | 3 | 1 | 3 | 0 |
| Front-ends | 13 | 9 | 4 | 0 |
| PC / Gaming | 24 | 11 | 17 | 0 |
| Utilities | 12 | 7 | 5 | 3 |
| BIOS | 3 | 0 | 0 | 3 |
| Other | 8 | 0 | 8 | 0 |
| **Total** | **116** | **65** | **66** | **6** |

## Sony

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **RPCS3**<br><small>Open-source PlayStation 3 emulator.</small> | PS3 | AppImage | `build-291cea…2026-12-20` | [Flathub](https://flathub.org/apps/net.rpcs3.RPCS3) | [GitHub](https://github.com/RPCS3/rpcs3-binaries-linux) | [84 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/rpcs3-v0.0.44-20781-291ceaf0_linux64.AppImage) | ✅ |
| **PCSX2**<br><small>PlayStation 2 emulator.</small> | PS2 | AppImage | `v2.8.2` | [Flathub](https://flathub.org/apps/net.pcsx2.PCSX2) | [GitHub](https://github.com/PCSX2/pcsx2) | [60 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/pcsx2-v2.8.2-linux-appimage-x64-Qt.AppImage) | ✅ |
| **pcsx2x6**<br><small>PCSX2 fork for Namco System 246 and System 256 arcade hardware.</small> | Arcade, PS2 | AppImage | `v0.3.0` | — | [GitHub](https://github.com/PS2Homebrew-arcade/pcsx2x6) | [63 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/pcsx2x6-v0.3.0-linux-appimage-x64-Qt.AppImage) | ✅ |
| **DuckStation**<br><small>Modern, accurate PlayStation 1 emulator.</small> | PS1 | AppImage | `latest-2026-12-18` | [Flathub](https://flathub.org/apps/org.duckstation.DuckStation) | [GitHub](https://github.com/stenzek/duckstation) | [97 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/DuckStation-x64.AppImage) | ✅ |
| **PPSSPP**<br><small>PlayStation Portable emulator.</small> | PSP | AppImage | `v2.0.1` | [Flathub](https://flathub.org/apps/org.ppsspp.PPSSPP) | [GitHub](https://github.com/hrydgard/ppsspp) | [61 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/PPSSPP-v2.0.1-anylinux-x86_64.AppImage) | ✅ |
| **Vita3K**<br><small>PlayStation Vita emulator.</small> | PS Vita | AppImage | `continuous-2026-12-20` | — | [GitHub](https://github.com/Vita3K/Vita3K) | [91 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Vita3K-x86_64.AppImage) | ✅ |
| **shadPS4**<br><small>PlayStation 4 emulator (actively developed).</small> | PS4 | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.shadps4.shadPS4) | [Site](https://shadps4.net/) | — | ✅ |
| **Play!**<br><small>Alternative PlayStation 2 emulator.</small> | PS2 | Flatpak | `—` | [Flathub](https://flathub.org/apps/org.purei.Play) | [Site](https://purei.org/) | — | ✅ |

## Nintendo

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Dolphin**<br><small>GameCube and Wii emulator.</small> | GameCube, Wii | AppImage | `2609b` | [Flathub](https://flathub.org/apps/org.DolphinEmu.dolphin-emu) | [GitHub](https://github.com/dolphin-emu/dolphin) | [100 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/dolphin-2609b-x64.AppImage) | ✅ |
| **Cemu**<br><small>Wii U emulator.</small> | Wii U | AppImage | `v2.6` | [Flathub](https://flathub.org/apps/info.cemu.Cemu) | [GitHub](https://github.com/cemu-project/Cemu) | [61 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Cemu-2.6-x86_64.AppImage) | ✅ |
| **melonDS**<br><small>Nintendo DS emulator.</small> | Nintendo DS | Archive (zip) | `1.1` | [Flathub](https://flathub.org/apps/net.kuribo64.melonDS) | [GitHub](https://github.com/melonDS-emu/melonDS) | [34 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/melonDS-1.1-appimage-x86_64.zip) | ✅ |
| **Azahar**<br><small>Nintendo 3DS emulator (Citra successor).</small> | Nintendo 3DS | AppImage | `2127.1.1` | [Flathub](https://flathub.org/apps/org.azahar_emu.Azahar) | [GitHub](https://github.com/azahar-emu/azahar) | [136 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/azahar.AppImage) | ✅ |
| **AzaharPlus**<br><small>Azahar fork (Nintendo 3DS) with extra features.</small> | Nintendo 3DS | AppImage | `AZAHAR_PLUS_2127_1_A` | — | [GitHub](https://github.com/AzaharPlus/AzaharPlus) | [192 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/azaharplus-2127.1-A-linux.AppImage) | ✅ |
| **Hades**<br><small>Game Boy Advance emulator.</small> | Game Boy Advance | AppImage | `v1.2.1` | — | [GitHub](https://github.com/hades-emu/Hades) | [34 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/hades-1.2.1-linux-x64.appimage) | ✅ |
| **Eden (stable)**<br><small>Nintendo Switch emulator (Yuzu fork), stable build.</small> | Nintendo Switch | AppImage | `v0.2.1` | [Flathub](https://flathub.org/apps/dev.eden_emu.eden) | [GitHub](https://github.com/eden-emu/eden) | [69 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Eden-Linux-v0.2.1-amd64-clang-pgo.AppImage) | ✅ |
| **Eden (nightly)**<br><small>Nintendo Switch emulator, nightly builds (bleeding edge).</small> | Nintendo Switch | AppImage | `v1797714445.…2026-12-20` | — | [GitHub](https://github.com/eden-ci/nightly) | [68 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Eden-Linux-8aeb5cdd3d-amd64-clang-pgo.AppImage) | ✅ |
| **nxemu (stable)**<br><small>Nintendo Switch emulator, stable build from the official site.</small> | Nintendo Switch | AppImage | `0.8.0-1152` | — | [Site](https://www.nxemu.com/) | [22 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/nxemu-0-8-0-1152-0ea97fb8-appimage) | ✅ |
| **nxemu (dev)**<br><small>Nintendo Switch emulator, development build (bleeding edge).</small> | Nintendo Switch | AppImage | `0.9.0-dev-1185` | — | [Site](https://www.nxemu.com/downloads.html) | [22 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/nxemu-dev-0-9-0-1185-b30a678b-appimage) | ✅ |
| **Ryubing (Ryujinx)**<br><small>Nintendo Switch emulator, community continuation of Ryujinx.</small> | Nintendo Switch | AppImage | `1.4.0` | [Flathub](https://flathub.org/apps/io.github.ryubing.Ryujinx) | [GitHub](https://github.com/projects/Ryubing) | [34 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ryujinx-1.4.0-x64.AppImage) | ✅ |
| **Ryujinx-Nextendo**<br><small>Nintendo Switch emulator (Ryujinx fork) connected to the Nextendo network.</small> | Nintendo Switch | Archive (archive) | `v1.10.9` | — | [GitHub](https://github.com/NextendoNetwork/Ryujinx-Nextendo) | [40 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Nextendo-1.10.9-linux-x64.tar.gz) | ✅ |
| **Citron Nextendo**<br><small>Nintendo Switch emulator (Citron fork) connected to the Nextendo network, optimized build (PGO).</small> | Nintendo Switch | AppImage | `nightly-linux-2026-11-02` | — | [GitHub](https://github.com/NextendoNetwork/citron-nextendo) | [80 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/citron_nightly-d3df71e55-linux-x86_64_v3.AppImage) | ✅ |
| **Citron Nextendo (NoPGO)**<br><small>Nintendo Switch emulator (Citron fork), build without PGO: works on older CPUs.</small> | Nintendo Switch | AppImage | `nightly-linux-2026-11-02` | — | [GitHub](https://github.com/NextendoNetwork/citron-nextendo) | [80 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/citron_nightly-d3df71e55-linux-x86_64-use-nopgo.AppImage) | ✅ |
| **Lichii**<br><small>Nintendo Switch 2 emulator (experimental, CI builds).</small> | Nintendo Switch 2 | AppImage | `build-715-2026-12-16` | — | [GitHub](https://github.com/zortos293/Lichii) | [135 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/lichii-linux-x86_64.AppImage) | ✅ |
| **ScarletNX**<br><small>Nintendo Switch emulator (CI builds).</small> | Nintendo Switch | AppImage | `main-c205775-2026-12-06` | — | [GitHub](https://github.com/scarletnx/ScarletNX) | [48 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ScarletNX-linux-x86_64.AppImage) | ✅ |
| **Eglantine**<br><small>Nintendo Switch 2 emulator (experimental, PGO build).</small> | Nintendo Switch 2 | AppImage | `v1.0.1-2026-12-11` | — | [GitHub](https://github.com/Eglantine-Community/Eglantine) | [73 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/eglantine-linux-x86_64-pgo.AppImage) | ✅ |
| **SkyEmu**<br><small>Game Boy, Game Boy Color, Game Boy Advance and Nintendo DS emulator.</small> | GB, GBC, GBA, NDS | Archive (zip) | `v5` | — | [GitHub](https://github.com/skylersaleh/SkyEmu) | [36 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/SkyEmu-v5-Linux.zip) | ✅ |
| **Nestopia**<br><small>Nintendo Entertainment System emulator.</small> | NES | Flatpak | `—` | [Flathub](https://flathub.org/apps/ca._0ldsk00l.Nestopia) | [Site](https://0ldsk00l.ca/nestopia/) | — | ✅ |
| **DeSmuME**<br><small>Nintendo DS emulator.</small> | NDS | Flatpak | `—` | [Flathub](https://flathub.org/apps/org.desmume.DeSmuME) | [Site](https://desmume.org/) | — | ✅ |
| **Snes9x**<br><small>Super Nintendo emulator.</small> | SNES | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.snes9x.Snes9x) | [Site](https://www.snes9x.com/) | — | ✅ |
| **mGBA**<br><small>Game Boy Advance, Game Boy and Color emulator.</small> | GBA, GB, GBC | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.mgba.mGBA) | [Site](https://mgba.io/) | — | ✅ |
| **bsnes**<br><small>Accuracy-focused Super Nintendo emulator.</small> | SNES | Flatpak | `—` | [Flathub](https://flathub.org/apps/dev.bsnes.bsnes) | [Site](https://github.com/bsnes-emu/bsnes) | — | ✅ |
| **puNES**<br><small>Cycle-accurate NES emulator.</small> | NES | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.punesemu.puNES) | [Site](https://github.com/punesemu/puNES) | — | ✅ |
| **SameBoy**<br><small>Accurate Game Boy and Game Boy Color emulator.</small> | GB, GBC | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.sameboy.SameBoy) | [Site](https://sameboy.github.io/) | — | ✅ |
| **GB Enhanced+**<br><small>Game Boy family emulator with networking and peripherals.</small> | GB, GBC, GBA | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.github.shonumi.gbe-plus) | [Site](https://github.com/shonumi/gbe-plus) | — | ✅ |
| **VisualBoyAdvance-M**<br><small>Mature, high-compatibility Game Boy Advance emulator.</small> | GBA, GB, GBC | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.vba_m.visualboyadvance-m) | [Site](https://vba-m.com/) | — | ✅ |
| **Gopher64**<br><small>Modern Nintendo 64 emulator with netplay.</small> | N64 | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.gopher64.gopher64) | [Site](https://github.com/gopher64/gopher64) | — | ✅ |
| **Parallel Launcher**<br><small>N64 launcher and emulator with netplay.</small> | N64 | Flatpak | `—` | [Flathub](https://flathub.org/apps/ca.parallel_launcher.ParallelLauncher) | [Site](https://parallel-launcher.ca/) | — | ✅ |

## Sega

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Gearsystem**<br><small>Master System, Game Gear and SG-1000 emulator with a debugger.</small> | Master System, Game Gear, SG-1000 | Archive (zip) | `3.9.28` | — | [GitHub](https://github.com/drhelius/Gearsystem) | [2 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Gearsystem-3.9.28-desktop-ubuntu24.04-x64.zip) | ✅ |
| **Flycast**<br><small>Dreamcast, NAOMI and Atomiswave emulator.</small> | Dreamcast, NAOMI | AppImage | `v2.7` | [Flathub](https://flathub.org/apps/org.flycast.Flycast) | [GitHub](https://github.com/flyinghead/flycast) | [20 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/flycast-x86_64-2.7.AppImage) | ✅ |
| **erings**<br><small>Sega Saturn emulator.</small> | Sega Saturn | AppImage | `v1.3.0` | — | [GitHub](https://github.com/user-none/erings) | [14 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/erings-1.3.0-x86_64.AppImage) | ✅ |
| **Ymir**<br><small>Sega Saturn emulator. AVX2 build, for recent CPUs.</small> | Sega Saturn | Archive (archive) | `latest-nightly-2026-12-20` | — | [GitHub](https://github.com/ymir-emu/Ymir) | [24 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ymir-linux-x86_64-AVX2-v0.4.4-dev_96a86c1e.tar.xz) | ✅ |
| **Flycast Dojo**<br><small>Flycast fork focused on netplay (rollback netcode).</small> | Dreamcast, NAOMI | Archive (zip) | `dojo-7.10` | — | [GitHub](https://github.com/blueminder/flycast-dojo) | [18 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/flycast-dojo-linux.zip) | ✅ |
| **Hollycast**<br><small>Sega Dreamcast, NAOMI and Atomiswave emulator (Flycast derivative), with a game library and cover art.</small> | Dreamcast, NAOMI, Atomiswave | Archive (zip) | `nightly-2026-12-18` | — | [GitHub](https://github.com/nexus382/Hollycast) | [48 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Hollycast-linux-x64.zip) | ✅ |
| **BlastEm**<br><small>Sega Mega Drive and Master System emulator.</small> | Mega Drive, Master System | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.retrodev.blastem) | [Site](https://www.retrodev.com/blastem/) | — | ✅ |
| **Kega Fusion**<br><small>Sega 8 and 16-bit console emulator.</small> | Mega Drive, Master System, Game Gear | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.carpeludum.KegaFusion) | [Site](https://www.carpeludum.com/kega-fusion/) | — | ✅ |

## Microsoft

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **xemu**<br><small>Original Xbox emulator.</small> | Xbox | AppImage | `v0.8.141` | [Flathub](https://flathub.org/apps/app.xemu.xemu) | [GitHub](https://github.com/xemu-project/xemu) | [18 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xemu-0.8.141-x86_64.AppImage) | ✅ |
| **xbased**<br><small>Original Xbox emulator written in C++, with a modern interface.</small> | Xbox | AppImage | `v1.3.10` | — | [GitHub](https://github.com/crazyriddler/xbased) | [11 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xbased-1.3.10-x86_64.AppImage) | ✅ |
| **Xenia Edge**<br><small>Xbox 360 emulator (Edge branch, dated builds).</small> | Xbox 360 | AppImage | `20261220.2-2026-12-20` | — | [GitHub](https://github.com/has207/xenia-edge) | [33 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xenia_edge_20261220.2_linux.AppImage) | ✅ |
| **Xenia Canary**<br><small>Xbox 360 emulator (Canary branch, per-commit builds).</small> | Xbox 360 | AppImage | `1abdb0b-2026-12-19` | — | [GitHub](https://github.com/xenia-canary/xenia-canary) | [17 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xenia_canary_linux.AppImage) | ✅ |

## Arcade

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **MAME**<br><small>Reference multi-system arcade emulator.</small> | Arcade | Archive (zip) | `mame0289` | [Flathub](https://flathub.org/apps/org.mamedev.MAME) | [GitHub](https://github.com/mamedev/mame) | [20 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/mame0289lx.zip) | ✅ |
| **ArcadeDuck**<br><small>DuckStation fork for PlayStation 1 based arcade hardware (System 573, ZN-1/ZN-2).</small> | Arcade, PlayStation | AppImage | `latest-2026-12-19` | — | [GitHub](https://github.com/StillJC/ArcadeDuck) | [76 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/arcadeduck-linux-x64-release.AppImage) | ✅ |
| **Supermodel**<br><small>Sega Model 3 arcade emulator.</small> | Model 3 | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.supermodel3.Supermodel) | [Site](https://www.supermodel3.com/) | — | ✅ |
| **Supermodel Dojo**<br><small>Supermodel fork focused on netplay (replay, training).</small> | Model 3 | Archive (archive) | `dojo-0.4-395…2026-12-06` | — | [GitHub](https://github.com/blueminder/supermodel-dojo) | [3 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/supermodel-dojo-0.4-3953186-linux.tar.gz) | ✅ |

## Multi-system

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **RetroArch**<br><small>Multi-system libretro emulator and front-end (cores separate).</small> | Multi-systèmes | Archive (7z) | `nightly-2026-12-20` | [Flathub](https://flathub.org/apps/org.libretro.RetroArch) | [GitHub](https://github.com/libretro/RetroArch) | [198 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/RetroArch.7z) | ✅ |
| **ares**<br><small>Multi-system console emulation suite.</small> | Multi-systèmes | Flatpak | `—` | [Flathub](https://flathub.org/apps/dev.ares.ares) | [Site](https://ares-emu.net/) | — | ✅ |
| **Missingno**<br><small>Multi-system emulator and debugger.</small> | Multi-systèmes | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.andyofniall.missingno) | [Site](https://github.com/leadweedy/missingno) | — | ✅ |

## Front-ends

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **EmulationStation Desktop Edition**<br><small>Graphical front-end for your whole game library.</small> | Multi-systèmes | AppImage | `3.5.0` | — | [Site](https://es-de.org/) | [125 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ES-DE_x64.AppImage) | ✅ |
| **NeoStation**<br><small>Modern front-end for your emulated game library.</small> | Multi-systèmes | AppImage | `v1.0.0-rc.2+3002` | — | [GitHub](https://github.com/misobadev/neostation-frontend) | [43 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/neostation-linux-x86_64-1.0.0-rc.2%2B3002.AppImage) | ✅ |
| **ReEmu**<br><small>Front-end to organise and launch your emulated game library.</small> | Multi-systèmes | AppImage | `v0.1.25` | — | [GitHub](https://github.com/Kluis6/reemu) | [133 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ReEmu_0.1.25_amd64.AppImage) | ✅ |
| **OpenEmuX**<br><small>GTK4 front-end for RetroArch, inspired by OpenEmu.</small> | Multi-systèmes | AppImage | `v1.28.9` | — | [GitHub](https://github.com/guilhermefeitosa66/OpenEmux) | [134 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/OpenEmux-1.28.9-x86_64.AppImage) | ✅ |
| **CosmoU**<br><small>Cemu front-end for Wii U, with automatic setup and a home menu.</small> | Wii U | AppImage | `v0.15.1` | — | [GitHub](https://github.com/Eryski/CosmoU) | [126 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/CosmoU-Linux-0.15.1.AppImage) | ✅ |
| **Boxshelf**<br><small>TV-style 3D box-art front-end for emulators, Steam games and media apps.</small> | Multi-systèmes | AppImage | `v1.82.0-beta.14` | — | [GitHub](https://github.com/sassiestrhihno/boxshelf-beta) | [119 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Boxshelf-1.82.0-beta.14-linux.AppImage) | ✅ |
| **Pegasus**<br><small>Customisable Qt-based front-end.</small> | Multi-systèmes | AppImage | `—` | [Flathub](https://flathub.org/apps/org.pegasus_frontend.Pegasus) | [GitHub](https://github.com/mmatyas/pegasus-frontend) | — | ✅ |
| **NSW-Home**<br><small>Nintendo Switch style home menu to launch your emulated Switch games (Ryujinx, Eden, Citron…).</small> | Nintendo Switch | AppImage | `v0.3.11` | — | [GitHub](https://github.com/daniel-madrid-07/NSW-Home) | [5 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/NSW-Home-x86_64.AppImage) | ✅ |
| **Xenia360**<br><small>Xbox 360-style dashboard for the Xenia emulator (Canary, Edge): game library and controller launch.</small> | Xbox 360 | Archive (archive) | `v0.1.5` | — | [GitHub](https://github.com/xenia-360/Xenia360) | [23 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xenia360-0.1.5-linux-x86_64.tar.gz) | ✅ |
| **RetroMul**<br><small>Multi-system retro emulator and front-end: NES, Game Boy, Mega Drive, SNES, Neo Geo, PlayStation, Dreamcast and more.</small> | Multi-systèmes | Archive (zip) | `v2.9.2.665` | — | [GitHub](https://github.com/HemulGM/RetroMul) | [41 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/RetroMul-linux64.zip) | ✅ |
| **RetroDECK**<br><small>All-in-one retro gaming platform (EmulationStation + emulators).</small> | Multi-systèmes | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.retrodeck.retrodeck) | [Site](https://retrodeck.net/) | — | ✅ |
| **Mednaffe**<br><small>Graphical front-end for Mednafen.</small> | Multi-systèmes | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.github.AmatCoder.mednaffe) | [Site](https://github.com/AmatCoder/mednaffe) | — | ✅ |
| **M64Py**<br><small>Graphical front-end for Mupen64Plus.</small> | N64 | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.sourceforge.m64py.M64Py) | [Site](https://github.com/mupen64plus/mupen64plus-ui-python) | — | ✅ |

## PC / Gaming

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Steam**<br><small>PC game store and launcher.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.valvesoftware.Steam) | [Site](https://store.steampowered.com/) | — | ✅ |
| **Epic Games Store**<br><small>Epic Games store and launcher.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.epicgames.EpicGamesLauncher) | [Site](https://store.epicgames.com/) | — | ✅ |
| **Heroic**<br><small>Launcher for Epic, GOG and Amazon games.</small> | — | AppImage | `v3.0.0-beta.3` | [Flathub](https://flathub.org/apps/com.heroicgameslauncher.hgl) | [GitHub](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher) | [164 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Heroic-3.0.0-beta.3-linux-x86_64.AppImage) | ✅ |
| **Lutris**<br><small>Video game preservation platform for Linux.</small> | — | AppImage | `v0.5.23` | [Flathub](https://flathub.org/apps/net.lutris.Lutris) | [GitHub](https://github.com/lutris/lutris) | [138 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Lutris-0.5.23-x86_64.AppImage) | ✅ |
| **Hydra Launcher**<br><small>PC game launcher: catalog, downloads, library and game management.</small> | — | AppImage | `v5.0.3` | Flatpark | [GitHub](https://github.com/hydralauncher/hydra) | [150 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Hydra-Neo-5.0.3-7b6420b-x86_64.AppImage) | ✅ |
| **Universe**<br><small>Controller-first Linux game launcher: Steam, GOG, Epic, itch.io and emulators.</small> | — | Archive (archive) | `v0.0.20` | — | [GitHub](https://github.com/ilyasturki/universe) | [53 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/universe-x86_64-linux.tar.gz) | ✅ |
| **Quiver Launcher**<br><small>Launcher for PC ports, recomps and recreations of console games, with a community catalog.</small> | — | AppImage | `v4.3.0` | — | [GitHub](https://github.com/QuiverLauncher/quiver-launcher) | [208 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/QuiverLauncher_4.3.0_amd64.AppImage) | ✅ |
| **RecompLauncher**<br><small>PC recomp launcher: finds, installs, updates and plays native ports of console games.</small> | — | AppImage | `v0.95.0-beta.2` | — | [GitHub](https://github.com/elripalda/RecompLauncher) | [104 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/RecompLauncher_0.95.0-beta.2_amd64.AppImage) | ✅ |
| **Mango**<br><small>Front-end for PC recomps of Nintendo games (Switch, Switch 2, N64, SNES): library, settings, mods and updates.</small> | — | AppImage | `v0.8.2` | — | [GitHub](https://github.com/therealshulgin/mango) | [86 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Mango-x86_64.AppImage) | ✅ |
| **Bottles**<br><small>Run Windows software with Wine.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.usebottles.bottles) | [Site](https://usebottles.com/) | — | ✅ |
| **Minigalaxy**<br><small>Simple GOG client for Linux.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.sharkwouter.Minigalaxy) | [Site](https://sharkwouter.github.io/minigalaxy/) | — | ✅ |
| **itch**<br><small>Install, update and play indie games.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.itch.itch) | [Site](https://itch.io/app) | — | ✅ |
| **ProtonUp-Qt**<br><small>Install Wine and Proton compatibility tools.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.davidotek.pupgui2) | [Site](https://github.com/DavidoTek/ProtonUp-Qt) | — | ✅ |
| **ProtonPlus**<br><small>Manage Proton and compatibility tools.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.vysp3r.ProtonPlus) | [Site](https://github.com/Vysp3r/ProtonPlus) | — | ✅ |
| **Goverlay**<br><small>Configure MangoHud, vkBasalt and gaming overlays.</small> | — | AppImage | `2.1.1` | [Flathub](https://flathub.org/apps/io.github.benjamimgois.goverlay) | [GitHub](https://github.com/benjamimgois/goverlay) | [65 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/goverlay-2.1.1-x86_64.AppImage) | ✅ |
| **Goverlay (RPM)**<br><small>Configure MangoHud, vkBasalt and gaming overlays (RPM package).</small> | — | RPM | `2.1.1` | — | [GitHub](https://github.com/benjamimgois/goverlay) | [14 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/goverlay-2.1.1-x86_64.rpm) | ✅ |
| **Goverlay (nightly)**<br><small>Configure MangoHud, vkBasalt and gaming overlays, nightly build (AppImage).</small> | — | AppImage | `2.1.1` | — | [GitHub](https://github.com/benjamimgois/goverlay) | [65 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/goverlay-nightly-goverlay-2.1.1-x86_64.AppImage) | ✅ |
| **Goverlay (nightly, RPM)**<br><small>Configure MangoHud, vkBasalt and gaming overlays, nightly build (RPM package).</small> | — | RPM | `2.1.1` | — | [GitHub](https://github.com/benjamimgois/goverlay) | [14 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/goverlay-nightly-rpm-goverlay-2.1.1-x86_64.rpm) | ✅ |
| **chiaki-ng**<br><small>PlayStation 4 and 5 Remote Play on Linux.</small> | PS5, PS4 | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.streetpea.Chiaki4deck) | [Site](https://streetpea.github.io/chiaki-ng/) | — | ✅ |
| **Discord**<br><small>Voice chat and gaming communities.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.discordapp.Discord) | [Site](https://discord.com/) | — | ✅ |
| **OBS Studio**<br><small>Record and live stream your gameplay.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.obsproject.Studio) | [Site](https://obsproject.com/) | — | ✅ |
| **Sober**<br><small>Play Roblox on Linux.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/org.vinegarhq.Sober) | [Site](https://sober.vinegarhq.org/) | — | ✅ |
| **Fightcade**<br><small>Play arcade classics online.</small> | Arcade | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.fightcade.Fightcade) | [Site](https://www.fightcade.com/) | — | ✅ |
| **PokeMMO**<br><small>Multiplayer MMO based on Pokémon games.</small> | NDS, GBA | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.pokemmo.PokeMMO) | [Site](https://pokemmo.com/) | — | ✅ |

## Utilities

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Game Format Converter**<br><small>Convert game images between formats: CHD, PBP, CSO/ZSO, RVZ, WIA, ISO, ZAR (Xbox 360), NSP/XCI (Switch), 3DS, N64, SNES…</small> | — | Archive (zip) | `v2.1.2` | — | [GitHub](https://github.com/Mr-Shizzy/Game-Format-Converter) | [0 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Game-Format-Converter-2.1.2-source.zip) | ✅ |
| **Steam ROM Manager**<br><small>Adds your emulated games as Steam shortcuts.</small> | — | AppImage | `v2.6.3` | — | [GitHub](https://github.com/SteamGridDB/steam-rom-manager) | [174 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Steam-ROM-Manager-2.6.3.AppImage) | — |
| **Ludusavi**<br><small>Game save backup and restore.</small> | — | Archive (archive) | `v0.31.0` | — | [GitHub](https://github.com/mtkennerly/ludusavi) | [14 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ludusavi-v0.31.0-linux.tar.gz) | — |
| **Skyscraper**<br><small>Artwork and metadata scraper for your library.</small> | — | AppImage | `3.21.2` | — | [GitHub](https://github.com/Gemba/skyscraper) | [27 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Skyscraper-3.21.2-x86_64.AppImage) | — |
| **DSMaster**<br><small>DualSense controller manager and virtual gamepad (Xbox 360, DualShock 4, DualSense).</small> | — | Archive (archive) | `v0.5.1` | — | [GitHub](https://github.com/tassak-dozu/DSMaster) | [13 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/DSMaster-v0.5.1-linux-x86_64.tar.gz) | ✅ |
| **RomSieve**<br><small>1G1R ROM set manager for TOSEC, No-Intro, Redump and MAME (audit, .m3u).</small> | — | Archive (archive) | `v1.7.0` | — | [GitHub](https://github.com/madvintager/RomSieve) | [89 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/RomSieve-1.7.0-linux-x64.tar.gz) | ✅ |
| **OpenROM**<br><small>Converts, compresses and manages ROMs (PS1, PS2, GameCube, Wii, Saturn).</small> | — | AppImage | `v4.5.0` | — | [GitHub](https://github.com/M5Devs/OpenROM) | [22 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/OpenROM-v4.5.0_Linux_x86_64.AppImage) | ✅ |
| **Flatseal**<br><small>Manage Flatpak application permissions.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.github.tchx84.Flatseal) | [Site](https://github.com/tchx84/Flatseal) | — | ✅ |
| **Protontricks**<br><small>Fixes and Windows components for Proton games.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.github.Matoking.protontricks) | [Site](https://github.com/Matoking/protontricks) | — | ✅ |
| **Warehouse**<br><small>Inspect and manage installed Flatpak applications.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.flattool.Warehouse) | [Site](https://github.com/flattool/warehouse) | — | ✅ |
| **BoxBuddy**<br><small>Manage Distrobox containers graphically.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.dvlv.boxbuddyrs) | [Site](https://github.com/Dvlv/BoxBuddyRS) | — | ✅ |
| **ModLoader64**<br><small>Network-capable mod loading for Nintendo 64 games.</small> | N64 | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.hylianmodding.modloader64) | [Site](https://modloader64.com/) | — | ✅ |

## BIOS

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **BIOS PlayStation**<br><small>PlayStation 1 BIOS files expected by PS1 emulators.</small> | PS1 | BIOS page | `—` | — | — | — | — |
| **BIOS PlayStation 2**<br><small>PlayStation 2 BIOS files expected by PCSX2.</small> | PS2 | BIOS page | `—` | — | — | — | — |
| **Firmware PlayStation 3**<br><small>PS3 firmware (PUP) expected by RPCS3.</small> | PS3 | BIOS page | `—` | — | — | — | — |

## Other

| Application | System | Format | Version | Flathub | Upstream | Our mirror | Icon |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Stella**<br><small>Atari 2600 emulator.</small> | Atari 2600 | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.stella_emu.Stella) | [Site](https://stella-emu.github.io/) | — | ✅ |
| **openMSX**<br><small>Highly accurate MSX emulator.</small> | MSX | Flatpak | `—` | [Flathub](https://flathub.org/apps/org.openmsx.openMSX) | [Site](https://openmsx.org/) | — | ✅ |
| **DOSBox-X**<br><small>DOS emulator with sound and graphics.</small> | DOS | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.dosbox_x.DOSBox-X) | [Site](https://dosbox-x.com/) | — | ✅ |
| **BigPEmu**<br><small>Atari Jaguar emulator.</small> | Atari Jaguar | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.richwhitehouse.BigPEmu) | [Site](https://richwhitehouse.com/index.php?content=inc_projects.php) | — | ✅ |
| **Emulicious**<br><small>Multi-system emulator with debugger.</small> | GB, GBC, GBA, Master System, Game Gear, MSX | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.emulicious.Emulicious) | [Site](https://emulicious.net/) | — | ✅ |
| **Amiberry**<br><small>Optimized Amiga emulator.</small> | Amiga | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.blitterstudio.amiberry) | [Site](https://amiberry.com/) | — | ✅ |
| **VICE**<br><small>Versatile Commodore emulator.</small> | Commodore 64, C128, VIC-20 | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.sf.VICE) | [Site](https://vice-emu.sourceforge.io/) | — | ✅ |
| **DOSBox**<br><small>Classic DOS emulator for retro games.</small> | DOS | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.dosbox.DOSBox) | [Site](https://www.dosbox.com/) | — | ✅ |

## What is missing

- **51 entries** have no mirrored file. Most of them install from Flathub only, or use a direct link.
- **6 entries** have no icon.

### Entries without a mirrored file

| Entry | Format | Reason |
| --- | --- | --- |
| Pegasus | AppImage | No asset found |
| BIOS PlayStation | BIOS page | No asset found |
| BIOS PlayStation 2 | BIOS page | No asset found |
| Firmware PlayStation 3 | BIOS page | No asset found |
| Steam | Flatpak | Flatpak only |
| Epic Games Store | Flatpak | Flatpak only |
| Bottles | Flatpak | Flatpak only |
| Minigalaxy | Flatpak | Flatpak only |
| itch | Flatpak | Flatpak only |
| ProtonUp-Qt | Flatpak | Flatpak only |
| ProtonPlus | Flatpak | Flatpak only |
| chiaki-ng | Flatpak | Flatpak only |
| Discord | Flatpak | Flatpak only |
| OBS Studio | Flatpak | Flatpak only |
| Sober | Flatpak | Flatpak only |
| RetroDECK | Flatpak | Flatpak only |
| Flatseal | Flatpak | Flatpak only |
| Protontricks | Flatpak | Flatpak only |
| Warehouse | Flatpak | Flatpak only |
| BoxBuddy | Flatpak | Flatpak only |
| shadPS4 | Flatpak | Flatpak only |
| Play! | Flatpak | Flatpak only |
| Nestopia | Flatpak | Flatpak only |
| DeSmuME | Flatpak | Flatpak only |
| Snes9x | Flatpak | Flatpak only |
| mGBA | Flatpak | Flatpak only |
| Stella | Flatpak | Flatpak only |
| openMSX | Flatpak | Flatpak only |
| DOSBox-X | Flatpak | Flatpak only |
| bsnes | Flatpak | Flatpak only |
| puNES | Flatpak | Flatpak only |
| SameBoy | Flatpak | Flatpak only |
| GB Enhanced+ | Flatpak | Flatpak only |
| VisualBoyAdvance-M | Flatpak | Flatpak only |
| Gopher64 | Flatpak | Flatpak only |
| Parallel Launcher | Flatpak | Flatpak only |
| BlastEm | Flatpak | Flatpak only |
| Kega Fusion | Flatpak | Flatpak only |
| Supermodel | Flatpak | Flatpak only |
| BigPEmu | Flatpak | Flatpak only |
| Emulicious | Flatpak | Flatpak only |
| Amiberry | Flatpak | Flatpak only |
| ares | Flatpak | Flatpak only |
| Missingno | Flatpak | Flatpak only |
| VICE | Flatpak | Flatpak only |
| DOSBox | Flatpak | Flatpak only |
| Mednaffe | Flatpak | Flatpak only |
| M64Py | Flatpak | Flatpak only |
| ModLoader64 | Flatpak | Flatpak only |
| Fightcade | Flatpak | Flatpak only |
| PokeMMO | Flatpak | Flatpak only |

To refresh this page after a change in `sources.yml`, run `python3 tools/wiki_inventory.py`.

### Entries without an icon

Steam ROM Manager, Ludusavi, Skyscraper, BIOS PlayStation, BIOS PlayStation 2, Firmware PlayStation 3

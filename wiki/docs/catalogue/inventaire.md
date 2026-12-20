---
title: Inventaire
---

# Inventaire du catalogue

Cette page liste toutes les entrées de l'application, par catégorie. Pour chaque entrée, le tableau donne le système, le format d'installation et les sources disponibles.

## Légende

| Colonne | Signification |
| --- | --- |
| Format | Type de téléchargement : AppImage, Flatpak, RPM, archive (tar.gz, tar.xz, zip). |
| Flathub | Un paquet Flatpak existe sur Flathub. |
| Amont | Le projet publie le fichier sur GitHub ou sur son propre site. |
| Notre miroir | Le fichier est copié dans les releases `latest` et `backup` du projet. |
| Icône | L'entrée a sa propre icône PNG 128×128. |

Un `—` signifie que la source n'existe pas pour cette entrée. La version vient de `catalog/index.json`. Le lien du miroir mène à la release `latest` du projet.

## Vue d'ensemble

| Catégorie | Entrées | Miroir | Flatpak | Sans icône |
| --- | :---: | :---: | :---: | :---: |
| Sony | 8 | 6 | 6 | 0 |
| Nintendo | 29 | 18 | 17 | 0 |
| Sega | 8 | 6 | 3 | 0 |
| Microsoft | 4 | 4 | 1 | 0 |
| Arcade | 4 | 3 | 2 | 0 |
| Multi-systèmes | 3 | 1 | 3 | 0 |
| Front-ends | 13 | 9 | 4 | 0 |
| PC / Gaming | 24 | 11 | 17 | 0 |
| Utilitaires | 12 | 7 | 5 | 3 |
| BIOS | 3 | 0 | 0 | 3 |
| Autres | 8 | 0 | 8 | 0 |
| **Total** | **116** | **65** | **66** | **6** |

## Sony

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **RPCS3**<br><small>Émulateur open source de PlayStation 3.</small> | PS3 | AppImage | `build-c2eb64…2026-12-19` | [Flathub](https://flathub.org/apps/net.rpcs3.RPCS3) | [GitHub](https://github.com/RPCS3/rpcs3-binaries-linux) | [84 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/rpcs3-v0.0.44-20780-c2eb6459_linux64.AppImage) | ✅ |
| **PCSX2**<br><small>Émulateur PlayStation 2.</small> | PS2 | AppImage | `v2.8.2` | [Flathub](https://flathub.org/apps/net.pcsx2.PCSX2) | [GitHub](https://github.com/PCSX2/pcsx2) | [60 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/pcsx2-v2.8.2-linux-appimage-x64-Qt.AppImage) | ✅ |
| **pcsx2x6**<br><small>Fourche de PCSX2 pour le matériel d'arcade Namco System 246 et System 256.</small> | Arcade, PS2 | AppImage | `v0.3.0` | — | [GitHub](https://github.com/PS2Homebrew-arcade/pcsx2x6) | [63 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/pcsx2x6-v0.3.0-linux-appimage-x64-Qt.AppImage) | ✅ |
| **DuckStation**<br><small>Émulateur PlayStation 1 moderne et précis.</small> | PS1 | AppImage | `latest-2026-12-18` | [Flathub](https://flathub.org/apps/org.duckstation.DuckStation) | [GitHub](https://github.com/stenzek/duckstation) | [97 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/DuckStation-x64.AppImage) | ✅ |
| **PPSSPP**<br><small>Émulateur PlayStation Portable.</small> | PSP | AppImage | `v2.0.1` | [Flathub](https://flathub.org/apps/org.ppsspp.PPSSPP) | [GitHub](https://github.com/hrydgard/ppsspp) | [61 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/PPSSPP-v2.0.1-anylinux-x86_64.AppImage) | ✅ |
| **Vita3K**<br><small>Émulateur PlayStation Vita.</small> | PS Vita | AppImage | `continuous-2026-12-19` | — | [GitHub](https://github.com/Vita3K/Vita3K) | [91 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Vita3K-x86_64.AppImage) | ✅ |
| **shadPS4**<br><small>Émulateur PlayStation 4 (en développement actif).</small> | PS4 | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.shadps4.shadPS4) | [Site](https://shadps4.net/) | — | ✅ |
| **Play!**<br><small>Émulateur PlayStation 2 alternatif.</small> | PS2 | Flatpak | `—` | [Flathub](https://flathub.org/apps/org.purei.Play) | [Site](https://purei.org/) | — | ✅ |

## Nintendo

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Dolphin**<br><small>Émulateur GameCube et Wii.</small> | GameCube, Wii | AppImage | `2609b` | [Flathub](https://flathub.org/apps/org.DolphinEmu.dolphin-emu) | [GitHub](https://github.com/dolphin-emu/dolphin) | [100 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/dolphin-2609b-x64.AppImage) | ✅ |
| **Cemu**<br><small>Émulateur Wii U.</small> | Wii U | AppImage | `v2.6` | [Flathub](https://flathub.org/apps/info.cemu.Cemu) | [GitHub](https://github.com/cemu-project/Cemu) | [61 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Cemu-2.6-x86_64.AppImage) | ✅ |
| **melonDS**<br><small>Émulateur Nintendo DS.</small> | Nintendo DS | Archive (zip) | `1.1` | [Flathub](https://flathub.org/apps/net.kuribo64.melonDS) | [GitHub](https://github.com/melonDS-emu/melonDS) | [34 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/melonDS-1.1-appimage-x86_64.zip) | ✅ |
| **Azahar**<br><small>Émulateur Nintendo 3DS (successeur de Citra).</small> | Nintendo 3DS | AppImage | `2127.1.1` | [Flathub](https://flathub.org/apps/org.azahar_emu.Azahar) | [GitHub](https://github.com/azahar-emu/azahar) | [136 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/azahar.AppImage) | ✅ |
| **AzaharPlus**<br><small>Fourche d'Azahar (Nintendo 3DS) avec des fonctions en plus.</small> | Nintendo 3DS | AppImage | `AZAHAR_PLUS_2127_1_A` | — | [GitHub](https://github.com/AzaharPlus/AzaharPlus) | [192 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/azaharplus-2127.1-A-linux.AppImage) | ✅ |
| **Hades**<br><small>Émulateur Game Boy Advance.</small> | Game Boy Advance | AppImage | `v1.2.1` | — | [GitHub](https://github.com/hades-emu/Hades) | [34 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/hades-1.2.1-linux-x64.appimage) | ✅ |
| **Eden (stable)**<br><small>Émulateur Nintendo Switch (fourche de Yuzu), version stable.</small> | Nintendo Switch | AppImage | `v0.2.1` | [Flathub](https://flathub.org/apps/dev.eden_emu.eden) | [GitHub](https://github.com/eden-emu/eden) | [69 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Eden-Linux-v0.2.1-amd64-clang-pgo.AppImage) | ✅ |
| **Eden (nightly)**<br><small>Émulateur Nintendo Switch, builds nocturnes (fonctionnalités en avant-première).</small> | Nintendo Switch | AppImage | `v1797714445.…2026-12-20` | — | [GitHub](https://github.com/eden-ci/nightly) | [68 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Eden-Linux-8aeb5cdd3d-amd64-clang-pgo.AppImage) | ✅ |
| **nxemu (stable)**<br><small>Émulateur Nintendo Switch, version stable du site officiel.</small> | Nintendo Switch | AppImage | `0.8.0-1152` | — | [Site](https://www.nxemu.com/) | [22 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/nxemu-0-8-0-1152-0ea97fb8-appimage) | ✅ |
| **nxemu (dev)**<br><small>Émulateur Nintendo Switch, build de développement (fonctions en avant-première).</small> | Nintendo Switch | AppImage | `0.9.0-dev-1185` | — | [Site](https://www.nxemu.com/downloads.html) | [22 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/nxemu-dev-0-9-0-1185-b30a678b-appimage) | ✅ |
| **Ryubing (Ryujinx)**<br><small>Émulateur Nintendo Switch, suite communautaire de Ryujinx.</small> | Nintendo Switch | AppImage | `1.4.0` | [Flathub](https://flathub.org/apps/io.github.ryubing.Ryujinx) | [GitHub](https://github.com/projects/Ryubing) | [34 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ryujinx-1.4.0-x64.AppImage) | ✅ |
| **Ryujinx-Nextendo**<br><small>Émulateur Nintendo Switch (fourche de Ryujinx) relié au réseau Nextendo.</small> | Nintendo Switch | Archive (archive) | `v1.10.9` | — | [GitHub](https://github.com/NextendoNetwork/Ryujinx-Nextendo) | [40 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Nextendo-1.10.9-linux-x64.tar.gz) | ✅ |
| **Citron Nextendo**<br><small>Émulateur Nintendo Switch (fourche de Citron) relié au réseau Nextendo, build optimisé (PGO).</small> | Nintendo Switch | AppImage | `nightly-linux-2026-11-02` | — | [GitHub](https://github.com/NextendoNetwork/citron-nextendo) | [80 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/citron_nightly-d3df71e55-linux-x86_64_v3.AppImage) | ✅ |
| **Citron Nextendo (NoPGO)**<br><small>Émulateur Nintendo Switch (fourche de Citron), build sans PGO : compatible avec les processeurs anciens.</small> | Nintendo Switch | AppImage | `nightly-linux-2026-11-02` | — | [GitHub](https://github.com/NextendoNetwork/citron-nextendo) | [80 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/citron_nightly-d3df71e55-linux-x86_64-use-nopgo.AppImage) | ✅ |
| **Lichii**<br><small>Émulateur Nintendo Switch 2 (expérimental, builds de CI).</small> | Nintendo Switch 2 | AppImage | `build-715-2026-12-16` | — | [GitHub](https://github.com/zortos293/Lichii) | [135 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/lichii-linux-x86_64.AppImage) | ✅ |
| **ScarletNX**<br><small>Émulateur Nintendo Switch (builds de CI).</small> | Nintendo Switch | AppImage | `main-c205775-2026-12-06` | — | [GitHub](https://github.com/scarletnx/ScarletNX) | [48 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ScarletNX-linux-x86_64.AppImage) | ✅ |
| **Eglantine**<br><small>Émulateur Nintendo Switch 2 (expérimental, build PGO).</small> | Nintendo Switch 2 | AppImage | `v1.0.1-2026-12-11` | — | [GitHub](https://github.com/Eglantine-Community/Eglantine) | [73 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/eglantine-linux-x86_64-pgo.AppImage) | ✅ |
| **SkyEmu**<br><small>Émulateur Game Boy, Game Boy Color, Game Boy Advance et Nintendo DS.</small> | GB, GBC, GBA, NDS | Archive (zip) | `v5` | — | [GitHub](https://github.com/skylersaleh/SkyEmu) | [36 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/SkyEmu-v5-Linux.zip) | ✅ |
| **Nestopia**<br><small>Émulateur Nintendo Entertainment System.</small> | NES | Flatpak | `—` | [Flathub](https://flathub.org/apps/ca._0ldsk00l.Nestopia) | [Site](https://0ldsk00l.ca/nestopia/) | — | ✅ |
| **DeSmuME**<br><small>Émulateur Nintendo DS.</small> | NDS | Flatpak | `—` | [Flathub](https://flathub.org/apps/org.desmume.DeSmuME) | [Site](https://desmume.org/) | — | ✅ |
| **Snes9x**<br><small>Émulateur Super Nintendo.</small> | SNES | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.snes9x.Snes9x) | [Site](https://www.snes9x.com/) | — | ✅ |
| **mGBA**<br><small>Émulateur Game Boy Advance, Game Boy et Color.</small> | GBA, GB, GBC | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.mgba.mGBA) | [Site](https://mgba.io/) | — | ✅ |
| **bsnes**<br><small>Émulateur Super Nintendo orienté précision.</small> | SNES | Flatpak | `—` | [Flathub](https://flathub.org/apps/dev.bsnes.bsnes) | [Site](https://github.com/bsnes-emu/bsnes) | — | ✅ |
| **puNES**<br><small>Émulateur NES cycle-exact.</small> | NES | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.punesemu.puNES) | [Site](https://github.com/punesemu/puNES) | — | ✅ |
| **SameBoy**<br><small>Émulateur Game Boy et Game Boy Color très précis.</small> | GB, GBC | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.sameboy.SameBoy) | [Site](https://sameboy.github.io/) | — | ✅ |
| **GB Enhanced+**<br><small>Émulateur Game Boy avec fonctions réseau et périphériques.</small> | GB, GBC, GBA | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.github.shonumi.gbe-plus) | [Site](https://github.com/shonumi/gbe-plus) | — | ✅ |
| **VisualBoyAdvance-M**<br><small>Émulateur Game Boy Advance compatible et mature.</small> | GBA, GB, GBC | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.vba_m.visualboyadvance-m) | [Site](https://vba-m.com/) | — | ✅ |
| **Gopher64**<br><small>Émulateur Nintendo 64 moderne avec netplay.</small> | N64 | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.gopher64.gopher64) | [Site](https://github.com/gopher64/gopher64) | — | ✅ |
| **Parallel Launcher**<br><small>Launcher et émulateur N64 avec netplay.</small> | N64 | Flatpak | `—` | [Flathub](https://flathub.org/apps/ca.parallel_launcher.ParallelLauncher) | [Site](https://parallel-launcher.ca/) | — | ✅ |

## Sega

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Gearsystem**<br><small>Émulateur Master System, Game Gear et SG-1000 avec débogueur.</small> | Master System, Game Gear, SG-1000 | Archive (zip) | `3.9.28` | — | [GitHub](https://github.com/drhelius/Gearsystem) | [2 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Gearsystem-3.9.28-desktop-ubuntu24.04-x64.zip) | ✅ |
| **Flycast**<br><small>Émulateur Dreamcast, NAOMI et Atomiswave.</small> | Dreamcast, NAOMI | AppImage | `v2.7` | [Flathub](https://flathub.org/apps/org.flycast.Flycast) | [GitHub](https://github.com/flyinghead/flycast) | [20 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/flycast-x86_64-2.7.AppImage) | ✅ |
| **erings**<br><small>Émulateur Sega Saturn.</small> | Sega Saturn | AppImage | `v1.3.0` | — | [GitHub](https://github.com/user-none/erings) | [14 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/erings-1.3.0-x86_64.AppImage) | ✅ |
| **Ymir**<br><small>Émulateur Sega Saturn. Build AVX2, pour les processeurs récents.</small> | Sega Saturn | Archive (archive) | `latest-nightly-2026-12-19` | — | [GitHub](https://github.com/ymir-emu/Ymir) | [24 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ymir-linux-x86_64-AVX2-v0.4.4-dev_aae4b36d.tar.xz) | ✅ |
| **Flycast Dojo**<br><small>Fourche de Flycast orientée jeu en réseau (rollback netcode).</small> | Dreamcast, NAOMI | Archive (zip) | `dojo-7.10` | — | [GitHub](https://github.com/blueminder/flycast-dojo) | [18 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/flycast-dojo-linux.zip) | ✅ |
| **Hollycast**<br><small>Émulateur Sega Dreamcast, NAOMI et Atomiswave (dérivé de Flycast), avec bibliothèque de jeux et jaquettes.</small> | Dreamcast, NAOMI, Atomiswave | Archive (zip) | `nightly-2026-12-18` | — | [GitHub](https://github.com/nexus382/Hollycast) | [48 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Hollycast-linux-x64.zip) | ✅ |
| **BlastEm**<br><small>Émulateur Sega Mega Drive et Master System.</small> | Mega Drive, Master System | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.retrodev.blastem) | [Site](https://www.retrodev.com/blastem/) | — | ✅ |
| **Kega Fusion**<br><small>Émulateur Sega 8 et 16 bits.</small> | Mega Drive, Master System, Game Gear | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.carpeludum.KegaFusion) | [Site](https://www.carpeludum.com/kega-fusion/) | — | ✅ |

## Microsoft

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **xemu**<br><small>Émulateur Xbox original.</small> | Xbox | AppImage | `v0.8.141` | [Flathub](https://flathub.org/apps/app.xemu.xemu) | [GitHub](https://github.com/xemu-project/xemu) | [18 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xemu-0.8.141-x86_64.AppImage) | ✅ |
| **xbased**<br><small>Émulateur Xbox original écrit en C++, avec une interface moderne.</small> | Xbox | AppImage | `v1.3.10` | — | [GitHub](https://github.com/crazyriddler/xbased) | [11 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xbased-1.3.10-x86_64.AppImage) | ✅ |
| **Xenia Edge**<br><small>Émulateur Xbox 360 (branche Edge, builds datés).</small> | Xbox 360 | AppImage | `20261219.8-2026-12-19` | — | [GitHub](https://github.com/has207/xenia-edge) | [33 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xenia_edge_20261219.8_linux.AppImage) | ✅ |
| **Xenia Canary**<br><small>Émulateur Xbox 360 (branche Canary, builds de chaque commit).</small> | Xbox 360 | AppImage | `1abdb0b-2026-12-19` | — | [GitHub](https://github.com/xenia-canary/xenia-canary) | [17 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xenia_canary_linux.AppImage) | ✅ |

## Arcade

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **MAME**<br><small>Émulateur d'arcade de référence (multi-systèmes).</small> | Arcade | Archive (zip) | `mame0289` | [Flathub](https://flathub.org/apps/org.mamedev.MAME) | [GitHub](https://github.com/mamedev/mame) | [20 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/mame0289lx.zip) | ✅ |
| **ArcadeDuck**<br><small>Fourche de DuckStation pour le matériel d'arcade PlayStation 1 (System 573, ZN-1/ZN-2).</small> | Arcade, PlayStation | AppImage | `latest-2026-12-19` | — | [GitHub](https://github.com/StillJC/ArcadeDuck) | [76 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/arcadeduck-linux-x64-release.AppImage) | ✅ |
| **Supermodel**<br><small>Émulateur d'arcade Sega Model 3.</small> | Model 3 | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.supermodel3.Supermodel) | [Site](https://www.supermodel3.com/) | — | ✅ |
| **Supermodel Dojo**<br><small>Fourche de Supermodel orientée jeu en réseau (replay, entraînement).</small> | Model 3 | Archive (archive) | `dojo-0.4-395…2026-12-06` | — | [GitHub](https://github.com/blueminder/supermodel-dojo) | [3 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/supermodel-dojo-0.4-3953186-linux.tar.gz) | ✅ |

## Multi-systèmes

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **RetroArch**<br><small>Émulateur et front-end libretro multi-systèmes (cores à part).</small> | Multi-systèmes | Archive (7z) | `nightly-2026-12-19` | [Flathub](https://flathub.org/apps/org.libretro.RetroArch) | [GitHub](https://github.com/libretro/RetroArch) | [197 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/RetroArch.7z) | ✅ |
| **ares**<br><small>Suite d'émulation multi-consoles (Nintendo, Sega…).</small> | Multi-systèmes | Flatpak | `—` | [Flathub](https://flathub.org/apps/dev.ares.ares) | [Site](https://ares-emu.net/) | — | ✅ |
| **Missingno**<br><small>Émulateur multi-systèmes avec débogueur.</small> | Multi-systèmes | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.andyofniall.missingno) | [Site](https://github.com/leadweedy/missingno) | — | ✅ |

## Front-ends

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **EmulationStation Desktop Edition**<br><small>Front-end graphique pour toute votre bibliothèque de jeux.</small> | Multi-systèmes | AppImage | `3.5.0` | — | [Site](https://es-de.org/) | [125 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ES-DE_x64.AppImage) | ✅ |
| **NeoStation**<br><small>Front-end moderne pour votre bibliothèque de jeux émulés.</small> | Multi-systèmes | AppImage | `v1.0.0-rc.2+3002` | — | [GitHub](https://github.com/misobadev/neostation-frontend) | [43 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/neostation-linux-x86_64-1.0.0-rc.2%2B3002.AppImage) | ✅ |
| **ReEmu**<br><small>Front-end pour organiser et lancer votre bibliothèque de jeux émulés.</small> | Multi-systèmes | AppImage | `v0.1.25` | — | [GitHub](https://github.com/Kluis6/reemu) | [133 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ReEmu_0.1.25_amd64.AppImage) | ✅ |
| **OpenEmuX**<br><small>Front-end GTK4 pour RetroArch, inspiré d'OpenEmu.</small> | Multi-systèmes | AppImage | `v1.28.9` | — | [GitHub](https://github.com/guilhermefeitosa66/OpenEmux) | [134 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/OpenEmux-1.28.9-x86_64.AppImage) | ✅ |
| **CosmoU**<br><small>Front-end Cemu pour Wii U, avec configuration automatique et menu d'accueil.</small> | Wii U | AppImage | `v0.15.1` | — | [GitHub](https://github.com/Eryski/CosmoU) | [126 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/CosmoU-Linux-0.15.1.AppImage) | ✅ |
| **Boxshelf**<br><small>Front-end TV en 3D pour émulateurs, jeux Steam et applications multimédias.</small> | Multi-systèmes | AppImage | `v1.82.0-beta.14` | — | [GitHub](https://github.com/sassiestrhihno/boxshelf-beta) | [119 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Boxshelf-1.82.0-beta.14-linux.AppImage) | ✅ |
| **Pegasus**<br><small>Front-end personnalisable basé sur Qt.</small> | Multi-systèmes | AppImage | `—` | [Flathub](https://flathub.org/apps/org.pegasus_frontend.Pegasus) | [GitHub](https://github.com/mmatyas/pegasus-frontend) | — | ✅ |
| **NSW-Home**<br><small>Menu d'accueil à la Nintendo Switch pour lancer vos jeux Switch émulés (Ryujinx, Eden, Citron…).</small> | Nintendo Switch | AppImage | `v0.3.11` | — | [GitHub](https://github.com/daniel-madrid-07/NSW-Home) | [5 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/NSW-Home-x86_64.AppImage) | ✅ |
| **Xenia360**<br><small>Tableau de bord façon Xbox 360 pour l'émulateur Xenia (Canary, Edge) : bibliothèque de jeux et lancement à la manette.</small> | Xbox 360 | Archive (archive) | `v0.1.5` | — | [GitHub](https://github.com/xenia-360/Xenia360) | [23 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/xenia360-0.1.5-linux-x86_64.tar.gz) | ✅ |
| **RetroMul**<br><small>Émulateur multi-systèmes et front-end rétro : NES, Game Boy, Mega Drive, SNES, Neo Geo, PlayStation, Dreamcast et plus.</small> | Multi-systèmes | Archive (zip) | `v2.9.2.665` | — | [GitHub](https://github.com/HemulGM/RetroMul) | [41 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/RetroMul-linux64.zip) | ✅ |
| **RetroDECK**<br><small>Plateforme de jeu rétro tout-en-un (EmulationStation + émulateurs).</small> | Multi-systèmes | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.retrodeck.retrodeck) | [Site](https://retrodeck.net/) | — | ✅ |
| **Mednaffe**<br><small>Interface graphique pour Mednafen.</small> | Multi-systèmes | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.github.AmatCoder.mednaffe) | [Site](https://github.com/AmatCoder/mednaffe) | — | ✅ |
| **M64Py**<br><small>Interface graphique pour Mupen64Plus.</small> | N64 | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.sourceforge.m64py.M64Py) | [Site](https://github.com/mupen64plus/mupen64plus-ui-python) | — | ✅ |

## PC / Gaming

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Steam**<br><small>Boutique et launcher de jeux PC.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.valvesoftware.Steam) | [Site](https://store.steampowered.com/) | — | ✅ |
| **Epic Games Store**<br><small>Boutique et lanceur de jeux Epic Games.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.epicgames.EpicGamesLauncher) | [Site](https://store.epicgames.com/) | — | ✅ |
| **Heroic**<br><small>Launcher pour les jeux Epic, GOG et Amazon.</small> | — | AppImage | `v3.0.0-beta.3` | [Flathub](https://flathub.org/apps/com.heroicgameslauncher.hgl) | [GitHub](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher) | [164 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Heroic-3.0.0-beta.3-linux-x86_64.AppImage) | ✅ |
| **Lutris**<br><small>Plateforme de préservation du jeu vidéo sur Linux.</small> | — | AppImage | `v0.5.23` | [Flathub](https://flathub.org/apps/net.lutris.Lutris) | [GitHub](https://github.com/lutris/lutris) | [138 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Lutris-0.5.23-x86_64.AppImage) | ✅ |
| **Hydra Launcher**<br><small>Launcher de jeux PC : catalogue, téléchargements, bibliothèque et gestion de ses jeux.</small> | — | AppImage | `v5.0.3` | Flatpark | [GitHub](https://github.com/hydralauncher/hydra) | [150 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Hydra-Neo-5.0.3-7b6420b-x86_64.AppImage) | ✅ |
| **Universe**<br><small>Lanceur de jeux Linux piloté à la manette : Steam, GOG, Epic, itch.io et émulateurs.</small> | — | Archive (archive) | `v0.0.20` | — | [GitHub](https://github.com/ilyasturki/universe) | [53 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/universe-x86_64-linux.tar.gz) | ✅ |
| **Quiver Launcher**<br><small>Lanceur de portages PC, recomps et recréations de jeux consoles, avec un catalogue communautaire.</small> | — | AppImage | `v4.3.0` | — | [GitHub](https://github.com/QuiverLauncher/quiver-launcher) | [208 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/QuiverLauncher_4.3.0_amd64.AppImage) | ✅ |
| **RecompLauncher**<br><small>Lanceur de recomps PC : trouve, installe, met à jour et lance les portages natifs de jeux consoles.</small> | — | AppImage | `v0.95.0-beta.2` | — | [GitHub](https://github.com/elripalda/RecompLauncher) | [104 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/RecompLauncher_0.95.0-beta.2_amd64.AppImage) | ✅ |
| **Mango**<br><small>Front-end pour les recomps PC de jeux Nintendo (Switch, Switch 2, N64, SNES) : bibliothèque, réglages, mods et mises à jour.</small> | — | AppImage | `v0.8.2` | — | [GitHub](https://github.com/therealshulgin/mango) | [86 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Mango-x86_64.AppImage) | ✅ |
| **Bottles**<br><small>Exécuter des applications Windows avec Wine.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.usebottles.bottles) | [Site](https://usebottles.com/) | — | ✅ |
| **Minigalaxy**<br><small>Client GOG simple et léger.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.sharkwouter.Minigalaxy) | [Site](https://sharkwouter.github.io/minigalaxy/) | — | ✅ |
| **itch**<br><small>Installer, mettre à jour et jouer aux jeux indépendants.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.itch.itch) | [Site](https://itch.io/app) | — | ✅ |
| **ProtonUp-Qt**<br><small>Installer Wine et les outils de compatibilité Proton.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.davidotek.pupgui2) | [Site](https://github.com/DavidoTek/ProtonUp-Qt) | — | ✅ |
| **ProtonPlus**<br><small>Gérer les versions de Proton et de compatibilité.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.vysp3r.ProtonPlus) | [Site](https://github.com/Vysp3r/ProtonPlus) | — | ✅ |
| **Goverlay**<br><small>Configurer MangoHud, vkBasalt et les overlays de jeu.</small> | — | AppImage | `2.1.1` | [Flathub](https://flathub.org/apps/io.github.benjamimgois.goverlay) | [GitHub](https://github.com/benjamimgois/goverlay) | [65 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/goverlay-2.1.1-x86_64.AppImage) | ✅ |
| **Goverlay (RPM)**<br><small>Configurer MangoHud, vkBasalt et les overlays de jeu (paquet RPM).</small> | — | RPM | `2.1.1` | — | [GitHub](https://github.com/benjamimgois/goverlay) | [14 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/goverlay-2.1.1-x86_64.rpm) | ✅ |
| **Goverlay (nightly)**<br><small>Configurer MangoHud, vkBasalt et les overlays de jeu, build nightly (AppImage).</small> | — | AppImage | `2.1.1` | — | [GitHub](https://github.com/benjamimgois/goverlay) | [65 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/goverlay-nightly-goverlay-2.1.1-x86_64.AppImage) | ✅ |
| **Goverlay (nightly, RPM)**<br><small>Configurer MangoHud, vkBasalt et les overlays de jeu, build nightly (paquet RPM).</small> | — | RPM | `2.1.1` | — | [GitHub](https://github.com/benjamimgois/goverlay) | [14 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/goverlay-nightly-rpm-goverlay-2.1.1-x86_64.rpm) | ✅ |
| **chiaki-ng**<br><small>Remote Play PlayStation 4 et 5 sur Linux.</small> | PS5, PS4 | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.streetpea.Chiaki4deck) | [Site](https://streetpea.github.io/chiaki-ng/) | — | ✅ |
| **Discord**<br><small>Discussion vocale et communautés de joueurs.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.discordapp.Discord) | [Site](https://discord.com/) | — | ✅ |
| **OBS Studio**<br><small>Enregistrer et diffuser vos parties en direct.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.obsproject.Studio) | [Site](https://obsproject.com/) | — | ✅ |
| **Sober**<br><small>Jouer à Roblox sur Linux.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/org.vinegarhq.Sober) | [Site](https://sober.vinegarhq.org/) | — | ✅ |
| **Fightcade**<br><small>Jeu en ligne sur les classiques de l'arcade.</small> | Arcade | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.fightcade.Fightcade) | [Site](https://www.fightcade.com/) | — | ✅ |
| **PokeMMO**<br><small>MMO multijoueur basé sur les jeux Pokémon.</small> | NDS, GBA | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.pokemmo.PokeMMO) | [Site](https://pokemmo.com/) | — | ✅ |

## Utilitaires

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Game Format Converter**<br><small>Convertir les images de jeux entre formats : CHD, PBP, CSO/ZSO, RVZ, WIA, ISO, ZAR (Xbox 360), NSP/XCI (Switch), 3DS, N64, SNES…</small> | — | Archive (zip) | `v2.1.2` | — | [GitHub](https://github.com/Mr-Shizzy/Game-Format-Converter) | [0 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Game-Format-Converter-2.1.2-source.zip) | ✅ |
| **Steam ROM Manager**<br><small>Ajoute vos jeux émulés comme raccourcis Steam.</small> | — | AppImage | `v2.6.3` | — | [GitHub](https://github.com/SteamGridDB/steam-rom-manager) | [174 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Steam-ROM-Manager-2.6.3.AppImage) | — |
| **Ludusavi**<br><small>Sauvegarde et restauration des sauvegardes de jeux.</small> | — | Archive (archive) | `v0.31.0` | — | [GitHub](https://github.com/mtkennerly/ludusavi) | [14 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/ludusavi-v0.31.0-linux.tar.gz) | — |
| **Skyscraper**<br><small>Scraper de jaquettes et métadonnées pour votre bibliothèque.</small> | — | AppImage | `3.21.2` | — | [GitHub](https://github.com/Gemba/skyscraper) | [27 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/Skyscraper-3.21.2-x86_64.AppImage) | — |
| **DSMaster**<br><small>Gestion de la manette DualSense et manette virtuelle (Xbox 360, DualShock 4, DualSense).</small> | — | Archive (archive) | `v0.5.1` | — | [GitHub](https://github.com/tassak-dozu/DSMaster) | [13 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/DSMaster-v0.5.1-linux-x86_64.tar.gz) | ✅ |
| **RomSieve**<br><small>Gestion de romset 1G1R pour TOSEC, No-Intro, Redump et MAME (audit, .m3u).</small> | — | Archive (archive) | `v1.7.0` | — | [GitHub](https://github.com/madvintager/RomSieve) | [89 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/RomSieve-1.7.0-linux-x64.tar.gz) | ✅ |
| **OpenROM**<br><small>Convertit, compresse et gère les ROMs (PS1, PS2, GameCube, Wii, Saturn).</small> | — | AppImage | `v4.5.0` | — | [GitHub](https://github.com/M5Devs/OpenROM) | [22 MB](https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/latest/OpenROM-v4.5.0_Linux_x86_64.AppImage) | ✅ |
| **Flatseal**<br><small>Gérer les permissions des applications Flatpak.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.github.tchx84.Flatseal) | [Site](https://github.com/tchx84/Flatseal) | — | ✅ |
| **Protontricks**<br><small>Correctifs et composants Windows pour les jeux Proton.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.github.Matoking.protontricks) | [Site](https://github.com/Matoking/protontricks) | — | ✅ |
| **Warehouse**<br><small>Inspecter et gérer les applications Flatpak installées.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.flattool.Warehouse) | [Site](https://github.com/flattool/warehouse) | — | ✅ |
| **BoxBuddy**<br><small>Gérer des conteneurs Distrobox en interface graphique.</small> | — | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.dvlv.boxbuddyrs) | [Site](https://github.com/Dvlv/BoxBuddyRS) | — | ✅ |
| **ModLoader64**<br><small>Chargement de mods en réseau pour jeux Nintendo 64.</small> | N64 | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.hylianmodding.modloader64) | [Site](https://modloader64.com/) | — | ✅ |

## BIOS

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **BIOS PlayStation**<br><small>Fichiers BIOS PlayStation 1 attendus par les émulateurs PS1.</small> | PS1 | Page BIOS | `—` | — | — | — | — |
| **BIOS PlayStation 2**<br><small>Fichiers BIOS PlayStation 2 attendus par PCSX2.</small> | PS2 | Page BIOS | `—` | — | — | — | — |
| **Firmware PlayStation 3**<br><small>Firmware PS3 (PUP) attendu par RPCS3.</small> | PS3 | Page BIOS | `—` | — | — | — | — |

## Autres

| Application | Système | Format | Version | Flathub | Amont | Notre miroir | Icône |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| **Stella**<br><small>Émulateur Atari 2600.</small> | Atari 2600 | Flatpak | `—` | [Flathub](https://flathub.org/apps/io.github.stella_emu.Stella) | [Site](https://stella-emu.github.io/) | — | ✅ |
| **openMSX**<br><small>Émulateur MSX très précis.</small> | MSX | Flatpak | `—` | [Flathub](https://flathub.org/apps/org.openmsx.openMSX) | [Site](https://openmsx.org/) | — | ✅ |
| **DOSBox-X**<br><small>Émulateur DOS avec son et graphismes.</small> | DOS | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.dosbox_x.DOSBox-X) | [Site](https://dosbox-x.com/) | — | ✅ |
| **BigPEmu**<br><small>Émulateur Atari Jaguar.</small> | Atari Jaguar | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.richwhitehouse.BigPEmu) | [Site](https://richwhitehouse.com/index.php?content=inc_projects.php) | — | ✅ |
| **Emulicious**<br><small>Émulateur multi-systèmes avec débogueur.</small> | GB, GBC, GBA, Master System, Game Gear, MSX | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.emulicious.Emulicious) | [Site](https://emulicious.net/) | — | ✅ |
| **Amiberry**<br><small>Émulateur Amiga optimisé.</small> | Amiga | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.blitterstudio.amiberry) | [Site](https://amiberry.com/) | — | ✅ |
| **VICE**<br><small>Émulateur Commodore polyvalent.</small> | Commodore 64, C128, VIC-20 | Flatpak | `—` | [Flathub](https://flathub.org/apps/net.sf.VICE) | [Site](https://vice-emu.sourceforge.io/) | — | ✅ |
| **DOSBox**<br><small>Émulateur DOS classique pour les jeux d'époque.</small> | DOS | Flatpak | `—` | [Flathub](https://flathub.org/apps/com.dosbox.DOSBox) | [Site](https://www.dosbox.com/) | — | ✅ |

## Ce qui manque

- **51 entrées** n'ont pas de fichier miroir. La plupart s'installent seulement par Flathub, ou utilisent un lien direct.
- **6 entrées** n'ont pas d'icône.

### Entrées sans fichier miroir

| Entrée | Format | Raison |
| --- | --- | --- |
| Pegasus | AppImage | Aucun asset trouvé |
| BIOS PlayStation | Page BIOS | Aucun asset trouvé |
| BIOS PlayStation 2 | Page BIOS | Aucun asset trouvé |
| Firmware PlayStation 3 | Page BIOS | Aucun asset trouvé |
| Steam | Flatpak | Flatpak seulement |
| Epic Games Store | Flatpak | Flatpak seulement |
| Bottles | Flatpak | Flatpak seulement |
| Minigalaxy | Flatpak | Flatpak seulement |
| itch | Flatpak | Flatpak seulement |
| ProtonUp-Qt | Flatpak | Flatpak seulement |
| ProtonPlus | Flatpak | Flatpak seulement |
| chiaki-ng | Flatpak | Flatpak seulement |
| Discord | Flatpak | Flatpak seulement |
| OBS Studio | Flatpak | Flatpak seulement |
| Sober | Flatpak | Flatpak seulement |
| RetroDECK | Flatpak | Flatpak seulement |
| Flatseal | Flatpak | Flatpak seulement |
| Protontricks | Flatpak | Flatpak seulement |
| Warehouse | Flatpak | Flatpak seulement |
| BoxBuddy | Flatpak | Flatpak seulement |
| shadPS4 | Flatpak | Flatpak seulement |
| Play! | Flatpak | Flatpak seulement |
| Nestopia | Flatpak | Flatpak seulement |
| DeSmuME | Flatpak | Flatpak seulement |
| Snes9x | Flatpak | Flatpak seulement |
| mGBA | Flatpak | Flatpak seulement |
| Stella | Flatpak | Flatpak seulement |
| openMSX | Flatpak | Flatpak seulement |
| DOSBox-X | Flatpak | Flatpak seulement |
| bsnes | Flatpak | Flatpak seulement |
| puNES | Flatpak | Flatpak seulement |
| SameBoy | Flatpak | Flatpak seulement |
| GB Enhanced+ | Flatpak | Flatpak seulement |
| VisualBoyAdvance-M | Flatpak | Flatpak seulement |
| Gopher64 | Flatpak | Flatpak seulement |
| Parallel Launcher | Flatpak | Flatpak seulement |
| BlastEm | Flatpak | Flatpak seulement |
| Kega Fusion | Flatpak | Flatpak seulement |
| Supermodel | Flatpak | Flatpak seulement |
| BigPEmu | Flatpak | Flatpak seulement |
| Emulicious | Flatpak | Flatpak seulement |
| Amiberry | Flatpak | Flatpak seulement |
| ares | Flatpak | Flatpak seulement |
| Missingno | Flatpak | Flatpak seulement |
| VICE | Flatpak | Flatpak seulement |
| DOSBox | Flatpak | Flatpak seulement |
| Mednaffe | Flatpak | Flatpak seulement |
| M64Py | Flatpak | Flatpak seulement |
| ModLoader64 | Flatpak | Flatpak seulement |
| Fightcade | Flatpak | Flatpak seulement |
| PokeMMO | Flatpak | Flatpak seulement |

Pour remettre cette page à jour après un changement dans `sources.yml`, lancez `python3 tools/wiki_inventory.py`.

### Entrées sans icône

Steam ROM Manager, Ludusavi, Skyscraper, BIOS PlayStation, BIOS PlayStation 2, Firmware PlayStation 3

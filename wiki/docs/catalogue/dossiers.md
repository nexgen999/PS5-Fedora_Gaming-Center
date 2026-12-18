---
title: Dossiers d'application
---

<!-- Page générée par `tools/wiki_folders.py` : ne pas éditer à la main. -->

# Dossiers d'application

Chaque application installe son AppImage dans son propre dossier. Ensuite, elle crée ses dossiers de configuration, de données et de BIOS dans votre compte. Cette page liste les deux, application par application.

!!! info "Les chemins suivent votre compte"
    `~` est le dossier de votre compte, par exemple `/home/ps5`. Si `XDG_CONFIG_HOME` ou `XDG_DATA_HOME` sont définis, remplacez `~/.config` et `~/.local/share` par leur valeur.

## Dossiers communs

| | |
| --- | --- |
| AppImage installée | `~/.local/share/emu-center/apps/<application>/` |
| Raccourci du menu | `~/.local/share/applications/emu-center-<application>.desktop` |
| Plugins (métadonnées) | `~/.local/share/emu-center/plugins/` |

!!! warning "Aucun BIOS n'est téléchargé"
    Gaming Center ne fournit aucun BIOS ni firmware. Déposez les vôtres dans le dossier indiqué.

## Comment ouvrir un dossier

Dans Gaming Center, ouvrez la fiche de l'application : chaque dossier a un bouton qui l'ouvre directement. Pour retrouver les dossiers vous-même, suivez la page [Trouver les dossiers](trouver-dossiers.md).

## Émulateurs Sony

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/duckstation.png" width="28" alt=""> | **DuckStation** | <code>~/.local/share/emu-center/apps/duckstation/</code><br><small><code>DuckStation.AppImage</code></small> | — | <code>~/.local/share/duckstation</code> | <code>~/.local/share/duckstation/bios</code> |
| <img src="../../assets/icons/pcsx2.png" width="28" alt=""> | **PCSX2** | <code>~/.local/share/emu-center/apps/pcsx2/</code><br><small><code>pcsx2.AppImage</code></small> | <code>~/.config/PCSX2</code> | — | <code>~/.config/PCSX2/bios</code> |
| <img src="../../assets/icons/pcsx2x6.png" width="28" alt=""> | **pcsx2x6** | <code>~/.local/share/emu-center/apps/pcsx2x6/</code><br><small><code>pcsx2x6.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/play-emu.png" width="28" alt=""> | **Play!** | Flatpak<br><small><code>org.purei.Play</code></small> | <code>~/.var/app/org.purei.Play</code> | — | — |
| <img src="../../assets/icons/ppsspp.png" width="28" alt=""> | **PPSSPP** | <code>~/.local/share/emu-center/apps/ppsspp/</code><br><small><code>PPSSPP.AppImage</code></small> | <code>~/.config/ppsspp</code> | <code>~/.config/ppsspp/PSP</code> | — |
| <img src="../../assets/icons/rpcs3.png" width="28" alt=""> | **RPCS3** | <code>~/.local/share/emu-center/apps/rpcs3/</code><br><small><code>rpcs3.AppImage</code></small> | <code>~/.config/rpcs3</code> | — | <code>~/.config/rpcs3/dev_flash</code><br><small>Le firmware s'installe depuis le menu de RPCS3, avec votre fichier PUP.</small> |
| <img src="../../assets/icons/shadps4.png" width="28" alt=""> | **shadPS4** | Flatpak<br><small><code>net.shadps4.shadPS4</code></small> | <code>~/.var/app/net.shadps4.shadPS4</code> | — | — |
| <img src="../../assets/icons/vita3k.png" width="28" alt=""> | **Vita3K** | <code>~/.local/share/emu-center/apps/vita3k/</code><br><small><code>Vita3K.AppImage</code></small> | <code>~/.config/Vita3K</code> | <code>~/.local/share/Vita3K</code> | <code>~/.local/share/Vita3K/Vita3K</code><br><small>Le firmware s'installe depuis le menu de Vita3K, avec votre fichier PUP.</small> |

## Émulateurs Nintendo

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/azahar.png" width="28" alt=""> | **Azahar** | <code>~/.local/share/emu-center/apps/azahar/</code><br><small><code>azahar.AppImage</code></small> | <code>~/.config/azahar-emu</code> | <code>~/.local/share/azahar-emu</code> | <code>~/.local/share/azahar-emu/sysdata</code><br><small>Le fichier attendu est keys.txt.</small> |
| <img src="../../assets/icons/azaharplus.png" width="28" alt=""> | **AzaharPlus** | <code>~/.local/share/emu-center/apps/azaharplus/</code><br><small><code>azaharplus.AppImage</code></small> | <code>~/.config/azaharplus-emu</code> | <code>~/.local/share/azaharplus-emu</code> | <code>~/.local/share/azaharplus-emu/sysdata</code><br><small>Le fichier attendu est keys.txt.</small> |
| <img src="../../assets/icons/bsnes.png" width="28" alt=""> | **bsnes** | Flatpak<br><small><code>dev.bsnes.bsnes</code></small> | <code>~/.var/app/dev.bsnes.bsnes</code> | — | — |
| <img src="../../assets/icons/cemu.png" width="28" alt=""> | **Cemu** | <code>~/.local/share/emu-center/apps/cemu/</code><br><small><code>Cemu.AppImage</code></small> | <code>~/.config/Cemu</code> | <code>~/.local/share/Cemu</code> | — |
| <img src="../../assets/icons/citron-nextendo.png" width="28" alt=""> | **Citron Nextendo** | <code>~/.local/share/emu-center/apps/citron-nextendo/</code><br><small><code>Citron-Nextendo.AppImage</code></small> | <code>~/.config/citron</code> | <code>~/.local/share/citron</code> | <code>~/.local/share/citron/keys</code> |
| <img src="../../assets/icons/citron-nextendo-nopgo.png" width="28" alt=""> | **Citron Nextendo (NoPGO)** | <code>~/.local/share/emu-center/apps/citron-nextendo-nopgo/</code><br><small><code>Citron-Nextendo-NoPGO.AppImage</code></small> | <code>~/.config/citron</code> | <code>~/.local/share/citron</code> | <code>~/.local/share/citron/keys</code> |
| <img src="../../assets/icons/desmume.png" width="28" alt=""> | **DeSmuME** | Flatpak<br><small><code>org.desmume.DeSmuME</code></small> | <code>~/.var/app/org.desmume.DeSmuME</code> | — | — |
| <img src="../../assets/icons/dolphin.png" width="28" alt=""> | **Dolphin** | <code>~/.local/share/emu-center/apps/dolphin/</code><br><small><code>dolphin-emu.AppImage</code></small> | <code>~/.config/dolphin-emu</code> | <code>~/.local/share/dolphin-emu</code> | — |
| <img src="../../assets/icons/eden-nightly.png" width="28" alt=""> | **Eden (nightly)** | <code>~/.local/share/emu-center/apps/eden-nightly/</code><br><small><code>Eden-Nightly.AppImage</code></small> | <code>~/.config/eden</code> | <code>~/.local/share/eden</code> | <code>~/.local/share/eden/keys</code> |
| <img src="../../assets/icons/eden.png" width="28" alt=""> | **Eden (stable)** | <code>~/.local/share/emu-center/apps/eden/</code><br><small><code>Eden.AppImage</code></small> | <code>~/.config/eden</code> | <code>~/.local/share/eden</code> | <code>~/.local/share/eden/keys</code> |
| <img src="../../assets/icons/gbe-plus.png" width="28" alt=""> | **GB Enhanced+** | Flatpak<br><small><code>com.github.shonumi.gbe-plus</code></small> | <code>~/.var/app/com.github.shonumi.gbe-plus</code> | — | — |
| <img src="../../assets/icons/gopher64.png" width="28" alt=""> | **Gopher64** | Flatpak<br><small><code>io.github.gopher64.gopher64</code></small> | <code>~/.var/app/io.github.gopher64.gopher64</code> | — | — |
| <img src="../../assets/icons/lichii.png" width="28" alt=""> | **Lichii** | <code>~/.local/share/emu-center/apps/lichii/</code><br><small><code>Lichii.AppImage</code></small> | <code>~/.config/lichii</code> | <code>~/.local/share/lichii</code> | <code>~/.local/share/lichii/keys</code> |
| <img src="../../assets/icons/mgba.png" width="28" alt=""> | **mGBA** | Flatpak<br><small><code>io.mgba.mGBA</code></small> | <code>~/.var/app/io.mgba.mGBA</code> | — | — |
| <img src="../../assets/icons/nestopia.png" width="28" alt=""> | **Nestopia** | Flatpak<br><small><code>ca._0ldsk00l.Nestopia</code></small> | <code>~/.var/app/ca._0ldsk00l.Nestopia</code> | — | — |
| <img src="../../assets/icons/parallel-launcher.png" width="28" alt=""> | **Parallel Launcher** | Flatpak<br><small><code>ca.parallel_launcher.ParallelLauncher</code></small> | <code>~/.var/app/ca.parallel_launcher.ParallelLauncher</code> | — | — |
| <img src="../../assets/icons/punes.png" width="28" alt=""> | **puNES** | Flatpak<br><small><code>io.github.punesemu.puNES</code></small> | <code>~/.var/app/io.github.punesemu.puNES</code> | — | — |
| <img src="../../assets/icons/ryubing.png" width="28" alt=""> | **Ryubing (Ryujinx)** | <code>~/.local/share/emu-center/apps/ryubing/</code><br><small><code>Ryujinx.AppImage</code></small> | <code>~/.config/Ryujinx</code> | — | <code>~/.config/Ryujinx/system</code> |
| <img src="../../assets/icons/ryujinx-nextendo.png" width="28" alt=""> | **Ryujinx-Nextendo** | <code>~/.local/share/emu-center/apps/ryujinx-nextendo/</code><br><small><code>Ryujinx.sh</code></small><br><small>Archive</small> | <code>~/.config/Ryujinx</code> | — | <code>~/.config/Ryujinx/system</code> |
| <img src="../../assets/icons/sameboy.png" width="28" alt=""> | **SameBoy** | Flatpak<br><small><code>io.github.sameboy.SameBoy</code></small> | <code>~/.var/app/io.github.sameboy.SameBoy</code> | — | — |
| <img src="../../assets/icons/scarletnx.png" width="28" alt=""> | **ScarletNX** | <code>~/.local/share/emu-center/apps/scarletnx/</code><br><small><code>ScarletNX.AppImage</code></small> | <code>~/.config/scarletnx</code> | <code>~/.local/share/scarletnx</code> | <code>~/.local/share/scarletnx</code><br><small>Les clés vont dans le dossier de données ou dans ~/.switch.</small> |
| <img src="../../assets/icons/skyemu.png" width="28" alt=""> | **SkyEmu** | <code>~/.local/share/emu-center/apps/skyemu/</code><br><small><code>SkyEmu</code></small><br><small>Archive</small> | — | — | — |
| <img src="../../assets/icons/snes9x.png" width="28" alt=""> | **Snes9x** | Flatpak<br><small><code>com.snes9x.Snes9x</code></small> | <code>~/.var/app/com.snes9x.Snes9x</code> | — | — |
| <img src="../../assets/icons/vbam.png" width="28" alt=""> | **VisualBoyAdvance-M** | Flatpak<br><small><code>com.vba_m.visualboyadvance-m</code></small> | <code>~/.var/app/com.vba_m.visualboyadvance-m</code> | — | — |

## Émulateurs Sega

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/blastem.png" width="28" alt=""> | **BlastEm** | Flatpak<br><small><code>com.retrodev.blastem</code></small> | <code>~/.var/app/com.retrodev.blastem</code> | — | — |
| <img src="../../assets/icons/erings.png" width="28" alt=""> | **erings** | <code>~/.local/share/emu-center/apps/erings/</code><br><small><code>erings.AppImage</code></small> | — | <code>~/.local/share/erings</code> | <code>~/.local/share/erings</code><br><small>Déposez le BIOS ici, puis choisissez-le dans les réglages d'erings.</small> |
| <img src="../../assets/icons/flycast.png" width="28" alt=""> | **Flycast** | <code>~/.local/share/emu-center/apps/flycast/</code><br><small><code>flycast.AppImage</code></small> | <code>~/.config/flycast</code> | — | <code>~/.local/share/flycast</code> |
| <img src="../../assets/icons/gearsystem.png" width="28" alt=""> | **Gearsystem** | <code>~/.local/share/emu-center/apps/gearsystem/</code><br><small><code>gearsystem</code></small><br><small>Archive</small> | — | — | — |
| <img src="../../assets/icons/hollycast.png" width="28" alt=""> | **Hollycast** | <code>~/.local/share/emu-center/apps/hollycast/</code><br><small><code>Hollycast-x86_64.AppImage</code></small><br><small>Archive</small> | — | — | — |
| <img src="../../assets/icons/kega-fusion.png" width="28" alt=""> | **Kega Fusion** | Flatpak<br><small><code>com.carpeludum.KegaFusion</code></small> | <code>~/.var/app/com.carpeludum.KegaFusion</code> | — | — |
| <img src="../../assets/icons/ymir.png" width="28" alt=""> | **Ymir** | <code>~/.local/share/emu-center/apps/ymir/</code><br><small><code>ymir-sdl3</code></small><br><small>Archive</small> | <code>~/.local/share/Ymir</code> | <code>~/.local/share/Ymir</code> | <code>~/.local/share/Ymir/roms/ipl</code> |

## Émulateurs Microsoft

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/xbased.png" width="28" alt=""> | **xbased** | <code>~/.local/share/emu-center/apps/xbased/</code><br><small><code>xbased.AppImage</code></small> | <code>~/.local/share/xbased</code> | — | — |
| <img src="../../assets/icons/xemu.png" width="28" alt=""> | **xemu** | <code>~/.local/share/emu-center/apps/xemu/</code><br><small><code>xemu.AppImage</code></small> | — | <code>~/.local/share/xemu/xemu</code> | <code>~/.local/share/xemu/xemu</code><br><small>Déposez les fichiers ici, puis choisissez-les dans les réglages de xemu.</small> |
| <img src="../../assets/icons/xenia-canary.png" width="28" alt=""> | **Xenia Canary** | <code>~/.local/share/emu-center/apps/xenia-canary/</code><br><small><code>xenia_canary.AppImage</code></small> | <code>~/.local/share/Xenia</code> | — | — |
| <img src="../../assets/icons/xenia-edge.png" width="28" alt=""> | **Xenia Edge** | <code>~/.local/share/emu-center/apps/xenia-edge/</code><br><small><code>xenia_edge.AppImage</code></small> | <code>~/.local/share/Xenia</code> | — | — |

## Arcade

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/arcadeduck.png" width="28" alt=""> | **ArcadeDuck** | <code>~/.local/share/emu-center/apps/arcadeduck/</code><br><small><code>arcadeduck.AppImage</code></small> | — | <code>~/.local/share/arcadeduck</code> | <code>~/.local/share/arcadeduck/bios</code> |
| <img src="../../assets/icons/mame.png" width="28" alt=""> | **MAME** | <code>~/.local/share/emu-center/apps/mame/</code><br><small><code>mame</code></small><br><small>Archive</small> | <code>~/.mame</code> | — | <code>~/.mame/roms</code><br><small>Les BIOS sont des romsets (naomi.zip, neogeo.zip…), pas un dossier BIOS.</small> |
| <img src="../../assets/icons/supermodel.png" width="28" alt=""> | **Supermodel** | Flatpak<br><small><code>com.supermodel3.Supermodel</code></small> | <code>~/.var/app/com.supermodel3.Supermodel</code> | — | — |
| <img src="../../assets/icons/supermodel-dojo.png" width="28" alt=""> | **Supermodel Dojo** | <code>~/.local/share/emu-center/apps/supermodel-dojo/</code><br><small><code>supermodel</code></small><br><small>Archive</small> | <code>~/.config/supermodel-dojo</code> | <code>~/.local/share/supermodel-dojo</code> | — |

## Multi-systèmes

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/ares.png" width="28" alt=""> | **ares** | Flatpak<br><small><code>dev.ares.ares</code></small> | <code>~/.var/app/dev.ares.ares</code> | — | — |
| <img src="../../assets/icons/missingno.png" width="28" alt=""> | **Missingno** | Flatpak<br><small><code>net.andyofniall.missingno</code></small> | <code>~/.var/app/net.andyofniall.missingno</code> | — | — |
| <img src="../../assets/icons/retroarch.png" width="28" alt=""> | **RetroArch** | <code>~/.local/share/emu-center/apps/retroarch/</code><br><small><code>RetroArch-Linux-x86_64.AppImage</code></small><br><small>Archive</small> | <code>~/.config/retroarch</code> | — | <code>~/.config/retroarch/system</code> |

## Autres émulateurs

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/amiberry.png" width="28" alt=""> | **Amiberry** | Flatpak<br><small><code>com.blitterstudio.amiberry</code></small> | <code>~/.var/app/com.blitterstudio.amiberry</code> | — | — |
| <img src="../../assets/icons/bigpemu.png" width="28" alt=""> | **BigPEmu** | Flatpak<br><small><code>com.richwhitehouse.BigPEmu</code></small> | <code>~/.var/app/com.richwhitehouse.BigPEmu</code> | — | — |
| <img src="../../assets/icons/dosbox.png" width="28" alt=""> | **DOSBox** | Flatpak<br><small><code>com.dosbox.DOSBox</code></small> | <code>~/.var/app/com.dosbox.DOSBox</code> | — | — |
| <img src="../../assets/icons/dosbox-x.png" width="28" alt=""> | **DOSBox-X** | Flatpak<br><small><code>com.dosbox_x.DOSBox-X</code></small> | <code>~/.var/app/com.dosbox_x.DOSBox-X</code> | — | — |
| <img src="../../assets/icons/emulicious.png" width="28" alt=""> | **Emulicious** | Flatpak<br><small><code>net.emulicious.Emulicious</code></small> | <code>~/.var/app/net.emulicious.Emulicious</code> | — | — |
| <img src="../../assets/icons/openmsx.png" width="28" alt=""> | **openMSX** | Flatpak<br><small><code>org.openmsx.openMSX</code></small> | <code>~/.var/app/org.openmsx.openMSX</code> | — | — |
| <img src="../../assets/icons/stella.png" width="28" alt=""> | **Stella** | Flatpak<br><small><code>io.github.stella_emu.Stella</code></small> | <code>~/.var/app/io.github.stella_emu.Stella</code> | — | — |
| <img src="../../assets/icons/vice.png" width="28" alt=""> | **VICE** | Flatpak<br><small><code>net.sf.VICE</code></small> | <code>~/.var/app/net.sf.VICE</code> | — | — |

## Front-ends émulateur

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/boxshelf.png" width="28" alt=""> | **Boxshelf** | <code>~/.local/share/emu-center/apps/boxshelf/</code><br><small><code>Boxshelf.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/cosmou.png" width="28" alt=""> | **CosmoU** | <code>~/.local/share/emu-center/apps/cosmou/</code><br><small><code>CosmoU.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/es-de.png" width="28" alt=""> | **EmulationStation Desktop Edition** | <code>~/.local/share/emu-center/apps/es-de/</code><br><small><code>ES-DE.AppImage</code></small> | <code>~/ES-DE</code> | — | — |
| <img src="../../assets/icons/m64py.png" width="28" alt=""> | **M64Py** | Flatpak<br><small><code>net.sourceforge.m64py.M64Py</code></small> | <code>~/.var/app/net.sourceforge.m64py.M64Py</code> | — | — |
| <img src="../../assets/icons/mednaffe.png" width="28" alt=""> | **Mednaffe** | Flatpak<br><small><code>com.github.AmatCoder.mednaffe</code></small> | <code>~/.var/app/com.github.AmatCoder.mednaffe</code> | — | — |
| <img src="../../assets/icons/nsw-home.png" width="28" alt=""> | **NSW-Home** | <code>~/.local/share/emu-center/apps/nsw-home/</code><br><small><code>NSW-Home.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/openemux.png" width="28" alt=""> | **OpenEmuX** | <code>~/.local/share/emu-center/apps/openemux/</code><br><small><code>OpenEmux.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/pegasus.png" width="28" alt=""> | **Pegasus** | <code>~/.local/share/emu-center/apps/pegasus/</code><br><small><code>pegasus-fe.AppImage</code></small> | <code>~/.config/pegasus-frontend</code> | — | — |
| <img src="../../assets/icons/reemu.png" width="28" alt=""> | **ReEmu** | <code>~/.local/share/emu-center/apps/reemu/</code><br><small><code>ReEmu.AppImage</code></small> | <code>~/.local/share/com.reemu.desktop</code> | — | — |
| <img src="../../assets/icons/retrodeck.png" width="28" alt=""> | **RetroDECK** | Flatpak<br><small><code>net.retrodeck.retrodeck</code></small> | <code>~/.var/app/net.retrodeck.retrodeck</code> | — | — |
| <img src="../../assets/icons/retromul.png" width="28" alt=""> | **RetroMul** | <code>~/.local/share/emu-center/apps/retromul/</code><br><small><code>RetroMul</code></small><br><small>Archive</small> | — | — | — |
| <img src="../../assets/icons/xenia360.png" width="28" alt=""> | **Xenia360** | <code>~/.local/share/emu-center/apps/xenia360/</code><br><small><code>xenia360</code></small><br><small>Archive</small> | — | <code>~/.local/share/xenia360</code> | — |

## Utilitaires

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/boxbuddy.png" width="28" alt=""> | **BoxBuddy** | Flatpak<br><small><code>io.github.dvlv.boxbuddyrs</code></small> | — | — | — |
| <img src="../../assets/icons/dsmaster.png" width="28" alt=""> | **DSMaster** | <code>~/.local/share/emu-center/apps/dsmaster/</code><br><small><code>dsmaster</code></small><br><small>Archive</small> | <code>~/.config/DSMaster</code> | — | — |
| <img src="../../assets/icons/flatseal.png" width="28" alt=""> | **Flatseal** | Flatpak<br><small><code>com.github.tchx84.Flatseal</code></small> | — | — | — |
| <img src="../../assets/icons/game-format-converter.png" width="28" alt=""> | **Game Format Converter** | <code>~/.local/share/emu-center/apps/game-format-converter/</code><br><small><code>chd-manager.sh</code></small><br><small>Archive</small> | — | — | — |
| <img src="../../assets/icons/ludusavi.png" width="28" alt=""> | **Ludusavi** | <code>~/.local/share/emu-center/apps/ludusavi/</code><br><small><code>ludusavi</code></small><br><small>Archive</small> | <code>~/.config/ludusavi</code> | — | — |
| <img src="../../assets/icons/modloader64.png" width="28" alt=""> | **ModLoader64** | Flatpak<br><small><code>com.hylianmodding.modloader64</code></small> | <code>~/.var/app/com.hylianmodding.modloader64</code> | — | — |
| <img src="../../assets/icons/openrom.png" width="28" alt=""> | **OpenROM** | <code>~/.local/share/emu-center/apps/openrom/</code><br><small><code>OpenROM.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/protontricks.png" width="28" alt=""> | **Protontricks** | Flatpak<br><small><code>com.github.Matoking.protontricks</code></small> | — | — | — |
| <img src="../../assets/icons/romsieve.png" width="28" alt=""> | **RomSieve** | <code>~/.local/share/emu-center/apps/romsieve/</code><br><small><code>RomSieve</code></small><br><small>Archive</small> | — | — | — |
| <img src="../../assets/icons/skyscraper.png" width="28" alt=""> | **Skyscraper** | <code>~/.local/share/emu-center/apps/skyscraper/</code><br><small><code>Skyscraper.AppImage</code></small> | <code>~/.skyscraper</code> | — | — |
| <img src="../../assets/icons/steam-rom-manager.png" width="28" alt=""> | **Steam ROM Manager** | <code>~/.local/share/emu-center/apps/steam-rom-manager/</code><br><small><code>steam-rom-manager.AppImage</code></small> | <code>~/.config/steam-rom-manager</code> | — | — |
| <img src="../../assets/icons/warehouse.png" width="28" alt=""> | **Warehouse** | Flatpak<br><small><code>io.github.flattool.Warehouse</code></small> | — | — | — |

## Applications PC

| Icône | Application | Installation | Configuration | Données | BIOS / firmware |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/icons/bottles.png" width="28" alt=""> | **Bottles** | Flatpak<br><small><code>com.usebottles.bottles</code></small> | <code>~/.var/app/com.usebottles.bottles</code> | — | — |
| <img src="../../assets/icons/chiaki-ng.png" width="28" alt=""> | **chiaki-ng** | Flatpak<br><small><code>io.github.streetpea.Chiaki4deck</code></small> | <code>~/.var/app/io.github.streetpea.Chiaki4deck</code> | — | — |
| <img src="../../assets/icons/discord.png" width="28" alt=""> | **Discord** | Flatpak<br><small><code>com.discordapp.Discord</code></small> | <code>~/.var/app/com.discordapp.Discord</code> | — | — |
| <img src="../../assets/icons/epic-games.png" width="28" alt=""> | **Epic Games Store** | Flatpak<br><small><code>com.epicgames.EpicGamesLauncher</code></small> | <code>~/.var/app/com.epicgames.EpicGamesLauncher</code> | — | — |
| <img src="../../assets/icons/fightcade.png" width="28" alt=""> | **Fightcade** | Flatpak<br><small><code>com.fightcade.Fightcade</code></small> | <code>~/.var/app/com.fightcade.Fightcade</code> | — | — |
| <img src="../../assets/icons/goverlay.png" width="28" alt=""> | **Goverlay** | <code>~/.local/share/emu-center/apps/goverlay/</code><br><small><code>Goverlay.AppImage</code></small> | <code>~/.config/goverlay</code> | <code>~/.config/MangoHud</code> | — |
| <img src="../../assets/icons/goverlay-nightly.png" width="28" alt=""> | **Goverlay (nightly)** | <code>~/.local/share/emu-center/apps/goverlay-nightly/</code><br><small><code>Goverlay-Nightly.AppImage</code></small> | <code>~/.config/goverlay</code> | <code>~/.config/MangoHud</code> | — |
| <img src="../../assets/icons/goverlay-nightly-rpm.png" width="28" alt=""> | **Goverlay (nightly, RPM)** | <code>~/.local/share/emu-center/apps/goverlay-nightly-rpm/</code> | <code>~/.config/goverlay</code> | <code>~/.config/MangoHud</code> | — |
| <img src="../../assets/icons/goverlay-rpm.png" width="28" alt=""> | **Goverlay (RPM)** | <code>~/.local/share/emu-center/apps/goverlay-rpm/</code> | <code>~/.config/goverlay</code> | <code>~/.config/MangoHud</code> | — |
| <img src="../../assets/icons/heroic.png" width="28" alt=""> | **Heroic** | <code>~/.local/share/emu-center/apps/heroic/</code><br><small><code>Heroic.AppImage</code></small> | <code>~/.config/heroic</code> | — | — |
| <img src="../../assets/icons/hydra.png" width="28" alt=""> | **Hydra Launcher** | <code>~/.local/share/emu-center/apps/hydra/</code><br><small><code>Hydra.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/itch.png" width="28" alt=""> | **itch** | Flatpak<br><small><code>io.itch.itch</code></small> | <code>~/.var/app/io.itch.itch</code> | — | — |
| <img src="../../assets/icons/lutris.png" width="28" alt=""> | **Lutris** | <code>~/.local/share/emu-center/apps/lutris/</code><br><small><code>Lutris.AppImage</code></small> | <code>~/.config/lutris</code> | — | — |
| <img src="../../assets/icons/mango.png" width="28" alt=""> | **Mango** | <code>~/.local/share/emu-center/apps/mango/</code><br><small><code>Mango.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/minigalaxy.png" width="28" alt=""> | **Minigalaxy** | Flatpak<br><small><code>io.github.sharkwouter.Minigalaxy</code></small> | <code>~/.var/app/io.github.sharkwouter.Minigalaxy</code> | — | — |
| <img src="../../assets/icons/obs-studio.png" width="28" alt=""> | **OBS Studio** | Flatpak<br><small><code>com.obsproject.Studio</code></small> | <code>~/.var/app/com.obsproject.Studio</code> | — | — |
| <img src="../../assets/icons/pokemmo.png" width="28" alt=""> | **PokeMMO** | Flatpak<br><small><code>com.pokemmo.PokeMMO</code></small> | <code>~/.var/app/com.pokemmo.PokeMMO</code> | — | — |
| <img src="../../assets/icons/protonplus.png" width="28" alt=""> | **ProtonPlus** | Flatpak<br><small><code>com.vysp3r.ProtonPlus</code></small> | <code>~/.var/app/com.vysp3r.ProtonPlus</code> | — | — |
| <img src="../../assets/icons/protonup-qt.png" width="28" alt=""> | **ProtonUp-Qt** | Flatpak<br><small><code>net.davidotek.pupgui2</code></small> | <code>~/.var/app/net.davidotek.pupgui2</code> | — | — |
| <img src="../../assets/icons/quiver.png" width="28" alt=""> | **Quiver Launcher** | <code>~/.local/share/emu-center/apps/quiver/</code><br><small><code>QuiverLauncher.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/recomplauncher.png" width="28" alt=""> | **RecompLauncher** | <code>~/.local/share/emu-center/apps/recomplauncher/</code><br><small><code>RecompLauncher.AppImage</code></small> | — | — | — |
| <img src="../../assets/icons/sober.png" width="28" alt=""> | **Sober** | Flatpak<br><small><code>org.vinegarhq.Sober</code></small> | <code>~/.var/app/org.vinegarhq.Sober</code> | — | — |
| <img src="../../assets/icons/steam.png" width="28" alt=""> | **Steam** | Flatpak<br><small><code>com.valvesoftware.Steam</code></small> | <code>~/.var/app/com.valvesoftware.Steam</code> | — | — |
| <img src="../../assets/icons/universe.png" width="28" alt=""> | **Universe** | <code>~/.local/share/emu-center/apps/universe/</code><br><small><code>universe-desktop</code></small><br><small>Archive</small> | <code>~/.config/universe</code> | — | — |

## Dossiers à confirmer

Ces applications n'ont pas de dossier confirmé. Les chemins affichés sont des suppositions. Lancez l'application une fois, puis comparez avec votre machine.

| Icône | Application | Ce qu'il faut vérifier | Chemin supposé |
| --- | --- | --- | --- |
| <img src="../../assets/icons/eglantine.png" width="28" alt=""> | **Eglantine** | dossiers non confirmés (aucune documentation publique) | <code>~/.config/eglantine</code> |
| <img src="../../assets/icons/flycast-dojo.png" width="28" alt=""> | **Flycast Dojo** | dossiers déduits de la fourche Flycast | <code>~/.config/flycast-dojo</code>, <code>~/.local/share/flycast-dojo</code> |
| <img src="../../assets/icons/hades.png" width="28" alt=""> | **Hades** | dossier de configuration non confirmé | <code>~/.config/hades</code> |
| <img src="../../assets/icons/melonds.png" width="28" alt=""> | **melonDS** | dossier de configuration non confirmé ; les BIOS se choisissent dans l'application | <code>~/.config/melonDS</code> |
| <img src="../../assets/icons/neostation.png" width="28" alt=""> | **NeoStation** | dossier de configuration non documenté par l'éditeur | <code>~/.config/neostation</code> |
| <img src="../../assets/icons/nxemu-dev.png" width="28" alt=""> | **nxemu (dev)** | aucun dossier renseigné pour l'instant | — |
| <img src="../../assets/icons/nxemu.png" width="28" alt=""> | **nxemu (stable)** | aucun dossier renseigné pour l'instant | — |

## Applications sans dossier renseigné

Pour ces applications, aucun dossier n'est renseigné : le bouton « Ouvrir le dossier » n'existe pas encore.

- <img src="../../assets/icons/boxbuddy.png" width="28" alt=""> **BoxBuddy**
- <img src="../../assets/icons/boxshelf.png" width="28" alt=""> **Boxshelf**
- <img src="../../assets/icons/cosmou.png" width="28" alt=""> **CosmoU**
- <img src="../../assets/icons/flatseal.png" width="28" alt=""> **Flatseal**
- <img src="../../assets/icons/game-format-converter.png" width="28" alt=""> **Game Format Converter**
- <img src="../../assets/icons/gearsystem.png" width="28" alt=""> **Gearsystem**
- <img src="../../assets/icons/hollycast.png" width="28" alt=""> **Hollycast**
- <img src="../../assets/icons/hydra.png" width="28" alt=""> **Hydra Launcher**
- <img src="../../assets/icons/mango.png" width="28" alt=""> **Mango**
- <img src="../../assets/icons/nsw-home.png" width="28" alt=""> **NSW-Home**
- <img src="../../assets/icons/openemux.png" width="28" alt=""> **OpenEmuX**
- <img src="../../assets/icons/openrom.png" width="28" alt=""> **OpenROM**
- <img src="../../assets/icons/pcsx2x6.png" width="28" alt=""> **pcsx2x6**
- <img src="../../assets/icons/protontricks.png" width="28" alt=""> **Protontricks**
- <img src="../../assets/icons/quiver.png" width="28" alt=""> **Quiver Launcher**
- <img src="../../assets/icons/recomplauncher.png" width="28" alt=""> **RecompLauncher**
- <img src="../../assets/icons/retromul.png" width="28" alt=""> **RetroMul**
- <img src="../../assets/icons/romsieve.png" width="28" alt=""> **RomSieve**
- <img src="../../assets/icons/skyemu.png" width="28" alt=""> **SkyEmu**
- <img src="../../assets/icons/warehouse.png" width="28" alt=""> **Warehouse**

## BIOS et firmware

Ces entrées ne s'installent pas : elles indiquent où déposer vos fichiers pour les émulateurs.

| Fichier | Dossier | Remarque |
| --- | --- | --- |
| <code>scph5501.bin</code><br><code>scph5502.bin</code> | <code>~/.local/share/duckstation/bios</code> | — |
| <code>scph10000.bin</code><br><code>scph39001.bin</code> | <code>~/.config/PCSX2/bios</code> | — |
| <code>sys/external/*</code> | <code>~/.config/rpcs3/dev_flash</code> | — |

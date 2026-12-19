# Changelog

All notable versions of **PS5 Fedora - Gaming Center**.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.3.24] - 2026-12-19

### Added

- "Steam plugins": LuaTools (Lumen) tile and page: install from the GitLab
  mirror (the salamithecat site is blocked by Cloudflare), install with Decky
  Loader (`--decky`), Millennium warning and GitLab / Forgejo / site links.
- "Maintenance" button on the "Steam plugins" page: full install (Steam RPM
  if missing + LuaTools + Decky Loader), uninstall Millennium, Decky Loader,
  LuaTools + Lumen or LuaTools + Lumen + Decky Loader (with confirmation),
  restart services (lumen.service, plugin_loader.service) and restart Steam
  through the SLSsteam wrapper.

## [0.3.23] - 2026-12-18

### Changed

- "Steam plugins" section: a tile grid like the emulators and the apps. Each
  plugin (Millennium, Decky Loader) has its tile with icon, summary, chips and
  state; a click opens its own page (card, Install, Links).

## [0.3.22] - 2026-12-18

### Changed

- "Steam plugins" page: same layout as the app pages. Each plugin has a card
  with its GitHub icon (Millennium, Decky Loader), its state, its source and a
  GitHub button, then "Install" and "Links" groups with the right icons.

## [0.3.21] - 2026-12-18

### Added

- "Steam plugins" tab in the sidebar: Millennium and Decky Loader.
- Millennium: install state, install button using the official script (in a
  terminal), guide link, themes page (steambrew.app/themes) and plugins page
  (steambrew.app/plugins). A notice says Millennium does not support Flatpak
  Steam.
- Decky Loader: state, download of `decky_installer.desktop` from GitHub then
  start with `gio launch`, official script in a terminal, and the wiki's "Add
  the fix" button (`.cef-enable-remote-debugging` file in every Steam folder +
  restart of `plugin_loader.service`).

### Fixed

- Hydra: 5.x versions are marked "pre-release" on GitHub; the sync now takes
  the latest pre-release, so the GitHub AppImage shows up in the catalog
  (before, only the Flatpak was offered).
- Decky: without pkexec, the fix button opens a terminal with the wiki's exact
  command (`mkdir -p … && touch … && sudo systemctl restart …`).
- Mango, front-end for PC recomps of Nintendo games (Linux AppImage), with its
  icon. It joins the PC front-ends.
- Xenia360, Xbox 360-style dashboard for the Xenia emulator, with its icon.
  tar.gz archive installed cleanly (binary and shortcut handled by Gaming
  Center).
- RetroMul, multi-system emulator and retro front-end (Linux zip archive),
  with the icon from its website. It joins the emulator front-ends.
- Hollycast, Sega Dreamcast, NAOMI and Atomiswave emulator (zip archive with
  an AppImage inside), with the green Dreamcast logo from the repository. It
  joins the Sega emulators.
- Game Format Converter, game image converter (Linux zip archive), in the
  tools, with its icon.
- Hydra Launcher, PC game launcher (GitHub AppImage, icon from the GitHub
  account), in the launchers. Its Flatpak comes from the FlatPark remote:
  Gaming Center adds the remote and then installs the app.
- Alternate Flatpak remote: `flatpak_remote` and `flatpak_remote_url` fields
  in sources.yml, and a "Flatpak" choice in app pages.

## [0.3.20] - 2026-12-18

### Added

- "Updates" menu in the sidebar, shown as soon as an update exists: Gaming
  Center update and installed app updates, with an "Update all" button.
- Download choices: every format shows the version (build number) and the exact
  source — GitHub, Flathub, our repository (latest release) or the backup
  repository (backup release).
- "Backup repository (backup release)" source in app pages, the install menu
  and the settings.

### Changed

- Clean update: atomic AppImage replacement, extraction into a new folder then
  swap for archives, atomic manifest write. The old binary and old archive are
  removed after success; when something fails, the old version stays intact.
- The manifest records the URL actually used for the download.

## [0.3.19] - 2026-12-18

### Added

- Catalog: catalog version, last sync date, last check and state (up to date
  or offline).
- Backup catalog: the previous version is kept and shown.

### Changed

- The catalog and plugins refresh automatically when the app starts, then
  every 6 hours.
- The "Sync assets" workflow runs every 6 hours instead of once a day.

## [0.3.18] - 2026-12-14

### Added

- Goverlay as AppImage and as RPM package, for both the stable version and
  the nightly build: four entries in "PC / Gaming".
- Official icons for pcsx2x6 and OpenROM.

### Changed

- New "rpm" install mode: the package is downloaded, then installed with dnf
  (or rpm-ostree), after the password asked by pkexec.
- RPM app page: "RPM — upstream repository" and "RPM — Gaming Center mirror"
  replace the AppImage labels.

## [0.3.17] - 2026-12-13

### Added

- pcsx2x6, a PCSX2 fork for Namco System 246 and 256 arcade hardware (Sony
  emulators).
- OpenROM, a tool to convert, compress and manage ROMs (utilities).

## [0.3.16] - 2026-12-10

### Changed

- Home page: the logo, the name and the version are centered. The installed
  app count badge is removed.

## [0.3.15] - 2026-12-10

### Changed

- Home page: the banner and the settings sit in a narrow column, like the app
  pages. The release notes keep the full width.
- The journal opens from the home page with a back arrow.
- The journal is no longer in the sidebar: one entry point only.

## [0.3.14] - 2026-12-10

### Changed

- Home page: the logo banner has no grey background. The logo, the name and the
  version stay in the same place, without a frame.

## [0.3.13] - 2026-12-10

### Added

- Wiki: new "Find the folders" page with the `find` command to run after the
  first start of an application, to see the folders it creates.
- Home page in three tabs: Information, Updates and Settings. The logo, the name
  and the version stay at the top.
- Appearance settings: theme (system, light, dark), accent colour (nine colours)
  and animations. Changes apply at once and are remembered.
- Progress bar while a Gaming Center update downloads.

### Changed

- Home page: compact banner with the logo, the name, the version and the number
  of installed applications. The options are no longer all on one page.

## [0.3.12] - 2026-12-10

### Added

- Wiki: new "Application folders" page that lists, for each application, the
  install folder and the configuration, data and BIOS folders, with its icon.
  Unconfirmed folders are marked.

## [0.3.11] - 2026-12-10

### Fixed

- Configuration, data and BIOS folders checked for every application: the
  "Open folder" button now lands in the folder the software creates itself.
- Fixed paths include: ArcadeDuck, Azahar and AzaharPlus (`azahar-emu`,
  `azaharplus-emu`), Cemu, Dolphin, erings, ES-DE (`~/ES-DE`), Flycast Dojo,
  Lichii, ReEmu, ScarletNX, Supermodel Dojo, Vita3K, xbased, Xenia
  (`~/.local/share/Xenia`), xemu and Ymir (`~/.local/share/Ymir`).
- Paths follow `$XDG_CONFIG_HOME`, `$XDG_DATA_HOME` and `$HOME` of the
  account that starts the application.
- Azahar and AzaharPlus: the expected file is `keys.txt`.
- The same folder no longer shows twice on an application page.

## [0.3.10] - 2026-12-10

### Fixed

- DuckStation: the folders are now `~/.local/share/duckstation` and
  `~/.local/share/duckstation/bios`, where the AppImage stores its data.
- Declared folders follow the account that starts the app and its
  `XDG_DATA_HOME`: they stay correct under another user name.

## [0.3.9] - 2026-12-09

### Changed

- Sidebar: the application logo now comes before the name, which becomes
  "Gaming Center".
- Narrower sidebar, fitted to the width of the labels.

## [0.3.8] - 2026-12-09

### Added

- A search field at the top of the Emulators, PC / Gaming and Utilities
  pages: type an app name to filter the grid.

### Changed

- The sidebar is simpler: the magnifier that only searched a section and the
  three-line menu are removed. All app management is already on the home
  page.

## [0.3.7] - 2026-12-09

### Changed

- App page: one single column, easier to read.
- New "Information" page: GitHub and official links, license, technical
  details and BIOS files.
- The "Download" button is replaced by one button per available format
  (AppImage, archive, Flatpak), with the source shown.
- A progress bar in the app page shows the download and the install.

## [0.3.6] - 2026-12-09

### Added

- Quiver Launcher, a launcher for PC ports, recomps and recreations of console
  games (AppImage).
- RecompLauncher, a PC recomp launcher (AppImage; releases are beta).
- Icons: quiver, recomplauncher.

### Changed

- The "Discover" entry leaves the sidebar: every app stays in its own
  category.
- PC / Gaming: filter buttons at the top ("All", "Front-ends", "Launchers",
  "Proton") replace the group headings.
- The "Front-ends" section leaves the sidebar. Front-ends now sit in
  "Emulators", with a "Front-ends" filter.
- Wiki: new "PC front-ends" page (FR and EN). Lutris, Heroic, Universe and
  Fightcade now sit there.

## [0.3.5] - 2026-12-09

### Added

- DSMaster, DualSense controller manager and virtual gamepad (tar.gz archive,
  with a link to the udev rules).
- RomSieve, 1G1R ROM set manager (tar.gz archive; RomSieve app and the
  romsieve-cli command).
- CosmoU, Cemu front-end for Wii U (AppImage).
- Boxshelf, TV-style 3D front-end (AppImage; releases are beta).
- SkyEmu, Game Boy, GBC, GBA and Nintendo DS emulator (zip archive).
- Gearsystem, Master System, Game Gear and SG-1000 emulator (zip archive,
  SDL3 required).
- Icons: dsmaster, romsieve, cosmou, boxshelf, skyemu, gearsystem.

## [0.3.4] - 2026-12-09

### Added

- AzaharPlus, an Azahar fork for the Nintendo 3DS (AppImage).
- nxemu (stable), a Nintendo Switch emulator. The project publishes no GitHub
  release: the AppImage comes from the official site (direct download).
- nxemu (dev), the same emulator as a development build.
- OpenEmuX, a GTK4 front-end for RetroArch (AppImage, plus Flatpak and RPM links).
- Icons: azaharplus, nxemu, nxemu-dev, openemux.

### Changed

- The "Sync assets" workflow now regenerates the wiki inventory page after
  each sync.

## [0.3.3] - 2026-12-09

### Added

- ArcadeDuck, a DuckStation fork for PlayStation 1 arcade hardware (AppImage).
- erings, a Sega Saturn emulator (x86_64 AppImage).
- Ymir, a Sega Saturn emulator. AVX2 build, faster on the Zen 2 CPU of the
  PS5 (tar.xz archive).
- Eglantine, a Nintendo Switch 2 emulator (x86_64 PGO AppImage).
- Hades, a Game Boy Advance emulator (AppImage).
- Supermodel Dojo, a Supermodel fork for netplay (tar.gz archive).
- Icons: arcadeduck, erings, ymir, eglantine, hades, supermodel-dojo.

## [0.3.2] - 2026-12-09

### Added

- ReEmu, a front-end for the emulated game library (AppImage).
- Xenia Edge, an Xbox 360 emulator (AppImage, dated builds).
- ScarletNX, a Nintendo Switch emulator (AppImage, CI builds).
- Icons: reemu, xenia-edge, scarletnx.

### Changed

- Lutris: installs from the official GitHub AppImage (v0.5.23) instead of the
  Flatpak only.
- Heroic: installs from the official GitHub AppImage (v3.0.0-beta.2). A link
  leads to the RPM and DEB packages.

## [0.3.1] - 2026-12-09

### Added

- xbased, an original Xbox emulator, in the Microsoft family. Installs from the
  official AppImage.
- Icon: xbased.

## [0.3.0] - 2026-12-09

### Added

- Ryujinx-Nextendo: installs from the official `.tar.gz` archive, with
  automatic extraction and a desktop shortcut.
- Citron Nextendo, in two builds: optimized (PGO) and NoPGO for older CPUs.
- Icons: Ryujinx-Nextendo and Citron Nextendo.
- Official links on the PPSSPP page (site, downloads, releases).

### Changed

- PPSSPP follows version 2.0: the Linux x86_64 AppImage is picked explicitly
  (the aarch64 AppImage is ignored).
- On Forgejo/Gitea instances, the chosen release is the newest one that holds a
  file matching the expected pattern.

## [0.2.9] - 2026-12-09

### Added

- PC / Gaming apps in subgroups: Front-ends, Launchers, Proton and Others.
- Universe, a controller-first game launcher.
- Epic Games Store.
- Icons: Vita3K, ES-DE, NeoStation, Universe and Epic Games Store.

## [0.2.8] - 2026-12-09

### Added

- Dolphin installs from the official AppImage (2609b). The details page lists
  the stable and development builds, as AppImage and Flatpak.
- Icons: Eden nightly, Lichii, Flycast Dojo and Xenia Canary.

### Changed

- Dolphin and RetroArch are copied to the `latest` and `backup` mirror
  releases, like the other apps.

## [0.2.7] - 2026-12-09

### Added

- RetroArch install from the official nightly `.7z` build: the download, the
  extraction and the shortcut happen by themselves.
- `.7z` archives are read with `bsdtar`, `7z`, `7za` or `7zr`, with a clear
  message when no tool is present.

## [0.2.6] - 2026-12-09

### Added

- Official download links on the app details page.
- RetroArch: official site, Flathub Flatpak and Linux nightly builds (7z).

### Fixed

- "Upstream" and "Our repository" are no longer offered when the catalog has
  no file for the app (RetroArch case).

## [0.2.5] - 2026-12-08

### Added

- After an update, Gaming Center closes and starts the new version by itself.
- English release notes: `CHANGELOG.en.md` is shown when the interface is in
  English.

### Changed

- The plugin cache is cleared before every update.

## [0.2.4] - 2026-12-08

### Fixed

- RetroArch stayed in Front-ends when the source folder held both the old
  `plugins/frontends/retroarch.json` and the new
  `plugins/emulators/retroarch.json`. `plugins/index.json` is now the
  authority.
- The installer removes bundled plugins that are no longer listed in
  `plugins/index.json`.

## [0.2.3] - 2026-12-08

### Added

- Automatic update at startup: Gaming Center compares its version with the
  latest published version, then installs the new one. A switch in the
  preferences turns it off.
- The check also reads `app/version.txt` from `main`, so updates work before
  the first `v…` tag.
- Type label above the name on the details page: Emulator, Front-end, PC app,
  Utility or BIOS.

### Changed

- App details page: header with a large icon, name and badges, then two
  columns.
- RetroArch stays in Emulators → Multi-system, even with an old cached plugin.
- The plugin cache is cleaned of entries that were removed or moved.

### Fixed

- The app version lookup ignores the `latest`, `backup` and `addons` mirror
  releases.

## [0.2.2] - 2026-12-08

### Added

- Detection of Flatpak apps already installed on the system (Bazaar, terminal):
  they now show as installed and can be launched.
- App details page in two columns, so it fits on one screen without scrolling.

### Changed

- The home page centers the icon, name and version.
- The window opens wider for the two-column layout.
- RetroArch moves to Emulators → Multi-system.

## [0.2.1] - 2026-12-08

### Added

- Close, minimize and maximize buttons: every content page has its own title
  bar.
- Back button on details pages and on the release notes page.
- Release notes on the home page: they open a full-width page.
- Store cards: format (AppImage, Flatpak, Archive, RPM), source logo (GitHub,
  Flathub, official site), version and install state.
- `CHANGELOG.md` file at the repository root.
- README with the project icon, badges and install and uninstall commands.

### Changed

- Displayed name: "PS5 Fedora - Gaming Center" with one dash.
- The home header has no grey box: the icon, name and version blend into the
  page.
- The tiles have more space: the icon no longer touches the card edge.
- The "PC / Gaming" section shows correctly in the left column.
- Repository renamed to `PS5-Fedora_Gaming-Center`: catalog, wiki and mirror
  follow the new address.

### Fixed

- Dock icon: the shortcut declares `StartupWMClass`, so GNOME links the window
  to the right logo.
- Shortcuts of installed apps use their own icon instead of a generic icon.

## [0.2.0] - 2026-12-07

### Added

- Visual store with cards, filters and categories: emulators, front-ends,
  PC / Gaming, BIOS, utilities.
- 77 entries: 44 emulators, 15 PC apps, 8 utilities, 7 front-ends, 3 BIOS
  entries.
- Emulator families: Sony, Nintendo, Sega, Microsoft, Neo Geo, arcade,
  multi-system.
- Three download sources: AppImage from the original repository, project
  mirror, Flathub Flatpak.
- `latest`, `backup` and `addons` releases: asset mirror, backup copy and
  user-provided packs.
- Installed page: launch, update, open folders, uninstall.
- Home page focused on the application: version, update, uninstall, language,
  catalog and plugins.
- 16:9 window that fits the screen.
- Local app icons fetched from Flathub by the workflow.

### Changed

- Public rename to "PS5 Fedora - Gaming Center".
- The Manager and About pages are replaced by the home page.

## [0.1.0] - 2026-12-01

- First version: catalog, plugins, one-click install and log.

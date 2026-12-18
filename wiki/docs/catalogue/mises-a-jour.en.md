---
title: Catalog and updates
---

# Catalog and updates

Gaming Center reads its catalog from the repository: `catalog/index.json`. This file
lists the version and the files of every application.

## Automatic refresh

- **At startup**: the catalog and the plugins are fetched from the repository.
- **Every 6 hours**: the app repeats the same check in the background.
- **By hand**: Home → Updates → Catalog → *Refresh the catalog*.

The repository's "Sync assets" workflow also runs every 6 hours. It queries the
upstream repositories and updates the catalog.

## Catalog version and state

In Home → Updates, the Catalog section shows:

| Row | Meaning |
| --- | --- |
| Catalog version | Short version taken from the generation date, for example `2026.12.14-1849`, and the number of entries. |
| Last sync | Catalog generation date. |
| State | "Up to date — synced with the repository", or "Repository unreachable — last known catalog". |
| Last check | Last time the app reached the repository. |
| Backup catalog | Previous version kept on disk, with its version and date. |

## Backup catalog

Before replacing the catalog with a new version, the app copies the old one to
`~/.local/share/emu-center/cache/catalog-backup.json`. When the repository is
unreachable, the app keeps using the last known catalog, then the one shipped with
the application.

## Updates menu

The "Updates" menu appears in the sidebar as soon as an update is available (for
the application or for installed apps). It lists:

- the Gaming Center version to install, with an "Update" button and a link to the
  release notes;
- every installed app to update, with the installed version, the available version
  and the install method;
- the "Update all" button, which installs updates one by one.

The update is clean: the file is checked (SHA-256), then replaced atomically. The
old binary and old archive are removed after success. When something fails, the old
version stays intact.

## Download version and source

In an app's download menu (and on its page), each button shows:

- the format: AppImage, archive, RPM or Flatpak;
- the version, meaning the catalog build number;
- the exact source: GitHub (upstream repository), official site, Flathub, our
  repository (latest release) or the backup repository (backup release).

The backup repository returns a file even when the upstream repository or the main
release no longer exists. The preferred source is set in the Manager.

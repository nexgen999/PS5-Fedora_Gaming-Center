---
title: Installation
---

# Installation

## Requirements

- Fedora 40 or newer.
- An Internet connection.
- `sudo` rights to install the software on the system.

## Install

Clone the repository, then run the installer:

```bash
git clone https://github.com/nexgen999/PS5-Fedora_Gaming-Center.git
cd PS5-Fedora_Gaming-Center
sudo ./app/install.sh
```

Without Git, download the `main` archive:

```bash
curl -L -o gaming-center.tar.gz \
  https://github.com/nexgen999/PS5-Fedora_Gaming-Center/archive/refs/heads/main.tar.gz
tar -xzf gaming-center.tar.gz
sudo ./PS5-Fedora_Gaming-Center-main/app/install.sh
```

The installer copies the app to `/opt/emu-center`. It creates the `emu-center`
command, the menu entry and the icons. It also installs the missing packages:
`python3-gobject`, `gtk4`, `libadwaita` and `desktop-file-utils`.

## Run

Look for **PS5 Fedora - Gaming Center** in the application menu.

Or from the terminal:

```bash
emu-center
```

## Uninstall

```bash
sudo /opt/emu-center/app/install.sh --uninstall
```

Or in the app: **Home → Application → Uninstall Gaming Center**.

The uninstall removes the app, the command and the menu entry.
Emulators and software already installed stay in place.

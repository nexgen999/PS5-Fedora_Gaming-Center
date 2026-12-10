---
title: Find the folders
---

# Find the folders

Each application creates its folders on first start. This page shows how to find
them on your machine, to check or complete the
[Application folders](dossiers.md) page.

## The method

1. Install the application with Gaming Center.
2. Open a terminal.
3. Start the application and leave it open for a few seconds.
4. In the terminal, paste this command and press Enter.

```bash
find ~ -maxdepth 4 -mmin -5 -not -path '*/.*cache*' 2>/dev/null
```

The command lists the files and folders in your home folder changed in the last
5 minutes. These are the files the application just created.

## What the command does

| Option | Effect |
| --- | --- |
| `find ~` | Searches your home folder |
| `-maxdepth 4` | Goes at most 4 levels deep, enough for `~/.config/app/...` |
| `-mmin -5` | Keeps what changed in the last 5 minutes |
| `-not -path '*/.*cache*'` | Hides cache folders, usually noisy |
| `2>/dev/null` | Hides permission errors |

!!! tip "Shorter result"
    Add `-type d` to keep folders only:
    `find ~ -maxdepth 4 -type d -mmin -5 -not -path '*/.*cache*' 2>/dev/null`

!!! tip "Slow application"
    Replace `-5` with `-15` to see the last 15 minutes.

## Find only what is new

To see only what the application created, save the list before you start it:

```bash
find ~ -maxdepth 4 -not -path '*/.*cache*' 2>/dev/null | sort > /tmp/before.txt
```

Start the application, close it, then compare:

```bash
find ~ -maxdepth 4 -not -path '*/.*cache*' 2>/dev/null | sort > /tmp/after.txt
diff /tmp/before.txt /tmp/after.txt
```

Lines that start with `>` are the files the application added.

## Check the BIOS folders

After you open an emulator, put your BIOS files in the folder shown on the
[Application folders](dossiers.md) page. Gaming Center downloads no BIOS or
firmware.

!!! note "Paths follow your account"
    On the "Application folders" page, `~` is your home folder, for example
    `/home/ps5`. If `XDG_CONFIG_HOME` or `XDG_DATA_HOME` are set, replace
    `~/.config` and `~/.local/share` with their value.

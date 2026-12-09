---
title: Installation
---

# Installation

## Prérequis

- Fedora 40 ou plus récent.
- Une connexion Internet.
- Les droits `sudo` pour installer le logiciel sur le système.

## Installer

Clonez le dépôt, puis lancez l'installeur :

```bash
git clone https://github.com/nexgen999/PS5-Fedora_Gaming-Center.git
cd PS5-Fedora_Gaming-Center
sudo ./app/install.sh
```

Sans Git, téléchargez l'archive de `main` :

```bash
curl -L -o gaming-center.tar.gz \
  https://github.com/nexgen999/PS5-Fedora_Gaming-Center/archive/refs/heads/main.tar.gz
tar -xzf gaming-center.tar.gz
sudo ./PS5-Fedora_Gaming-Center-main/app/install.sh
```

L'installeur copie l'application dans `/opt/emu-center`. Il crée la commande
`emu-center`, le raccourci du menu et les icônes. Il installe aussi les paquets
manquants : `python3-gobject`, `gtk4`, `libadwaita` et `desktop-file-utils`.

## Lancer

Cherchez **PS5 Fedora - Gaming Center** dans le menu des applications.

Ou depuis le terminal :

```bash
emu-center
```

## Désinstaller

```bash
sudo /opt/emu-center/app/install.sh --uninstall
```

Ou dans l'application : **Accueil → Application → Désinstaller Gaming Center**.

La désinstallation retire l'application, la commande et le raccourci du menu.
Les émulateurs et les logiciels déjà installés restent en place.

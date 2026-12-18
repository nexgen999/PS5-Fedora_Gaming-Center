<p align="center">
  <img src="app/icons/256/emu-center.png" width="140" alt="Icône PS5 Fedora - Gaming Center">
</p>

<h1 align="center">PS5 Fedora - Gaming Center</h1>

<p align="center">
  <b>Le store gaming de Fedora : émulateurs, front-ends, BIOS, jeux PC et utilitaires.</b><br>
  Installation en un clic depuis l'AppImage d'origine, le miroir du projet ou Flathub.
</p>

<p align="center">
  <a href="https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases"><img src="https://img.shields.io/github/v/release/nexgen999/PS5-Fedora_Gaming-Center?label=version&color=3C6EB4" alt="Version"></a>
  <a href="https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases"><img src="https://img.shields.io/github/downloads/nexgen999/PS5-Fedora_Gaming-Center/total?label=t%C3%A9l%C3%A9chargements&color=3C6EB4" alt="Téléchargements"></a>
  <img src="https://img.shields.io/badge/Fedora-40%2B-51A2DA?logo=fedora&logoColor=white" alt="Fedora">
  <img src="https://img.shields.io/badge/PlayStation%205-003791?logo=playstation&logoColor=white" alt="PlayStation 5">
  <img src="https://img.shields.io/badge/GTK4-Libadwaita-4A86CF" alt="GTK4 et Libadwaita">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <a href="https://nexgen999.github.io/PS5-Fedora_Gaming-Center/wiki/"><img src="https://img.shields.io/badge/wiki-documentation-3C6EB4" alt="Wiki"></a>
</p>

> **Capture d'écran à venir.** Elle sera ajoutée ici dès qu'elle sera disponible.

---

## Fonctionnalités

- **Découvrir** : un store visuel en cartes, avec les icônes des logiciels, le format
  (AppImage, Flatpak, Archive), la source (GitHub, Flathub) et la version.
- **Émulateurs** classés par famille : Sony, Nintendo, Sega, Microsoft, Neo Geo, arcade,
  multi-systèmes.
- **Front-ends, BIOS et utilitaires** : RetroArch, EmulationStation, Steam ROM Manager,
  fichiers BIOS attendus, etc.
- **PC / Gaming** : Steam, Heroic, Lutris, Bottles, Discord, OBS Studio, Itch, Minigalaxy…
- **Installation au choix** : AppImage du dépôt d'origine, miroir du projet, ou Flatpak
  Flathub quand il existe.
- **Installés** : lancer, mettre à jour, ouvrir le dossier d'installation ou de BIOS,
  désinstaller.
- **Addons** : packs BIOS et jeux déposés dans la release `addons`.
- **Miroir** : chaque asset est republié dans la release `latest`, avec une copie de
  secours dans `backup`, conservée même si un dépôt amont disparaît.
- **Releases** : le dépôt n'en garde que trois — `latest`, `backup` et `addons`.
  Les autres releases et les anciens assets sont supprimés à chaque synchro.
  Les fichiers gardent leur nom d'origine (`rpcs3-v0.0.44-…AppImage`), sans
  préfixe d'identifiant.
- **Suivi du projet** : journal des versions intégré à l'accueil.

> Gaming Center ne distribue **aucune ROM, ISO, BIOS ni firmware**. Les fichiers BIOS
> doivent venir de votre propre console.

## Installation

### Depuis le dépôt Git

```bash
git clone https://github.com/nexgen999/PS5-Fedora_Gaming-Center.git
cd PS5-Fedora_Gaming-Center
sudo ./app/install.sh
```

### Depuis l'archive de `main`

```bash
curl -L -o gaming-center.tar.gz \
  https://github.com/nexgen999/PS5-Fedora_Gaming-Center/archive/refs/heads/main.tar.gz
tar -xzf gaming-center.tar.gz
sudo ./PS5-Fedora_Gaming-Center-main/app/install.sh
```

L'installeur copie l'application dans `/opt/emu-center`, crée le lanceur
`/usr/local/bin/emu-center`, le raccourci du menu et les icônes. Il installe aussi
`python3-gobject`, `gtk4`, `libadwaita` et `desktop-file-utils` si nécessaire.

Lance ensuite **PS5 Fedora - Gaming Center** depuis le menu des applications, ou :

```bash
emu-center
```

## Désinstallation

```bash
sudo /opt/emu-center/app/install.sh --uninstall
```

Ou depuis l'application : **Accueil → Application → Désinstaller Gaming Center**.
Les émulateurs et applications déjà installés ne sont pas supprimés.

## Sources de téléchargement

| Source | Usage |
| --- | --- |
| AppImage du dépôt d'origine | Version la plus récente publiée par l'auteur |
| Miroir Gaming Center | Release `latest`, avec `backup` en secours |
| Flatpak Flathub | Quand le logiciel est publié sur Flathub |

## Ajouter un logiciel

1. Ajoute une entrée dans `sources.yml`.
2. Commit et push : le workflow **Sync assets** génère le plugin, copie l'asset dans
   `latest` et `backup`, récupère l'icône depuis Flathub et met à jour
   `catalog/index.json`.
3. L'application récupère le nouveau catalogue au lancement, puis toutes les 6 heures.

## Structure

```
app/          application GTK4 / Libadwaita (Python)
app/icons/    icônes de l'application et logos des sources
plugins/      fiches générées et icônes des logiciels
catalog/      index des versions et assets, généré par le workflow
tools/        génération des plugins et synchronisation du miroir
wiki/         documentation MkDocs
sources.yml   liste des logiciels suivis
CHANGELOG.md  notes de version
```

## Documentation

- Wiki : <https://nexgen999.github.io/PS5-Fedora_Gaming-Center/wiki/>
- Notes de version : [CHANGELOG.md](CHANGELOG.md)
- Signaler un problème : <https://github.com/nexgen999/PS5-Fedora_Gaming-Center/issues>

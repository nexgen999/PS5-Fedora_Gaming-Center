# PS5 Fedora — Gaming Center

Application GTK4 / Libadwaita pour Fedora : installer, mettre à jour et ranger en un
clic les émulateurs, front-ends, BIOS, utilitaires et la panoplie gaming PC
(Steam, Heroic, Lutris, Bottles, RetroDECK…).

- **Découvrir** : store visuel par catégories, avec icônes et cartes.
- **Émulateurs** classés par famille : Sony, Nintendo, Sega, Microsoft, Neo Geo,
  arcade, autres.
- **Téléchargement au choix** : AppImage du dépôt d'origine, miroir du projet, ou
  Flatpak Flathub quand il existe.
- **Installés** : lancer, mettre à jour, ouvrir le dossier d'installation ou de
  BIOS, désinstaller.
- **Addons** : packs BIOS / jeux déposés dans la release `addons`, téléchargeables
  directement depuis l'application.
- **Miroir** : chaque asset est republié dans la release `latest`, avec une copie
  de secours dans `backup` (conservée même si un dépôt amont disparaît).
- Catalogue et plugins générés depuis `sources.yml` par GitHub Actions.

Wiki : <https://nexgen999.github.io/PS5-Fedora_Emu-Center/wiki/>

## Installation

```bash
git clone https://github.com/nexgen999/PS5-Fedora_Emu-Center.git
cd PS5-Fedora_Emu-Center
sudo ./app/install.sh
```

Puis lance `emu-center`, ou l'icône « PS5 Fedora — Gaming Center » du menu.

## Ajouter un logiciel

Une entrée dans `sources.yml`, un commit, un push : le workflow « Sync assets »
génère le plugin, copie l'asset dans `latest`/`backup`, télécharge l'icône Flathub
et met à jour `catalog/index.json`.

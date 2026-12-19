# Changelog

Toutes les versions notables de **PS5 Fedora - Gaming Center**.
Le format suit [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).

## [0.3.24] - 2026-12-19

### Ajouté

- « Plugins Steam » : tuile LuaTools (Lumen) avec sa fiche : installation via
  le miroir GitLab (le site salamithecat est bloqué par Cloudflare),
  installation avec Decky Loader (`--decky`), avertissement Millennium et
  liens GitLab / Forgejo / site.
- Bouton « Entretien » sur la page « Plugins Steam » : installation complète
  (Steam RPM s'il manque + LuaTools + Decky Loader), désinstallation de
  Millennium, Decky Loader, LuaTools + Lumen ou LuaTools + Lumen + Decky
  Loader (avec confirmation), relance des services (lumen.service,
  plugin_loader.service) et redémarrage de Steam par le wrapper SLSsteam.

## [0.3.23] - 2026-12-18

### Modifié

- Section « Plugins Steam » : une grille de tuiles comme les émulateurs et
  les applications. Chaque plugin (Millennium, Decky Loader) a sa tuile avec
  son icône, son résumé, ses pastilles et son état ; un clic ouvre sa propre
  fiche (bandeau, Installation, Liens).

## [0.3.22] - 2026-12-18

### Modifié

- Page « Plugins Steam » : même présentation que les fiches d'applications.
  Chaque plugin a une fiche avec son icône GitHub (Millennium, Decky Loader),
  son état, sa source et un bouton GitHub, puis des groupes « Installation »
  et « Liens » avec les bonnes icônes.

## [0.3.21] - 2026-12-18

### Ajouté

- Onglet « Plugins Steam » dans la barre latérale : Millennium et Decky Loader.
- Millennium : état d'installation, bouton d'installation par le script
  officiel (dans un terminal), lien du guide, pages des thèmes
  (steambrew.app/themes) et des plugins (steambrew.app/plugins). Un
  avertissement indique que Millennium ne supporte pas Steam en Flatpak.
- Decky Loader : état, téléchargement de `decky_installer.desktop` depuis
  GitHub puis lancement avec `gio launch`, script officiel en terminal, et
  bouton « Ajouter le fix » du wiki (fichier `.cef-enable-remote-debugging`
  dans chaque dossier Steam + redémarrage de `plugin_loader.service`).

### Corrigé

- Hydra : les versions 5.x sont marquées « pré-release » sur GitHub ; la
  synchro prend maintenant la dernière pré-release, donc l'AppImage GitHub
  apparaît dans le catalogue (avant, seule la Flatpak était proposée).
- Decky : sans pkexec, le bouton du fix ouvre un terminal avec la commande
  exacte du wiki (`mkdir -p … && touch … && sudo systemctl restart …`).
- Mango, front-end pour les recomps PC de jeux Nintendo (AppImage Linux),
  avec son icône. Il rejoint les front-ends PC.
- Xenia360, tableau de bord façon Xbox 360 pour l'émulateur Xenia, avec son
  icône. Archive tar.gz installée proprement (binaire + raccourci gérés par
  Gaming Center).
- RetroMul, émulateur multi-systèmes et front-end rétro (archive zip Linux),
  avec l'icône de son site. Il rejoint les front-ends émulateur.
- Hollycast, émulateur Sega Dreamcast, NAOMI et Atomiswave (archive zip avec
  AppImage dedans), avec le logo Dreamcast vert du dépôt. Il rejoint les
  émulateurs Sega.
- Game Format Converter, convertisseur d'images de jeux (archive zip Linux),
  dans les utilitaires, avec son icône.
- Hydra Launcher, launcher de jeux PC (AppImage GitHub, icône du compte GitHub),
  dans les launchers. Son Flatpak vient du dépôt FlatPark : Gaming Center
  ajoute le dépôt puis installe l'application.
- Dépôt Flatpak alternatif : champs `flatpak_remote` et `flatpak_remote_url`
  dans sources.yml, et choix « Flatpak » dans les fiches.

## [0.3.20] - 2026-12-18

### Ajouté

- Menu « Mises à jour » dans la barre latérale, visible dès qu'une mise à jour
  existe : mise à jour de Gaming Center et des applications installées, avec
  bouton « Tout mettre à jour ».
- Choix de téléchargement : chaque format affiche la version (numéro de build)
  et la source exacte — GitHub, Flathub, notre dépôt (release latest) ou le
  dépôt de secours (release backup).
- Source « dépôt de secours (release backup) » dans les fiches, le menu
  d'installation et les réglages.

### Modifié

- Mise à jour propre : remplacement atomique de l'AppImage, extraction dans un
  dossier neuf puis échange pour les archives, manifeste écrit atomiquement.
  L'ancien binaire et l'ancienne archive sont supprimés après succès ; en cas
  d'échec, l'ancienne version reste intacte.
- Le manifeste enregistre l'URL réellement utilisée pour le téléchargement.

## [0.3.19] - 2026-12-18

### Ajouté

- Catalogue : version du catalogue, date de dernière synchronisation,
  dernière vérification et état (à jour ou hors ligne).
- Catalogue de secours : la version précédente est conservée et affichée.

### Modifié

- Le catalogue et les plugins s'actualisent automatiquement au lancement de
  l'application, puis toutes les 6 heures.
- Le workflow « Sync assets » tourne toutes les 6 heures au lieu d'une fois
  par jour.

## [0.3.18] - 2026-12-14

### Ajouté

- Goverlay en AppImage et en paquet RPM, en version stable et en build
  nightly : quatre entrées dans « PC / Gaming ».
- Icônes officielles de pcsx2x6 et d'OpenROM.

### Modifié

- Nouveau mode d'installation « rpm » : le paquet est téléchargé puis
  installé avec dnf (ou rpm-ostree), après le mot de passe demandé par
  pkexec.
- Fiche d'un logiciel RPM : « RPM — dépôt d'origine » et « RPM — miroir
  Gaming Center » remplacent les libellés AppImage.

## [0.3.17] - 2026-12-13

### Ajouté

- pcsx2x6, fourche de PCSX2 pour l'arcade Namco System 246 et 256 (émulateurs
  Sony).
- OpenROM, outil pour convertir, compresser et gérer les ROMs
  (utilitaires).

## [0.3.16] - 2026-12-10

### Modifié

- Accueil : le logo, le nom et la version sont centrés. La pastille du nombre
  d'applications installées est retirée.

## [0.3.15] - 2026-12-10

### Modifié

- Accueil : le bandeau et les réglages sont dans une colonne étroite, comme
  les pages d'application. Le journal des versions garde toute la largeur.
- Le journal s'ouvre depuis l'accueil avec une flèche de retour.
- Le journal ne figure plus dans la barre latérale : un seul point d'entrée.

## [0.3.14] - 2026-12-10

### Modifié

- Accueil : le bandeau du logo n'a plus de fond gris. Le logo, le nom et la
  version restent à la même place, sans cadre.

## [0.3.13] - 2026-12-10

### Ajouté

- Wiki : nouvelle page « Trouver les dossiers », avec la commande `find` à
  lancer après le premier démarrage d'une application pour voir les dossiers
  qu'elle crée.
- Accueil en trois onglets : Informations, Mises à jour et Réglages. Le logo,
  le nom et la version restent en haut de la page.
- Réglages d'apparence : thème (système, clair, sombre), couleur d'accentuation
  (neuf couleurs) et animations. Le changement est immédiat et mémorisé.
- Barre de progression pendant le téléchargement d'une mise à jour de Gaming
  Center.

### Modifié

- Accueil : bandeau compact avec le logo, le nom, la version et le nombre
  d'applications installées. Les options ne sont plus toutes sur une seule page.

## [0.3.12] - 2026-12-10

### Ajouté

- Wiki : nouvelle page « Dossiers d'application », qui liste pour chaque
  application le dossier d'installation et les dossiers de configuration, de
  données et de BIOS, avec son icône. Les dossiers non confirmés sont marqués.

## [0.3.11] - 2026-12-10

### Corrigé

- Dossiers de configuration, de données et de BIOS vérifiés pour chaque
  application : le bouton « Ouvrir le dossier » tombe maintenant sur le
  dossier que le logiciel crée lui-même.
- Chemins corrigés, entre autres : ArcadeDuck, Azahar et AzaharPlus
  (`azahar-emu`, `azaharplus-emu`), Cemu, Dolphin, erings, ES-DE (`~/ES-DE`),
  Flycast Dojo, Lichii, ReEmu, ScarletNX, Supermodel Dojo, Vita3K, xbased,
  Xenia (`~/.local/share/Xenia`), xemu et Ymir (`~/.local/share/Ymir`).
- Les chemins suivent `$XDG_CONFIG_HOME`, `$XDG_DATA_HOME` et `$HOME` du
  compte qui lance l'application.
- Azahar et AzaharPlus : le fichier attendu est `keys.txt`.
- Un même dossier n'apparaît plus deux fois sur la fiche d'une application.

## [0.3.10] - 2026-12-10

### Corrigé

- DuckStation : les dossiers sont maintenant `~/.local/share/duckstation` et
  `~/.local/share/duckstation/bios`, là où l'AppImage écrit ses données.
- Les dossiers déclarés suivent le compte qui lance l'application et son
  `XDG_DATA_HOME` : ils restent justes avec un autre nom d'utilisateur.

## [0.3.9] - 2026-12-09

### Modifié

- Barre latérale : le logo de l'application précède le nom, qui devient
  « Gaming Center ».
- Barre latérale plus étroite, ajustée à la largeur des libellés.

## [0.3.8] - 2026-12-09

### Ajouté

- Champ de recherche en haut des pages Émulateurs, PC / Gaming et
  Utilitaires : tape le nom d'une application pour filtrer la grille.

### Modifié

- La barre latérale est plus simple : la loupe qui ne cherchait qu'une
  section et le menu à trois traits sont retirés. Toute la gestion de
  l'application est déjà dans l'accueil.

## [0.3.7] - 2026-12-09

### Modifié

- Fiche d'une application : une seule colonne, plus lisible.
- Nouvelle page « Informations » : liens GitHub et officiels, licence,
  détails techniques et fichiers BIOS.
- Les boutons « Télécharger » sont remplacés par un bouton par format
  disponible (AppImage, archive, Flatpak), avec la source affichée.
- Barre de progression dans la fiche pendant le téléchargement et
  l'installation.

## [0.3.6] - 2026-12-09

### Ajouté

- Quiver Launcher, lanceur de portages PC, de recomps et de recréations de
  jeux consoles (AppImage).
- RecompLauncher, lanceur de recomps PC (AppImage ; releases en bêta).
- Icônes : quiver, recomplauncher.

### Modifié

- L'entrée « Découvrir » quitte la barre latérale : chaque application
  reste dans sa catégorie.
- PC / Gaming : des filtres en haut de page (« Tout », « Front-ends »,
  « Launchers », « Proton ») remplacent les sous-titres de groupe.
- La catégorie « Front-ends » quitte la barre latérale. Les front-ends sont
  maintenant dans « Émulateurs », avec un filtre « Front-ends ».
- Wiki : nouvelle page « Front-ends PC » (FR et EN). Lutris, Heroic,
  Universe et Fightcade y sont regroupés.

## [0.3.5] - 2026-12-09

### Ajouté

- DSMaster, gestion de la manette DualSense et manette virtuelle (archive
  tar.gz, lien vers les règles udev).
- RomSieve, gestion de romset 1G1R (archive tar.gz ; interface RomSieve et
  commande romsieve-cli).
- CosmoU, front-end Cemu pour Wii U (AppImage).
- Boxshelf, front-end TV en 3D (AppImage ; releases en bêta).
- SkyEmu, émulateur Game Boy, GBC, GBA et Nintendo DS (archive zip).
- Gearsystem, émulateur Master System, Game Gear et SG-1000 (archive zip,
  SDL3 requis).
- Icônes : dsmaster, romsieve, cosmou, boxshelf, skyemu, gearsystem.

## [0.3.4] - 2026-12-09

### Ajouté

- AzaharPlus, fourche d'Azahar pour la Nintendo 3DS (AppImage).
- nxemu (stable), émulateur Nintendo Switch. Le projet ne publie pas de
  release GitHub : l'AppImage vient du site officiel (téléchargement direct).
- nxemu (dev), même émulateur en version de développement.
- OpenEmuX, front-end GTK4 pour RetroArch (AppImage, lien Flatpak et RPM).
- Icônes : azaharplus, nxemu, nxemu-dev, openemux.

### Modifié

- Le workflow « Sync assets » régénère maintenant la page d'inventaire du
  wiki après chaque synchronisation.

## [0.3.3] - 2026-12-09

### Ajouté

- ArcadeDuck, fourche de DuckStation pour l'arcade PlayStation 1 (AppImage).
- erings, émulateur Sega Saturn (AppImage x86_64).
- Ymir, émulateur Sega Saturn. Build AVX2, plus rapide sur le CPU Zen 2 de
  la PS5 (archive tar.xz).
- Eglantine, émulateur Nintendo Switch 2 (AppImage x86_64 PGO).
- Hades, émulateur Game Boy Advance (AppImage).
- Supermodel Dojo, fourche de Supermodel pour le jeu en réseau (archive
  tar.gz).
- Icônes : arcadeduck, erings, ymir, eglantine, hades, supermodel-dojo.

## [0.3.2] - 2026-12-09

### Ajouté

- ReEmu, front-end pour la bibliothèque de jeux émulés (AppImage).
- Xenia Edge, émulateur Xbox 360 (AppImage, builds datés).
- ScarletNX, émulateur Nintendo Switch (AppImage, builds de CI).
- Icônes : reemu, xenia-edge, scarletnx.

### Modifié

- Lutris : installation depuis l'AppImage officielle GitHub (v0.5.23) au lieu
  du Flatpak seul.
- Heroic : installation depuis l'AppImage officielle GitHub (v3.0.0-beta.2).
  Un lien mène aux paquets RPM et DEB.

## [0.3.1] - 2026-12-09

### Ajouté

- xbased, émulateur Xbox original, dans la famille Microsoft. Installation
  depuis l'AppImage officielle.
- Icône : xbased.

## [0.3.0] - 2026-12-09

### Ajouté

- Ryujinx-Nextendo : installation depuis l'archive `.tar.gz` officielle, avec
  extraction automatique et raccourci.
- Citron Nextendo, en deux versions : build optimisé (PGO) et build NoPGO pour
  les processeurs anciens.
- Icônes : Ryujinx-Nextendo et Citron Nextendo.
- Liens officiels sur la fiche PPSSPP (site, téléchargements, releases).

### Modifié

- PPSSPP suit la version 2.0 : l'AppImage Linux x86_64 est choisie
  explicitement (l'AppImage aarch64 est ignorée).
- Sur les instances Forgejo/Gitea, la release choisie est la plus récente qui
  contient un fichier correspondant au motif attendu.

## [0.2.9] - 2026-12-09

### Ajouté

- Applications PC / Gaming en sous-groupes : Front-ends, Launchers, Proton et
  Autres.
- Universe, lanceur de jeux piloté à la manette.
- Epic Games Store.
- Icônes : Vita3K, ES-DE, NeoStation, Universe et Epic Games Store.

## [0.2.8] - 2026-12-09

### Ajouté

- Dolphin s'installe depuis l'AppImage officielle (2609b). La fiche liste les
  builds stable et développement, en AppImage et en Flatpak.
- Icônes : Eden nightly, Lichii, Flycast Dojo et Xenia Canary.

### Modifié

- Dolphin et RetroArch sont copiés dans les releases `latest` et `backup` du
  miroir, comme les autres logiciels.

## [0.2.7] - 2026-12-09

### Ajouté

- Installation de RetroArch depuis le build nightly officiel `.7z` : le
  téléchargement, l'extraction et le raccourci se font tout seuls.
- Lecture des archives `.7z` avec `bsdtar`, `7z`, `7za` ou `7zr`, avec un
  message clair si aucun outil n'est présent.

## [0.2.6] - 2026-12-09

### Ajouté

- Liens de téléchargement officiels dans la fiche d'un logiciel.
- RetroArch : page officielle, Flatpak Flathub et builds nightly Linux (7z).

### Corrigé

- « Dépôt original » et « Notre dépôt » ne sont plus proposés quand le
  catalogue n'a pas de fichier pour le logiciel (cas de RetroArch).

## [0.2.5] - 2026-12-08

### Ajouté

- Après une mise à jour, Gaming Center se ferme et relance la nouvelle version
  tout seul.
- Notes de version en anglais : `CHANGELOG.en.md` s'affiche quand l'interface
  est en anglais.

### Modifié

- Le cache des plugins est vidé avant chaque mise à jour.

## [0.2.4] - 2026-12-08

### Corrigé

- RetroArch apparaissait encore dans Front-ends quand le dossier source
  contenait à la fois l'ancien `plugins/frontends/retroarch.json` et le nouveau
  `plugins/emulators/retroarch.json`. `plugins/index.json` fait maintenant
  autorité.
- L'installeur supprime les plugins embarqués qui ne sont plus dans
  `plugins/index.json`.

## [0.2.3] - 2026-12-08

### Ajouté

- Mise à jour automatique au lancement : Gaming Center compare sa version avec
  la dernière version publiée, puis installe la nouvelle. Un interrupteur dans
  les préférences permet de la désactiver.
- La vérification lit aussi `app/version.txt` de `main` : la mise à jour
  fonctionne donc avant le premier tag `v…`.
- Légende du type au-dessus du nom dans la fiche : Émulateur, Front-end,
  Application PC, Utilitaire ou BIOS.

### Modifié

- Fiche d'un logiciel : en-tête avec grande icône, nom et pastilles, puis deux
  colonnes.
- RetroArch reste dans Émulateurs → Multi-systèmes, même avec un ancien plugin
  en cache.
- Le cache des plugins est nettoyé des entrées retirées ou déplacées.

### Corrigé

- La recherche de la version applicative ignore les releases `latest`,
  `backup` et `addons` du miroir.

## [0.2.2] - 2026-12-08

### Ajouté

- Détection des Flatpak déjà installés sur le système (Bazaar, terminal) : ils
  apparaissent maintenant comme installés et peuvent être lancés.
- Page d'un logiciel en deux colonnes, pour tenir sur un écran sans défilement.

### Modifié

- L'accueil centre l'icône, le nom et la version.
- La fenêtre s'ouvre plus large pour la mise en page en deux colonnes.
- RetroArch passe dans Émulateurs → Multi-systèmes.

## [0.2.1] - 2026-12-08

### Ajouté

- Boutons fermer, réduire et agrandir : chaque page de contenu a maintenant sa barre de titre.
- Bouton retour sur les pages de détail et sur le journal des versions.
- Journal des versions dans l'accueil : il ouvre une page complète, lisible sur toute la largeur.
- Cartes du store : format (AppImage, Flatpak, Archive, RPM), logo de la source (GitHub, Flathub, site officiel), version et état d'installation.
- Fichier `CHANGELOG.md` à la racine du dépôt.
- README avec icône du projet, badges et commandes d'installation et de désinstallation.

### Modifié

- Nom affiché : « PS5 Fedora - Gaming Center » avec un seul tiret.
- L'en-tête de l'accueil n'a plus d'encadré gris : l'icône, le nom et la version se fondent dans la page.
- Les tuiles ont plus d'espace : l'icône ne touche plus le bord de la carte.
- La section « PC / Gaming » s'affiche correctement dans la colonne de gauche.
- Dépôt renommé `PS5-Fedora_Gaming-Center` : catalogue, wiki et miroir suivent la nouvelle adresse.

### Corrigé

- Icône du dock : le raccourci déclare `StartupWMClass`, donc GNOME associe la fenêtre au bon logo.
- Les raccourcis des logiciels installés utilisent leur propre icône au lieu d'une icône générique.

## [0.2.0] - 2026-12-07

### Ajouté

- Store visuel avec cartes, filtres et catégories : émulateurs, front-ends, PC / Gaming, BIOS, utilitaires.
- 77 entrées : 44 émulateurs, 15 applications PC, 8 utilitaires, 7 front-ends, 3 fiches BIOS.
- Sous-catégories d'émulateurs : Sony, Nintendo, Sega, Microsoft, Neo Geo, arcade, multi-systèmes.
- Trois sources de téléchargement : AppImage du dépôt d'origine, miroir du projet, Flatpak Flathub.
- Releases `latest`, `backup` et `addons` : miroir des assets, copie de secours et packs fournis par l'utilisateur.
- Page Installés : lancer, mettre à jour, ouvrir les dossiers, désinstaller.
- Accueil centré sur l'application : version, mise à jour, désinstallation, langue, catalogue et plugins.
- Fenêtre 16:9 adaptée à l'écran.
- Icônes locales des logiciels, récupérées depuis Flathub par le workflow.

### Modifié

- Renommage public en « PS5 Fedora - Gaming Center ».
- Les pages Manager et À propos sont remplacées par l'accueil.

## [0.1.0] - 2026-12-01

- Première version : catalogue, plugins, installation en un clic et journal.

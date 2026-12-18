# PS5 Fedora - Gaming Center — Instructions du projet

> Document de référence. Il décrit **ce que l'on construit, comment, et avec quelles
> conventions**. Il fait autorité pendant la phase de construction : toute décision
> contraire doit être écrite ici avant d'être codée.
>
> État du document : **v0.0 (cadrage)** — à valider avant la phase de construction.

---

## 1. Objet du projet

**PS5 Fedora - Gaming Center** (ex-Emu Center) est une application Linux (Fedora) qui
centralise l'installation, la mise à jour, la désinstallation et la configuration des
**émulateurs**, des **frontends**, des **outils** d'émulation et des **applications
gaming PC** (Steam, Heroic, Lutris, Bottles, RetroDECK…), en un clic, sans ligne de
commande. Chaque logiciel peut être installé depuis l'AppImage de son dépôt, notre
miroir, ou Flathub.

Elle reprend l'interface et les principes du **PS5 Fedora Manager**
(`https://github.com/nexgen999/ps5-fedora-manager`) : fenêtre GTK4 / Libadwaita,
barre latérale de sections, pages de préférences, journal en direct, mise à jour
depuis l'interface et bilingue FR/EN.

Trois livrables, dans un seul dépôt :

| Livrable | Rôle |
| --- | --- |
| **Application** (`app/`) | Installer / mettre à jour / désinstaller / lancer les émulateurs, ouvrir leurs dossiers |
| **Workflow GitHub** (`.github/workflows/`) | Récupérer les assets des dépôts upstream et les republier dans nos releases, puis générer le catalogue |
| **Wiki + site web** (`wiki/`, `web/`) | Documentation MkDocs (thème shadcn) et page de présentation/téléchargement |

Le dépôt de travail est `nexgen999/PS5-Fedora_Gaming-Center`.

---

## 2. Objectifs et non-objectifs

### Objectifs

1. **Un clic** : installer, mettre à jour, désinstaller un émulateur AppImage (et
   plus tard une archive ou un Flatpak), sans terminal.
2. **Autonome** : l'application ne dépend d'aucun script externe ; elle lit son
   catalogue, télécharge, vérifie l'empreinte SHA-256, installe, crée le raccourci.
3. **Modulaire** : ajouter un émulateur = ajouter **une entrée dans `sources.yml`** ;
   le workflow génère le plugin JSON, sans toucher au code de l'application ni
   publier une nouvelle version de l'app.
4. **Résilient aux dépôts upstream** : les assets sont **mirrorés** dans nos
   releases GitHub ; l'utilisateur choisit la source (notre miroir ou l'original),
   et le miroir sert de secours si un dépôt upstream supprime ses binaires.
5. **Cohérent avec PS5 Fedora Manager** : même langage visuel, mêmes composants,
   même logique de mise à jour, même organisation de la documentation.
6. **Documenté** : wiki MkDocs + page web publiés automatiquement par GitHub Pages.

### Non-objectifs (à ne pas faire)

- ❌ **Aucune ROM, ISO, BIOS, firmware ou clé de console n'est distribué.** Voir §9.
- ❌ L'application n'émule rien elle-même : elle gère des logiciels tiers.
- ❌ Pas de compte utilisateur, pas de base de données distante, pas de télémétrie.
- ❌ Pas de support Windows/macOS dans cette phase (Linux x86_64 / Fedora 41–45).
- ❌ Pas de gestion de bibliothèque de jeux ni de scraping de jaquettes en v1
  (prévu en backlog, §12 de `taches.md`).

---

## 3. Références et héritage

| Référence | Ce qu'on reprend |
| --- | --- |
| [`ps5-fedora-manager`](https://github.com/nexgen999/ps5-fedora-manager) | Interface GTK4/Libadwaita (`AdwNavigationSplitView`, sidebar, `AdwPreferencesPage`, toasts, dialogues, journal PTY, i18n, `install.sh`, mise à jour via git) |
| [`PS5-Fedora-Wiki`](https://github.com/nexgen999/PS5-Fedora-Wiki) | `mkdocs.yml` complet (thème **shadcn**, accent Fedora, plugins), `overrides/`, `docs/css`, `docs/js/lang-switch.js`, `requirements.txt`, workflow Pages |

Les deux dépôts ont été inspectés : le manager est un fichier Python monolithique
d'environ 16 800 lignes (`ps5_manager.py`) utilisant `gi`/GTK4/Libadwaita, et le
wiki utilise `mkdocs-shadcn==0.13.0` avec `mkdocs-static-i18n` (suffixe `.en.md`),
`glightbox`, `mkdocs-video` et `minify`.

**Différence assumée** : Emu Center est écrit directement en **package modulaire**
(`emuc/`) plutôt qu'en fichier unique, pour que l'ajout de pages et de plugins
reste simple.

---

## 4. Architecture du dépôt

```
PS5-Fedora_Gaming-Center/
├── instructions.md              # ce document
├── taches.md                    # suivi des tâches
├── README.md                    # présentation courte + captures
├── CHANGELOG.md                 # historique des versions
├── LICENSE                      # MIT (comme le manager)
│
├── app/                         # application GTK4
│   ├── emu-center               # lanceur Python (point d'entrée)
│   ├── emuc/                    # package
│   │   ├── __init__.py
│   │   ├── app.py               # Adw.Application, actions, thème
│   │   ├── window.py            # fenêtre + NavigationSplitView + sidebar
│   │   ├── sections.py          # registre des sections (id, icône, libellé, groupe)
│   │   ├── i18n.py              # T(), chargement des langues, repli EN
│   │   ├── paths.py             # chemins XDG et constantes
│   │   ├── journal.py           # journal PTY, historique, fenêtre de log
│   │   ├── catalog.py           # lecture / rafraîchissement du catalogue
│   │   ├── plugins.py           # chargement, validation, fusion plugin+catalogue
│   │   ├── installer.py         # téléchargement, SHA-256, extraction, .desktop
│   │   ├── launcher.py          # lancement, ouverture de dossiers
│   │   ├── updater.py           # mise à jour de l'application
│   │   ├── theme.py             # accent GNOME + clair/sombre (comme le manager)
│   │   └── pages/
│   │       ├── common.py        # composants partagés + fenêtre de journal
│   │       ├── home.py
│   │       ├── collection.py    # page générique émulateurs / front-ends / outils
│   │       ├── detail.py        # page d'un logiciel (actions, source, dossiers)
│   │       ├── bios.py
│   │       ├── manager.py       # MAJ application, catalogue, réglages
│   │       ├── journalpage.py
│   │       └── about.py
│   ├── langs/{fr,en}.json
│   ├── icons/                   # icônes d'applications + icon.png
│   ├── install.sh
│   ├── emu-center.desktop
│   └── version.txt
│
├── sources.yml                  # ⭐ LA liste des dépôts suivis, éditée à la main
├── plugins/                     # généré depuis sources.yml (données, pas de code)
│   ├── index.json               # généré : versions + SHA-256 des plugins
│   ├── schema/plugin.schema.json
│   ├── emulators/*.json
│   ├── frontends/*.json
│   ├── tools/*.json
│   ├── bios/*.json
│   └── hooks/*.sh               # hooks optionnels (cas particuliers)
│
├── catalog/                     # généré par le workflow, jamais édité à la main
│   └── index.json
│
├── tools/
│   ├── sync_assets.py           # sources.yml → plugins + récupération upstream + releases + catalogue
│   ├── validate_plugins.py      # validation JSON Schema + cohérence
│   └── bump_version.py          # version.txt + CHANGELOG
│
├── web/                         # site vitrine statique (GitHub Pages)
│   ├── index.html
│   ├── en/index.html
│   └── assets/{style.css,app.js,img/}
│
├── wiki/                        # wiki autoportant, copié sur PS5-Fedora-Wiki
│   ├── mkdocs.yml
│   ├── requirements.txt
│   ├── overrides/templates/*.html
│   └── docs/{index.md, index.en.md, css/, js/, …}
│
└── .github/workflows/
    ├── sync-assets.yml
    ├── pages.yml
    ├── release.yml
    └── validate.yml
```

---

## 5. Application — spécification

### 5.1 Stack et conventions

- **Python 3.11+**, **PyGObject / GTK 4 / Libadwaita** (mêmes dépendances que le
  manager : `python3-gobject`, `gtk4`, `libadwaita`, `polkit`, `desktop-file-utils`).
- Aucune dépendance Python externe (pas de `requests`, pas de `PyYAML` dans
  l'application : `urllib`, `json`, `tarfile`, `zipfile`, `hashlib` suffisent).
- Code en **français** pour les commentaires, **anglais** pour les identifiants.
- Un module = une responsabilité ; pas de fichier de plus de ~800 lignes.
- `ruff` / `python -m py_compile` en CI ; pas de `# type: ignore` décoratif.

### 5.2 Fenêtre et navigation (copie du langage visuel du manager)

- `Adw.ApplicationWindow`, taille par défaut **1160 × 760**, titre `Emu Center`.
- `Adw.NavigationSplitView` : sidebar 260–330 px, `breakpoint` `max-width: 720sp`
  pour replier en mode étroit.
- Sidebar : `Adw.HeaderBar` (titre, bouton recherche, menu), `Gtk.ListBox` avec
  classe `navigation-sidebar`, lignes `Adw.ActionRow` (icône + titre), séparateurs
  entre groupes, filtre de recherche en direct.
- Contenu : `Adw.NavigationView` + `Adw.NavigationPage` contenant une
  `Adw.PreferencesPage`, groupes `Adw.PreferencesGroup`, lignes `Adw.ActionRow`
  avec boutons en suffixe.
- Composants réutilisés du manager :
  - `Adw.ToastOverlay` pour les confirmations rapides ;
  - `Adw.AlertDialog` pour les confirmations destructives ;
  - pastilles d'état `●` installé / `◐` mise à jour dispo / `○` absent ;
  - fenêtre de journal PTY (sortie en direct + historique 14 jours) ;
  - `SystemThemeSync` : accent GNOME (`org.gnome.desktop.interface accent-color`)
    et clair/sombre, y compris sous `pkexec`.
- Aucune couleur codée en dur : classes CSS Libadwaita (`dim-label`, `heading`,
  `caption`, `suggested-action`, `destructive-action`, `card`, `boxed-list`).

### 5.3 Sections de la barre latérale

| Groupe | Section | Contenu |
| --- | --- | --- |
| 1 | **Accueil** | État global : installés, mises à jour dispo, dernier passage du catalogue, boutons « Tout mettre à jour », raccourcis |
| 2 | **Émulateurs** | Liste par famille (PlayStation, Nintendo, Sega, Xbox, Arcade, Multi-systèmes) ; chaque ligne : icône, nom, version installée, pastille, bouton Installer/Mettre à jour/Désinstaller |
| 2 | **Front-ends** | ES-DE, Pegasus, RetroArch… (les frontends d'émulation) |
| 2 | **BIOS** | Dossiers attendus par émulateur, checklist des fichiers + empreintes, bouton « Ouvrir le dossier » (aucun téléchargement) |
| 2 | **Utilitaires** | Scrapeurs, sauvegardes, Proton/Wine, Steam ROM Manager… |
| 3 | **Manager** | Mise à jour de l'application, rafraîchissement des plugins et du catalogue, réglages (source, langue), désinstallation de l'app |
| 3 | **Journal** | Journal en direct et historique |
| 3 | **À propos** | Version, licence, liens, langue |
| — | **Langue** | Page détachée ouverte depuis l'accueil (comme le manager) |

Ce sont les **cinq catégories principales** : Émulateurs, Front-ends, BIOS,
Utilitaires et Manager. Elles suivent exactement le même modèle de page ; seul le
filtre `kind` change.

Menu de la fenêtre : *Vérifier les mises à jour*, *Rafraîchir le catalogue*,
*Réglages*, *À propos*.

### 5.4 Page d'une application

Pour chaque plugin, une page de détail (`Adw.NavigationPage` poussée dans le
`NavigationView`) :

1. En-tête : icône, nom, éditeur, description, lien site/dépôt, licence.
2. Statut : version installée, dernière version du catalogue, date du miroir.
3. Actions : **Installer / Mettre à jour / Réinstaller / Désinstaller / Lancer**.
4. **Source d'installation** : choix *Notre dépôt (release latest)* / *Dépôt de
   secours (release backup)* / *Dépôt original*, avec préférence globale dans les
   réglages. Chaque bouton de téléchargement affiche la version et la source exacte.
5. **Dossiers** : boutons « Ouvrir le dossier d'installation », « Ouvrir le dossier
   de configuration », « Ouvrir le dossier BIOS/firmware » (ouvre le gestionnaire
   de fichiers via `xdg-open`).
6. **Détails techniques** : nom du fichier, taille, SHA-256, URL utilisée,
   notes de version, hook exécuté le cas échéant.
7. Journal intégré (repliable) pour le téléchargement et l'installation.

### 5.5 Chemins et stockage

Respect des normes XDG, **aucun privilège root** pour installer un émulateur :

| Contenu | Chemin |
| --- | --- |
| Application (code) | `/opt/emu-center` (via `install.sh`), lanceur `/usr/local/bin/emu-center` |
| Plugins et catalogue embarqués | `/opt/emu-center/app/bundled/` (copiés par `install.sh`) |
| Applications installées | `~/.local/share/emu-center/apps/<id>/` |
| Métadonnées d'installation | `~/.local/share/emu-center/apps/<id>/install.json` |
| Plugins mis en cache | `~/.local/share/emu-center/plugins/` |
| Catalogue mis en cache | `~/.local/share/emu-center/cache/catalog.json` |
| Catalogue de secours (version précédente) | `~/.local/share/emu-center/cache/catalog-backup.json` |
| Configuration | `~/.config/emu-center/config.json` |
| Journal / état | `~/.local/state/emu-center/logs/` |
| Raccourcis créés | `~/.local/share/applications/emu-center-<id>.desktop` |

Les dossiers de configuration **propres aux émulateurs** ne sont jamais déplacés :
le plugin déclare le chemin attendu (`~/.config/rpcs3`, `~/.var/app/...`, etc.) et
l'application se contente de l'ouvrir et d'y déposer les fichiers demandés.

Installation système optionnelle (`--system`, `pkexec`) prévue mais **non
prioritaire** : les AppImages n'en ont pas besoin.

### 5.6 Langues

- Fichiers `app/langs/fr.json` et `en.json`, clés `section.action.objet`
  (ex. `emulators.install`, `updates.available`).
- `T(key)` avec repli anglais ; `_L(fr, en)` pour les chaînes dynamiques.
- Langue mémorisée dans `~/.config/emu-center/config.json`, changement à chaud
  sans redémarrage.
- FR = langue par défaut, EN = traduction complète. Autres langues : backlog.

### 5.7 Mise à jour de l'application

Deux chemins, comme le manager :

1. **Dépôt git** (installation par `git clone`) : `git fetch --all --prune` puis
   `git reset --hard origin/main`, puis `./install.sh` pour réinstaller le launcher,
   le raccourci, l'icône et les permissions.
2. **Release** (installation par archive) : lecture de l'API GitHub
   (`/repos/nexgen999/PS5-Fedora_Gaming-Center/releases/latest`), téléchargement de
   l'archive `emu-center-<version>.tar.gz`, vérification du fichier
   `SHA256SUMS`, remplacement atomique de `/opt/emu-center`.

Dans les deux cas : vérification en arrière-plan au lancement (non bloquante),
bannière « Mise à jour disponible », confirmation, journal, redémarrage automatique
après succès. Désinstallation complète depuis la page *Mises à jour*.

---

## 6. Système de plugins

### 6.1 Principe

**Un seul fichier à éditer : `sources.yml`.** Il contient la liste de tous les
dépôts suivis, une entrée par logiciel (émulateur, frontend, BIOS, utilitaire).
Le workflow en déduit automatiquement `plugins/<catégorie>/<id>.json`.

```yaml
apps:
  - id: rpcs3
    name: RPCS3
    kind: emulator          # emulator | frontend | bios | tool
    category: playstation
    systems: [PS3]
    repo: RPCS3/rpcs3
    asset_pattern: '\.AppImage$'
    mode: appimage
    binary_name: rpcs3.AppImage
    dirs:
      config: ~/.config/rpcs3
      bios: ~/.config/rpcs3/dev_hdd0
```

Le plugin généré décrit *comment* installer, lancer, mettre à jour et
désinstaller le logiciel. Le code de l'application est **générique** : il ne
connaît aucun émulateur en particulier, il lit `kind` pour ranger l'entrée dans
la bonne catégorie.

Le plugin décrit la **configuration** ; le **catalogue** (`catalog/index.json`)
fournit les **données de version** résolues par le workflow. Les deux sont
générés, jamais édités à la main.

### 6.2 Schéma (v1)

```jsonc
{
  "schema": 1,
  "id": "rpcs3",                     // unique, [a-z0-9-]
  "plugin_version": "1.0.0",         // incrémenté à chaque modification du plugin
  "kind": "emulator",                // emulator | frontend | tool | bios
  "name": "RPCS3",
  "publisher": "RPCS3 Team",
  "description": "Émulateur PlayStation 3.",
  "description_en": "PlayStation 3 emulator.",
  "category": "playstation",         // famille affichée dans l'interface
  "systems": ["PS3"],
  "homepage": "https://rpcs3.net/",
  "repo": "RPCS3/rpcs3",             // dépôt upstream suivi par le workflow
  "license": "GPL-2.0",
  "icon": "rpcs3.png",               // app/icons/ ou URL https
  "mirror": true,                    // false => jamais republié dans nos releases

  "release": {
    "asset_pattern": "\\.AppImage$",  // regex appliquée aux assets de la release
    "include_prerelease": false
  },

  "install": {
    "mode": "appimage",              // appimage | archive | flatpak | script | external
    "binary_name": "rpcs3.AppImage",  // nom du fichier une fois installé
    "desktop_entry": true,
    "desktop_categories": "Game;Emulator;",
    "launch_args": [],
    "extract": null                  // pour mode=archive : { "strip": 1 }
  },

  "exec": {                          // uniquement mode=flatpak|external
    "flatpak_id": null,
    "flatpak_remote": null,          // dépôt Flatpak alternatif (ex. flatpark)
    "flatpak_remote_url": null,      // son fichier .flatpakrepo
    "command": null
  },

  "dirs": {
    "config": "~/.config/rpcs3",
    "data": null,
    "bios": "~/.config/rpcs3/dev_hdd0"
  },

  "bios": {                          // optionnel, uniquement informatif
    "required": true,
    "files": [
      { "path": "dev_flash/…", "sha256": "…", "note": "Firmware PS3 (PUP)" }
    ],
    "notes_fr": "Le firmware PS3 est fourni par l'utilisateur.",
    "notes_en": "PS3 firmware is user-provided."
  },

  "hooks": {
    "post_install": null,            // script relatif à plugins/hooks/
    "pre_uninstall": null,
    "update": null
  },

  "requires": { "packages": [], "arch": ["x86_64"] }
}
```

Règles :

- Un plugin doit être **valide** (`plugins/schema/plugin.schema.json`) et **sans
  effet de bord** : le charger ne doit rien installer ni écrire.
- Toute action passe par `installer.py`. Les hooks sont l'**exception** : script
  shell, affiché dans l'interface avant exécution, avec confirmation.
- `mirror: false` pour les logiciels dont la licence interdit la redistribution :
  l'application les installe alors uniquement depuis l'upstream.
- `kind: "bios"` décrit un **dossier de BIOS** géré par l'utilisateur (voir §9),
  pas un fichier téléchargeable.

### 6.3 Cycle de vie d'une application

```
catalogue ──► plugin ──► téléchargement ──► SHA-256 ──► installation ──► .desktop
                                   │
                                   └── échec du miroir → repli upstream (ou inverse)
```

- **Installer** : choisir l'asset correspondant à l'architecture, télécharger
  (reprise possible), vérifier la taille et le SHA-256, déposer dans
  `apps/<id>/`, `chmod 0755`, écrire `install.json` (version, URL, hash, date,
  source), créer le raccourci et l'icône, exécuter `post_install` si défini.
- **Mettre à jour** : comparer `install.json.version` à `catalog.version` ;
  remplacer le binaire de façon atomique (télécharger à côté puis `os.replace`),
  conserver la configuration.
- **Désinstaller** : supprimer `apps/<id>/`, le `.desktop`, l'icône ; demander si
  l'on supprime aussi les données (`dirs.config`, `dirs.bios`) ou si on les garde.
- **Lancer** : exécuter le binaire installé en détaché, avec `launch_args`.
- **Ouvrir le dossier** : `xdg-open` sur le chemin demandé, créé au besoin.

### 6.4 Rafraîchissement des plugins (modularité)

Comme les addons du manager :

1. Au démarrage (et sur demande), récupérer `plugins/index.json`
   (`{ "schema": 1, "plugins": [{ "id", "path", "version", "sha256" }] }`).
2. Ne télécharger que les plugins dont la **version a augmenté**.
3. Vérifier le SHA-256, valider le schéma, écrire de façon atomique dans
   `~/.local/share/emu-center/plugins/`.
4. En cas d'échec réseau, utiliser la copie embarquée dans `app/../plugins/`.

Ainsi, **ajouter un émulateur ne nécessite pas de nouvelle version de
l'application** : un commit sur `plugins/` suffit, et l'app le récupère à la
prochaine actualisation.

---

## 7. Catalogue et miroir des assets

### 7.1 Séparation des responsabilités

| Fichier | Écrit par | Contenu |
| --- | --- | --- |
| `sources.yml` | **humain** | la liste des dépôts suivis (seul fichier à éditer) |
| `plugins/<catégorie>/<id>.json` | `tools/sync_assets.py` | configuration générée pour l'application |
| `catalog/index.json` | `tools/sync_assets.py` (CI) | versions résolues, URLs, tailles, SHA-256 |
| `plugins/index.json` | CI | versions et empreintes des plugins |

Le catalogue **ne remplace jamais** un plugin et ne contient aucune logique.

### 7.2 Format du catalogue

```jsonc
{
  "schema": 1,
  "generated_at": "2026-12-08T04:12:00Z",
  "repo": "nexgen999/PS5-Fedora_Gaming-Center",
  "entries": {
    "rpcs3": {
      "version": "0.0.36-17800",
      "tag": "v0.0.36",
      "published_at": "2026-12-01T18:20:00Z",
      "notes_url": "https://github.com/RPCS3/rpcs3/releases/tag/v0.0.36",
      "mirror_tag": "assets-rpcs3-v0.0.36",
      "assets": [
        {
          "platform": "linux-x86_64",
          "file": "rpcs3-0.0.36-x86_64.AppImage",
          "size": 148332544,
          "sha256": "…",
          "mirror_url": "https://github.com/nexgen999/PS5-Fedora_Gaming-Center/releases/download/assets-rpcs3-v0.0.36/rpcs3-0.0.36-x86_64.AppImage",
          "upstream_url": "https://github.com/RPCS3/rpcs3/releases/download/v0.0.36/rpcs3-0.0.36-x86_64.AppImage",
          "mirrored_at": "2026-12-08T04:12:00Z",
          "mirror_ok": true
        }
      ]
    }
  }
}
```

- `mirror_url` peut être `null` (`mirror: false` ou échec de publication) ;
  `upstream_url` peut être `null` si l'asset a disparu mais que le miroir existe.
- L'application choisit l'URL selon la préférence de source, **toujours** en
  vérifiant le même `sha256`.

### 7.3 Workflow `sync-assets.yml`

Déclencheurs : `schedule` (toutes les 6 heures : 00:00, 06:00, 12:00 et 18:00 UTC), `workflow_dispatch`
(entrées `only`, `dry_run`, `force`), et `push` sur `plugins/**` (validation +
sync ciblée).

Étapes :

1. Checkout + Python 3.12.
2. `python tools/validate_plugins.py` (schéma, ids uniques, chemins existants).
3. `python tools/sync_assets.py` :
   - lire `sources.yml` et régénérer `plugins/**/*.json` + `plugins/index.json`
     (`--emit-plugins` : génération seule, sans réseau) ;
   - interroger l'API GitHub du dépôt `repo` (`releases/latest`, ou liste si
     `include_prerelease`), avec `GITHUB_TOKEN` et cache `ETag` pour le quota ;
   - sélectionner l'asset via `asset_pattern` (priorité `x86_64` / `linux`) ;
   - si version identique à celle du catalogue et `force` absent → ne rien faire ;
   - télécharger, calculer **taille + SHA-256** ;
   - si `mirror: true` : `gh release create assets-<id>-<tag>` (ou réutiliser),
     puis upload de l'asset ;
   - écrire la nouvelle entrée du catalogue.
4. Régénérer `catalog/index.json` et `plugins/index.json`.
5. Commit (`chore(catalog): sync assets <date>`) + push sur `main`, avec
   `permissions: contents: write` et `concurrency` pour éviter deux syncs.
6. Résumé du job (`$GITHUB_STEP_SUMMARY`) : apps mises à jour, échecs, taille totale.

Contraintes :

- Un asset GitHub ≤ **2 Gio** ; au-delà, ne pas mirrorer et le signaler.
- Ne jamais publier un asset dont la licence interdit la redistribution
  (`mirror: false`).
- Un échec sur une app ne doit pas faire échouer les autres : collecter les
  erreurs et sortir en succès partiel, avec un résumé explicite.
- Pas de secret supplémentaire : `GITHUB_TOKEN` suffit. Le dépôt doit autoriser
  *Workflow permissions: Read and write*.

### 7.4 Releases de l'application

`.github/workflows/release.yml`, sur tag `v*` :

- construire `emu-center-<version>.tar.gz` (dossier `app/` + `plugins/` +
  `install.sh`) et `SHA256SUMS` ;
- créer la release GitHub avec les notes extraites de `CHANGELOG.md` ;
- la page *Mises à jour* de l'application s'appuie sur cette release.

---

## 8. Wiki et site web

### 8.1 Wiki — copie fidèle de PS5-Fedora-Wiki

- `wiki/mkdocs.yml` reprend **exactement** la configuration de référence :
  thème `shadcn`, `custom_dir: overrides`, `locale: fr`, `accent: "#3C6EB4"`,
  `extra_css` (`css/fedora.css`, `css/builds.css` renommés), `extra_javascript`
  (`js/lang-switch.js`), plugins `search` (fr, en), `i18n` (`docs_structure:
  suffix`, repli FR), `mkdocs-video`, `glightbox`, `minify`, extensions Markdown
  identiques (`attr_list`, `admonition`, `pymdownx.*`, `codehilite`, `toc`).
- `wiki/requirements.txt` identique (versions épinglées) :
  `mkdocs>=1.6,<2`, `mkdocs-shadcn==0.13.0`, `pymdown-extensions>=10`,
  `Pygments>=2.16`, `mkdocs-static-i18n>=1.3`, `mkdocs-glightbox>=0.5`,
  `mkdocs-video>=1.5`, `mkdocs-minify-plugin>=0.8`.
- `overrides/templates/sidebar.html` et `sidebar_section.html` repris.
- Structure des pages (FR + `.en.md`) :

```
docs/
├── index.md / index.en.md
├── bienvenue/{presentation.md, fonctionnalites.md, liens-utiles.md}
├── installation/{prerequis.md, installation.md, premier-lancement.md, desinstallation.md}
├── utilisation/{interface.md, emulateurs.md, frontends.md, outils.md, dossiers.md}
├── bios/{principe.md, fournir-ses-bios.md, verification.md}
├── catalogue/{fonctionnement.md, sources.md, miroir.md, workflow.md}
├── plugins/{ecrire-un-plugin.md, schema.md, hooks.md, publier.md}
├── mises-a-jour/{application.md, catalogue.md, depannage.md}
├── faq.md
├── contribuer.md
└── le-wiki/{installation.md, personnalisation.md, redaction.md}
```

- Le wiki doit être **autoportant** : `cd wiki && mkdocs serve` suffit.

### 8.2 Site web

- Statique pur (HTML/CSS/JS, aucune dépendance de build) dans `web/`.
- Sections : hero + captures, fonctionnalités (1 clic, miroir, modulaire, FR/EN),
  « Installer » (git clone + `install.sh`, ou archive de release), captures
  d'écran, liens GitHub / wiki, FAQ courte, pied de page + licence.
- FR par défaut, page `web/en/` pour l'anglais (même mise en page).
- Mêmes couleurs d'accent que le manager et le wiki (`#3C6EB4`), mode sombre via
  `prefers-color-scheme`.
- Pas de framework, pas de CDN obligatoire, images locales optimisées.

### 8.3 Publication — `pages.yml`

- Sur `push` vers `main` et `workflow_dispatch`.
- Construire le wiki (`mkdocs build --strict` dans `wiki/`, sortie dans
  `site/wiki/`), copier `web/` à la racine de `site/`, déployer avec
  `actions/deploy-pages@v4`.
- `site_url` du wiki : `https://nexgen999.github.io/PS5-Fedora_Gaming-Center/wiki/`.
- **Point de vigilance** : vérifier que les assets du thème se chargent bien en
  sous-dossier ; si ce n'est pas le cas, basculer le wiki dans son propre dépôt
  `PS5-Fedora-Emu-Center-Wiki` (même contenu, même workflow), comme
  PS5-Fedora-Wiki.

---

## 9. Sécurité, légalité, qualité

### 9.1 BIOS, firmwares, ROMs

- L'application **ne télécharge et n'héberge aucun BIOS, firmware, clé ou ROM**.
- La page *BIOS & firmwares* liste les fichiers attendus (nom, dossier, SHA-256
  connu) et vérifie leur présence ; l'utilisateur dépose lui-même ses fichiers
  (dump de sa propre console).
- Le wiki explique la procédure légale et les formats acceptés, sans lien de
  téléchargement.
- Aucun plugin `kind: "bios"` ne peut pointer vers une URL de téléchargement.

### 9.2 Sécurité des téléchargements

- HTTPS uniquement ; URL validées (schéma `https`, hôte attendu).
- SHA-256 obligatoire avant toute exécution ; taille vérifiée ; écriture atomique
  (`.part` puis `os.replace`).
- Hooks shell : affichés intégralement avant exécution, confirmation explicite,
  jamais exécutés lors d'une simple actualisation du catalogue.
- Aucun `sudo` pour les opérations courantes ; `pkexec` seulement pour
  l'installation système optionnelle et la mise à jour de l'application dans
  `/opt`.
- Les assets mirrorés proviennent uniquement de dépôts listés dans `plugins/`.

### 9.3 Qualité

- `validate.yml` sur chaque PR/push : `python -m compileall app/emuc`,
  `ruff check` (config minimale), validation JSON Schema des plugins,
  `mkdocs build --strict`.
- Test manuel obligatoire, sur au moins 3 plugins représentatifs
  (AppImage simple, archive, miroir désactivé) avant chaque release.
- Journalisation dans `~/.local/state/emu-center/logs/`, rotation 14 jours.
- Messages d'erreur : cause + action proposée (réseau, 404 upstream, hash
  invalide, disque plein).

---

## 10. Conventions

### 10.1 Nommage

- Nom public : **Emu Center** (sous-titre : « PS5 Fedora Emu Center »).
- Binaire : `emu-center` ; paquet : `emuc` ; identifiants de plugins en
  `kebab-case`.
- Branches : `main` (stable). Commits : `type(scope): sujet` en français
  (`feat(plugins): ajoute DuckStation`, `fix(installer): reprend le téléchargement`).

### 10.2 Versionnement

- `app/version.txt` en `MAJOR.MINOR.PATCH` ; `CHANGELOG.md` tenu à jour.
- `plugin_version` indépendant de la version de l'application.
- Une release = un tag `vX.Y.Z` + notes + archive + `SHA256SUMS`.

### 10.3 Documentation

- Toute fonctionnalité visible a sa page de wiki (FR + EN).
- `instructions.md` est mis à jour si une décision d'architecture change.
- `taches.md` est mis à jour à chaque étape livrée.

---

## 11. Critères d'acceptation (definition of done)

1. Sur Fedora 41–45 x86_64, `git clone` + `./app/install.sh` installe et lance
   l'application depuis le menu.
2. Installer, mettre à jour, désinstaller et lancer au moins **3 émulateurs**
   depuis l'interface, sans terminal, sans root.
3. Le choix de source (miroir / upstream) fonctionne et est mémorisé.
4. « Ouvrir le dossier » ouvre le bon répertoire pour chaque application.
5. Le workflow `sync-assets` tourne seul, publie les assets dans nos releases et
   met à jour `catalog/index.json` ; un asset supprimé en amont reste disponible
   via le miroir.
6. L'application détecte et applique sa propre mise à jour depuis l'interface.
7. Le wiki est publié sur GitHub Pages, en FR et EN, et se construit sans erreur
   en `--strict`.
8. Le site web est publié et permet de télécharger/installer l'application.
9. Aucun BIOS/ROM/firmware distribué ; la page BIOS explique la procédure.
10. `instructions.md`, `taches.md`, `README.md` et `CHANGELOG.md` sont à jour.

---

## 12. Décisions à valider avant construction

| # | Question | Proposition par défaut |
| --- | --- | --- |
| 1 | Wiki dans ce dépôt (`wiki/`) ou dépôt séparé ? | **Fait** : `wiki/` autoportant, extraction possible plus tard |
| 2 | Installation utilisateur ou système ? | **Utilisateur** pour les émulateurs, **`/opt` + `pkexec`** pour l'application |
| 3 | Langues au lancement ? | **FR + EN** complets, autres en backlog |
| 4 | Premier lot d'applications ? | Voir `sources.yml` (liste éditable, 18 entrées de départ) |
| 5 | BIOS ? | **Fournis par l'utilisateur uniquement**, vérification par empreinte |
| 6 | Site web statique ou framework ? | **Statique pur** (HTML/CSS/JS), zéro build — *à faire en dernier* |
| 7 | Mode de distribution de l'app ? | **Git + archive de release**, pas de Flatpak en v1 |
| 8 | Catégories de l'application ? | **Émulateurs, Front-ends, BIOS, Utilitaires, Manager** |
| 9 | Ajout d'un dépôt ? | **Une entrée dans `sources.yml`**, le workflow génère le reste |

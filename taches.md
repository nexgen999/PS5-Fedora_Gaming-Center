# PS5 Fedora - Gaming Center — Suivi des tâches

> Fichier de travail : il liste ce qui est **fait**, ce qui **reste**, et dans quel
> ordre. À mettre à jour à chaque étape livrée.
>
> Légende : `[x]` fait · `[~]` fait mais pas encore vérifié sur Fedora · `[ ]` à faire · `[!]` bloqué / à décider
>
> Version applicative : **0.2.0**
> Dernière mise à jour : **2026-12-08**

---

## Vue d'ensemble

| Phase | Contenu | État |
| --- | --- | --- |
| 0 | Cadrage, décisions, dépôt | `[~]` |
| 1 | Socle de l'application (GTK4/Libadwaita, i18n, journal) | `[~]` |
| 2 | Moteur de plugins + installateur AppImage | `[x]` |
| 3 | Interface : sections et pages | `[~]` |
| 4 | Catalogue + workflow miroir des assets | `[~]` |
| 5 | Mise à jour de l'application | `[~]` |
| 6 | Wiki MkDocs (FR/EN) | `[~]` |
| 7 | Site web + publication Pages | `[ ]` |
| 8 | CI, release, documentation, finitions | `[~]` |

`[~]` = code présent et compilé, mais l'interface GTK n'a pas pu être lancée dans
l'environnement de construction (pas de PyGObject) : le rendu et les interactions
restent à valider sur Fedora.

---

## Phase 0 — Cadrage et dépôt

- [x] Créer le dépôt `nexgen999/PS5-Fedora_Gaming-Center`.
- [x] Rédiger `instructions.md` (architecture, conventions, critères d'acceptation).
- [x] Rédiger `taches.md` (ce document).
- [x] Trancher les décisions : wiki dans `wiki/`, catégories (Émulateurs,
      Front-ends, BIOS, Utilitaires, Manager), `sources.yml` comme liste unique,
      BIOS fournis par l'utilisateur, site statique en dernier.
- [ ] Compléter `README.md` (présentation, captures, liens wiki/site).
- [ ] Ajouter `LICENSE` (MIT) et `CHANGELOG.md` (0.1.0).
- [x] `.gitignore` (`__pycache__/`, `site/`, `.venv/`, `*.part`, `.cache/`).
- [x] Arborescence cible créée (`app/`, `plugins/`, `catalog/`, `tools/`,
      `wiki/`, `.github/workflows/`).

---

## Phase 1 — Socle de l'application

- [x] `app/emu-center` (lanceur) + `app/emuc/` (`app.py`, `window.py`,
      `sections.py`, `paths.py`, `theme.py`, `i18n.py`, `journal.py`, `net.py`).
- [x] `Adw.Application` (`io.github.nexgen999.EmuCenter`), actions, menu.
- [x] Fenêtre 1160×760, `Adw.NavigationSplitView` (sidebar 260–330 px),
      `Adw.Breakpoint` à 720sp.
- [x] Sidebar : header, recherche, `Gtk.ListBox` `navigation-sidebar`, groupes
      et séparateurs, filtre en direct.
- [x] Contenu : `Adw.NavigationView` + pages `Adw.PreferencesPage`.
- [x] `Adw.ToastOverlay`, `Adw.AlertDialog`, pastilles `● ◐ ○`.
- [x] `ThemeSync` : accent GNOME + clair/sombre (gsettings).
- [x] `langs/fr.json` + `langs/en.json` : **165 clés identiques**, aucune manquante.
- [x] Changement de langue à chaud, mémorisé dans `~/.config/emu-center/config.json`.
- [x] `journal.py` : lignes horodatées, fichier quotidien dans
      `~/.local/state/emu-center/logs/`, abonnés UI, exécution de commandes.
- [x] `paths.py` : XDG, chemins des apps, plugins, cache, logs, configuration.
- [x] `app/install.sh` + `app/emu-center.desktop` + `app/version.txt` (0.1.0).
- [x] Icône de l'application : `app/icons/{48,64,128,256,512}/emu-center.png`
      (fond arrondi transparent), installée dans `hicolor` + `/usr/share/pixmaps`,
      retirée à la désinstallation.
- [ ] Vérifier sur Fedora que la fenêtre s'ouvre, que l'accent est appliqué et que
      la bascule FR/EN reconstruit bien la page courante.

---

## Phase 2 — Moteur de plugins et installateur

- [x] `plugins/schema/plugin.schema.json` + `tools/validate_plugins.py`.
- [x] `plugins.py` : chargement dépôt → cache, fusion par `plugin_version`,
      actualisation sélective (index + SHA-256).
- [x] `catalog.py` : cache, catalogue embarqué, actualisation distante.
- [x] Tri par `kind` (émulateur, front-end, outil, BIOS).
- [x] `installer.py` : téléchargement repris, `.part` → `os.replace`,
      vérification taille + SHA-256, écriture atomique.
- [x] Modes `appimage` et `archive` (`tar.gz` / `zip`), recherche du binaire.
- [x] `install.json` (version, source, URL, hash, date, binaire).
- [x] `.desktop` + `chmod 0755` + `update-desktop-database`.
- [x] Choix de source miroir/original, repli automatique, préférence mémorisée.
- [x] Désinstallation (binaire + raccourci), option de suppression des données
      protégée par une vérification de chemin sous `$HOME`.
- [x] `launcher.py` : lancement détaché, `xdg-open` sur les dossiers.
- [x] Hooks `post_install` / `pre_uninstall` affichés et journalisés.
- [ ] Tester un vrai asset upstream (réseau + installation réelle).
- [ ] Tester un mode `archive` réel (melonDS, MAME, Ludusavi).

### Vérification effectuée (hors GTK)

Serveur HTTP local + faux AppImage, catalogue synthétique :

```
install: True | version: 1.0
installé: True | version: 1.0
binaire: …/apps/rpcs3/rpcs3.AppImage
desktop: True
MAJ détectée: True
hash invalide refusé: Oui (fichier supprimé)
uninstall: True | reste: False | desktop: False
```

---

## Phase 3 — Interface complète

- [x] `pages/home.py` : installés, MAJ dispo, date du catalogue, accès rapides,
      « Tout mettre à jour ».
- [x] `pages/collection.py` : page générique par catégorie, groupes par famille,
      pastille, version, bouton installer/lancer.
- [x] `pages/detail.py` : en-tête, actions, progression, source, état,
      dossiers, BIOS, détails techniques, liens.
- [x] `pages/bios.py` : checklist des fichiers, présence réelle sur disque,
      dossier attendu, notes ; **aucun bouton de téléchargement**.
- [x] `pages/manager.py` : version, vérification, MAJ app, désinstallation,
      catalogue, plugins, source, langue, auto-check, MAJ en attente.
- [x] `pages/journalpage.py` : fenêtre de journal, dossier, vidage.
- [x] `pages/about.py` : version, licence, liens, langue, avertissement.
- [x] Recherche dans la sidebar.
- [ ] Test visuel réel : 3 tailles de fenêtre, clair/sombre, 4 accents GNOME.
- [ ] Vérifier `Adw.AlertDialog.set_extra_child` (case « supprimer les données »)
      sur la version de libadwaita de Fedora 41.

---

## Phase 4 — Catalogue et workflow miroir

- [x] `sources.yml` : 28 entrées (18 émulateurs, 4 front-ends, 3 utilitaires,
      3 packs BIOS), en-tête explicatif.
- [x] Dépôts hors GitHub : `host` (Forgejo/Gitea : Eden, Eden nightly, Ryubing),
      `url` + `version` (téléchargement direct : ES-DE), `url_regex` (CI qui
      publie ses liens dans le corps de la release), `rolling` (tags par commit).
- [x] `flatpak_id` : 12 entrées publiées sur Flathub, proposées en alternative
      à l'AppImage (sélecteur « Méthode d'installation » dans la page détail).
- [x] `tools/sync_assets.py` :
  - [x] `--emit-plugins` (sources.yml → plugins + index, sans réseau) ;
  - [x] API GitHub avec `GITHUB_TOKEN`, pré-releases optionnelles, sélection
        d'asset par regex et score (x86_64 / linux / AppImage) ;
  - [x] version inchangée = rien à faire sauf `--force` ;
  - [x] téléchargement + SHA-256 en un passage, refus > 2 Gio ;
  - [x] publication du miroir `assets-<id>-<tag>` via `gh` (repli REST) ;
  - [x] `catalog/index.json` (version, tag, notes, assets, mirror/upstream) ;
  - [x] `--only`, `--dry-run`, `--force`, résumé `$GITHUB_STEP_SUMMARY`.
- [x] `plugins/` généré (21 fichiers) + `plugins/index.json` déterministe.
- [x] `catalog/index.json` initial vide.
- [x] `.github/workflows/sync-assets.yml` (cron 04:00, dispatch, push ciblé,
      `contents: write`, concurrency, commit `chore(catalog): …`).
- [x] `tools/validate_plugins.py` (schéma, ids, dossiers, BIOS sans URL,
      cohérence de l'index).
- [x] `--dry-run` réel sur la liste : 17 entrées résolues, 0 erreur.
- [x] **Premier run réel** du workflow (14 miroirs, `contents: write` OK).
- [x] ES-DE : AppImage servi par `packages.es-de.org` (téléchargement direct,
      `version` manuelle à incrémenter).
- [ ] Compléter les entrées sans asset GitHub (Dolphin, RetroArch, Pegasus) :
      Dolphin reste installable via Flatpak ; RetroArch et Pegasus à trancher.

**Rappel** : `sources.yml` est le seul fichier à éditer pour ajouter un dépôt ;
`plugins/` et `catalog/` sont générés.

---

## Phase 5 — Mise à jour de l'application

- [x] `updater.py` : `check()` via l'API releases, comparaison de versions.
- [x] Mise à jour par git (`fetch` + `reset --hard origin/main` + `install.sh`,
      `pkexec` si `/opt` n'est pas inscriptible).
- [x] Mise à jour par archive de release (`SHA256SUMS`/digest, extraction,
      `install.sh --source`).
- [x] Vérification au lancement en arrière-plan, non bloquante.
- [x] Désinstallation complète depuis l'interface (`install.sh --uninstall`).
- [ ] Tester une vraie montée 0.1.0 → 0.1.1 (git et archive).
- [ ] `tools/bump_version.py` + `CHANGELOG.md`.

---

## Phase 6 — Wiki MkDocs

- [x] `wiki/` autoportant, copié de PS5-Fedora-Wiki : thème **shadcn**, accent
      `#3C6EB4`, `overrides/`, `css/emu-center.css`, `builds.css`,
      `js/lang-switch.js`, `requirements.txt` épinglé.
- [x] Plugins : `search` (fr/en), `i18n` suffixe FR par défaut + EN,
      `mkdocs-video`, `glightbox`, `minify`, extensions identiques.
- [x] 28 pages FR + 28 EN créées avec front matter (contenu « en cours de
      rédaction »).
- [x] Nav complète + 36 traductions EN.
- [x] `index.md` / `index.en.md` rédigés (présentation, liens, avertissement
      BIOS/ROM).
- [x] `.github/workflows/pages.yml` : build `--strict` vers `_site/wiki`,
      copie optionnelle de `web/`, `configure-pages` + `deploy-pages`.
- [x] Vérifié : `mkdocs build --strict` OK, 58 pages générées, assets corrects en
      sous-dossier `/wiki/`, sélecteur FR/EN présent.
- [ ] Rédiger le contenu des 28 pages (FR puis EN).
- [ ] Remplacer `assets/fedora.svg` par un logo Emu Center.
- [ ] Captures d'écran de l'application dans `wiki/docs/assets/`.

---

## Phase 7 — Site web et publication

- [ ] `web/index.html` : hero, captures, fonctionnalités, installation, liens,
      FAQ, pied de page.
- [ ] `web/en/index.html`.
- [ ] `web/assets/style.css` : accent `#3C6EB4`, clair/sombre, responsive.
- [ ] `web/assets/app.js` (menu mobile, copie de la commande d'installation).
- [ ] `.github/workflows/pages.yml` copie déjà `web/` : rien à changer.
- [ ] Activer GitHub Pages (voir « À faire côté GitHub » ci-dessous).
- [ ] Vérifier le site publié (desktop + mobile, FR + EN).

---

## Phase 8 — CI, release et finitions

- [x] `.github/workflows/validate.yml` : compileall, validation plugins,
      cohérence `sources.yml` ↔ `plugins/`, `mkdocs --strict`.
- [x] `.github/workflows/release.yml` : tag `v*` → archive
      `app/ plugins/ catalog/ README.md` + `SHA256SUMS` + release.
- [ ] `README.md` final (badges, captures, installation, liens).
- [ ] `CHANGELOG.md` 0.1.0.
- [ ] Test de bout en bout sur Fedora : clone, `install.sh`, 3 émulateurs,
      MAJ, désinstallation.
- [ ] Test de résilience : asset upstream supprimé → repli miroir.
- [ ] Test hors-ligne : l'application s'ouvre et affiche l'état « jamais
      synchronisé » sans erreur.
- [ ] Vérifier qu'aucun BIOS/ROM n'est dans le dépôt ni dans les releases.

### Vérifications déjà passées dans l'environnement de construction

- `python3 -m compileall -q app/emuc` → OK.
- 165 clés i18n utilisées, 165 en FR, 165 en EN, ensembles identiques.
- `plugins.load()` → 21 plugins ; `catalog.load()` → 0 entrée (normal).
- Installateur testé de bout en bout (voir Phase 2).
- `tools/sync_assets.py --emit-plugins` → 21 plugins, reproductible.
- `tools/validate_plugins.py` → 0 avertissement.
- `mkdocs build --strict` dans `wiki/` → 0 warning.
- Interface GTK : **non lançable ici** (PyGObject absent) → à valider sur Fedora.

---

## À faire côté GitHub (une seule fois)

1. **Settings → Actions → General → Workflow permissions** :
   *Read and write permissions* (sinon `sync-assets` ne peut pas committer ni
   publier les releases).
2. **Settings → Pages → Source : GitHub Actions**. Le workflow tente de
   l'activer seul (`enablement: true` + `gh api … build_type=workflow`) ; cette
   étape manuelle sert de filet de sécurité.
3. Pousser `main` : le premier `sync-assets` remplit `catalog/index.json` et crée
   les releases `assets-<id>-<tag>`.

---

## Reste à faire / backlog (après 0.1.0)

### Immédiat

- [ ] Commit + push de l'ensemble (wiki, workflow, application, cadrage).
- [ ] Lancer `sync-assets` à la main (`workflow_dispatch`, `only: rpcs3 pcsx2`).
- [ ] Lancer Emu Center sur Fedora et corriger les éventuels écarts GTK.
- [ ] Rédiger les pages du wiki.
- [ ] Site web.

### Fonctionnalités reportées

- [x] Support Flatpak comme mode de première classe : `flatpak_id` par entrée,
      installation/désinstallation `--user`, manifeste dédié, choix de méthode
      dans l'app (AppImage prioritaire).
- [ ] Archives 7z et binaires en plusieurs fichiers.
- [ ] Téléchargements parallèles + file d'attente visible.
- [ ] Vérification/réparation d'une installation.
- [ ] Profils de configuration par émulateur (sans BIOS).
- [ ] Bibliothèque de jeux + scraping de jaquettes.
- [ ] Ajout automatique des raccourcis Steam.
- [ ] Notifications de nouvelles versions.
- [ ] Mode hors-ligne complet avec cache des assets.
- [ ] Autres langues (ES, IT, DE, PT).
- [ ] aarch64 si des assets existent.
- [ ] Export/import de la configuration.
- [ ] Page « Diagnostic » (chemins, permissions, versions).
- [ ] Icônes d'application par plugin (actuellement icônes symboliques).

### Dette / qualité

- [ ] Tests unitaires de `installer.py` (reprise, extraction, hash).
- [ ] Tests UI (au moins un parcours install → lancement → désinstallation).
- [ ] Vérifier les licences de chaque logiciel mirroré (`mirror: false` si besoin).
- [ ] Suivre la taille totale des releases.

---

## Journal de bord

| Date | Étape | Note |
| --- | --- | --- |
| 2026-12-08 | Cadrage | `instructions.md` + `taches.md` rédigés |
| 2026-12-08 | Wiki | 56 pages FR/EN, thème shadcn, `mkdocs --strict` OK |
| 2026-12-08 | Workflow | 21 plugins générés, catalogue + miroir + validate/release |
| 2026-12-08 | Application | GTK4/Libadwaita 0.1.0, installateur testé hors GTK |
| 2026-12-08 | Icône | Source fournie découpée en 5 tailles PNG, thème Fedora |
| 2026-12-08 | Sources | 8 nouveaux dépôts (Eden stable/nightly, Ryubing, Lichii, Flycast Dojo, Xenia Canary, NeoStation, ES-DE) + 12 `flatpak_id` Flathub |

## Journal de bord — 2026-12-08 (phase store)

- Renommage de l'application en **PS5 Fedora - Gaming Center** (nom affiché, fenêtre,
  `.desktop`, README) ; l'identifiant technique et le dépôt restent `emu-center`.
- Nouvelle section **Découvrir** : store visuel (cartes, icônes Flathub, filtres par
  catégorie) ; sections **Émulateurs** (familles Sony/Nintendo/Sega/Microsoft/Neo Geo/
  arcade/autres), **Installés**, **Addons**.
- Bouton **Télécharger** avec choix de la source : AppImage du dépôt d'origine,
  miroir du projet, ou Flatpak Flathub.
- `sources.yml` : 77 entrées (44 émulateurs, 15 apps PC & Gaming,
  8 outils, 7 front-ends, 3 BIOS ; 64 avec un identifiant Flathub), catégories `sony`/`microsoft`, icônes `plugins/icons/<id>.png`.
- Miroir repensé : tous les assets dans la release **`latest`**, copie de secours dans
  **`backup`**, release **`addons`** pour les packs BIOS/jeux ; un dépôt disparu
  conserve son dernier asset (`frozen`).
- Accueil recentré sur l'application (icône + titre, mise à jour, désinstallation,
  langue, catalogue/plugins) ; fenêtre 16:9 adaptée à l'écran.
- Reste à valider sur Fedora : rendu des grilles et des popovers, installation réelle
  AppImage/Flatpak, migration du catalogue par le workflow.

## Journal de bord — 2026-12-18 (catalogue)

- Catalogue et plugins : actualisation automatique au lancement puis toutes les
  6 heures (minuterie GLib) ; le workflow « Sync assets » tourne aussi toutes les
  6 heures.
- Section Catalogue (Accueil → Mises à jour et Manager) : version du catalogue
  (`AAAA.MM.JJ-HHMM`), date de synchronisation, état (à jour / hors ligne),
  dernière vérification et catalogue de secours (version précédente).
- `catalog.py` : copie de secours `catalog-backup.json`, écrasement atomique du
  cache, horodatage `checked_at`.
- Wiki : page « Catalogue et mises à jour » (FR + EN).

## Journal de bord — 2026-12-18 (mises à jour)

- Menu « Mises à jour » dans la barre latérale, visible seulement quand une mise à
  jour existe : Gaming Center, applications installées, « Tout mettre à jour ».
- Choix de téléchargement : version (numéro de build) et source exacte (GitHub,
  site officiel, Flathub, notre dépôt latest, dépôt de secours backup) dans le
  menu d'installation et sur la fiche.
- Source « backup » dans l'installateur, les réglages et les mises à jour en
  attente.
- Mise à jour propre : AppImage remplacée atomiquement, archive extraite dans un
  dossier neuf puis échangée, manifeste et raccourci écrits atomiquement, ancien
  binaire et ancienne archive supprimés après succès.
- Testé hors GTK : mise à jour AppImage, mise à jour archive, échec de copie ou
  d'archive (ancienne version conservée), source backup enregistrée dans le
  manifeste.

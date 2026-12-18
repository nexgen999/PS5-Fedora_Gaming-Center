---
title: Catalogue et mises à jour
---

# Catalogue et mises à jour

Gaming Center lit son catalogue dans le dépôt : `catalog/index.json`. Ce fichier
liste la version et les fichiers de chaque application.

## Actualisation automatique

- **Au lancement** : le catalogue et les plugins sont récupérés depuis le dépôt.
- **Toutes les 6 heures** : l'application refait la même vérification en arrière-plan.
- **À la main** : Accueil → Mises à jour → Catalogue → *Actualiser le catalogue*.

Le workflow « Sync assets » du dépôt tourne aussi toutes les 6 heures. Il interroge
les dépôts d'origine et met à jour le catalogue.

## Version et état du catalogue

Dans Accueil → Mises à jour, la section Catalogue affiche :

| Ligne | Signification |
| --- | --- |
| Version du catalogue | Version compacte, tirée de la date de génération, par exemple `2026.12.14-1849`, et nombre d'entrées. |
| Dernière synchronisation | Date de génération du catalogue. |
| État | « À jour — synchronisé avec le dépôt », ou « Dépôt injoignable — dernier catalogue connu ». |
| Dernière vérification | Dernière fois que l'application a joint le dépôt. |
| Catalogue de secours | Version précédente gardée sur le disque, avec sa version et sa date. |

## Catalogue de secours

Avant de remplacer le catalogue par une nouvelle version, l'application copie
l'ancienne dans `~/.local/share/emu-center/cache/catalog-backup.json`. Si le dépôt
est injoignable, l'application continue avec le dernier catalogue connu, puis avec
celui livré avec l'application.

## Menu Mises à jour

Le menu « Mises à jour » apparaît dans la barre latérale dès qu'une mise à jour
est disponible (application ou applications installées). Il liste :

- la version de Gaming Center à installer, avec un bouton « Mettre à jour » et le
  lien vers les notes de version ;
- chaque application installée à mettre à jour, avec la version installée, la
  version disponible et la méthode d'installation ;
- le bouton « Tout mettre à jour », qui installe les mises à jour une par une.

La mise à jour est propre : le fichier est vérifié (SHA-256) puis remplacé de façon
atomique. L'ancien binaire et l'ancienne archive sont supprimés après succès. En
cas d'échec, l'ancienne version reste intacte.

## Version et source du téléchargement

Dans le menu de téléchargement d'une application (et sur sa fiche), chaque bouton
affiche :

- le format : AppImage, archive, RPM ou Flatpak ;
- la version, c'est-à-dire le numéro de build du catalogue ;
- la source exacte : GitHub (dépôt d'origine), site officiel, Flathub, notre dépôt
  (release `latest`) ou le dépôt de secours (release `backup`).

Le dépôt de secours permet de récupérer un fichier même si le dépôt d'origine ou
la release principale n'existe plus. La source préférée se règle dans le Manager.

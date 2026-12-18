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

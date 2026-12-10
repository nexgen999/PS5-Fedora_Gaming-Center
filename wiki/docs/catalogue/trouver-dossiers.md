---
title: Trouver les dossiers
---

# Trouver les dossiers

Chaque application crée ses dossiers au premier lancement. Cette page explique
comment les retrouver sur votre machine, pour vérifier ou compléter la page
[Dossiers d'application](dossiers.md).

## La méthode

1. Installez l'application avec Gaming Center.
2. Ouvrez un terminal.
3. Lancez l'application et laissez-la ouverte quelques secondes.
4. Dans le terminal, collez cette commande puis appuyez sur Entrée.

```bash
find ~ -maxdepth 4 -mmin -5 -not -path '*/.*cache*' 2>/dev/null
```

La commande liste les fichiers et les dossiers de votre compte modifiés dans
les 5 dernières minutes. Ce sont les fichiers que l'application vient de créer.

## Ce que fait la commande

| Option | Effet |
| --- | --- |
| `find ~` | Cherche dans votre dossier personnel |
| `-maxdepth 4` | Descend au plus 4 niveaux, assez pour `~/.config/app/...` |
| `-mmin -5` | Garde ce qui a changé dans les 5 dernières minutes |
| `-not -path '*/.*cache*'` | Cache les dossiers de cache, souvent bruyants |
| `2>/dev/null` | Masque les erreurs de permission |

!!! tip "Résultat plus court"
    Ajoutez `-type d` pour ne garder que les dossiers :
    `find ~ -maxdepth 4 -type d -mmin -5 -not -path '*/.*cache*' 2>/dev/null`

!!! tip "Application lente à démarrer"
    Remplacez `-5` par `-15` pour voir les 15 dernières minutes.

## Trouver seulement les nouveautés

Pour ne voir que ce que l'application a créé, notez la liste avant de la lancer :

```bash
find ~ -maxdepth 4 -not -path '*/.*cache*' 2>/dev/null | sort > /tmp/avant.txt
```

Lancez l'application, fermez-la, puis comparez :

```bash
find ~ -maxdepth 4 -not -path '*/.*cache*' 2>/dev/null | sort > /tmp/apres.txt
diff /tmp/avant.txt /tmp/apres.txt
```

Les lignes qui commencent par `>` sont les fichiers ajoutés par l'application.

## Vérifier les dossiers BIOS

Après avoir ouvert un émulateur, déposez vos BIOS dans le dossier indiqué sur la
page [Dossiers d'application](dossiers.md). Gaming Center ne télécharge aucun
BIOS ni firmware.

!!! note "Les chemins suivent votre compte"
    Sur la page « Dossiers d'application », `~` est le dossier de votre compte,
    par exemple `/home/ps5`. Si `XDG_CONFIG_HOME` ou `XDG_DATA_HOME` sont
    définis, remplacez `~/.config` et `~/.local/share` par leur valeur.

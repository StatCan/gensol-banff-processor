# Notes de version du processeur Banff

## 2026-Décembre-17 (Version `2.1.1`)

* Utiliser la nouvelle fonction `join_arrow_tables()` avec le backend PyArrow
  * il s’agit d’un contournement pour https://github.com/apache/arrow/issues/54885
  * nécessite `banff >= 3.2.2`, puisque la fonction provient du sous-paquet `_common`
  * utiliser `banff.options.join_backend='duckdb'` pour utiliser le moteur DuckDB à l’échelle des packages Banff et BanffProcess
* Suppression de la limite maximale de caractères sur les champs `leftside` et `rightside` du schéma de métadonnées Edits
* Les ensembles de données contenant des données de caractères utiliseront désormais `large_string` au lieu de `string` afin de permettre l'utilisation d'ensembles de données plus volumineux qui dépasseraient autrement la capacité de mémoire définie par le type `string`.
* Correction d'un bogue qui faisait en sorte que les colonnes catégorielles ou de type dictionnaire des fichiers de données d'entrée perdaient leur type de données (dtype) après l'application d'un contrôle de processus via DuckDB.
* Correction d'un bogue entraînant la génération de fichiers de sortie incorrects pour certains algorithmes lors de l'appel d'Estimator dans une tâche.

## 2026-Juillet-16 (Version `2.1.0`)

* Supprimer la limite supérieure de version pour pyarrow
* Abandonner la prise en charge de pyarrow 9.1.*
* Ajouter des tests pour Python 3.14
* Améliorer le chargement des plugins afin de mieux signaler les problèmes liés au répertoire des plugins et d'afficher des messages de débogage indiquant la progression
* Remplacer la méthode obsolète `.fetch_arrow_table()` de DuckDB par la méthode `.to_arrow_table()`, qui assure la compatibilité ascendante
* La version minimale de Pandas est passée à 2.2.0
* Amélioration de la signalisation des erreurs de métadonnées lors de la validation
* Amélioration de la normalisation des entrées lors de l’initialisation des métadonnées afin de supprimer correctement les champs ne contenant que des espaces blancs
* `save_format` peut désormais être spécifié sous la forme ".parquet" (au lieu de ".parq") et sera utilisé à la place de la forme abrégée lors de l'enregistrement des résultats.
* Mise à jour de la dépendance DuckDB pour permettre l'utilisation des versions 1.4.0 et supérieures ou 1.3.0 et inférieures.
* Corrige un problème provoquant le plantage des contrôles de processus avec une erreur `AttributeError`, lié à la version 1.4.0 et supérieure de DuckDB
* Outlier : paramètre de méthode
  * Les méthodes 'CURRENT', 'HISTORIC' et 'RATIO' sont obsolètes. Elles ont été remplacées par la méthode 'HB' (HIDIROGLOU-BERTHELOT).
  * 'SIGMAGAP' a été renommé 'SG'; seule cette forme abrégée est autorisée dans les métadonnées Outlierspecs
* Le fichier de données auxiliaires n'est plus pris en charge.
* Ajout de la prise en charge d'Apache Arrow IPC et Feather comme formats de sortie
* Suppression de la prise en charge de Python 3.10
* Les métadonnées 'Edits' permettent désormais d'ajouter un nombre illimité d'éléments de 'edits'
* De nouveaux paramètres ont été ajoutés au processus Outlier et à la table de métadonnées : `lowerp` et `upperp`
  * Prise en charge d'une nouvelle fonctionnalité de la procédure Outlier de Banff : percentiles ajustables lors du calcul de Q1 et Q3
* L'emplacement de votre fichier JSON d'entrée peut maintenant être fourni comme un chemin relatif à votre CWD ou comme un chemin de fichier entièrement qualifié.

## 2025-Juin-2 (Version `2.0.3`)

* Diverses mises à jour de la documentation pour la version publique sur github

## 2025-Mars-07 (Version `2.0.2`)

* Correction d'un bogue où l'on s'attendait à ce que toutes les procs d'un fichier de travail existent, plutôt que les procs appelées dans la séquence de travail active.
* Nouveaux paramètres d'entrée ajoutés
    * `indata_hist_filename`, `indata_aux_filename` et `instatus_hist_filename`
    * Destiné à remplacer les anciens `histdata_filename`, `auxdata_filename` et `histstatus_filename`, bien que l'un ou l'autre puisse être utilisé jusqu'à ce qu'ils soient complètement obsolètes.
* Correction d'un bogue empêchant les contrôles de processus utilisant le même identifiant de contrôle, le même paramètre et le même fichier cible, mais des valeurs différentes.
* Une clarification concernant l'utilisation de tables sur disque dans les champs de valeur des contrôles de processus a été ajoutée au guide de l'utilisateur du processeur.

## 2025-24-janvier (Version `2.0.1`)

* Documentation : 
    * Diverses mises à jour mineures
    * La version française de metadata-tables.md a été ajoutée.
* Dépendances : 
    * Les versions de Duckdb et de Pyarrow sont maintenant limitées à moins à 2 et 19, respectivement, suite à des problèmes de compatibilité avec la version 19 de pyarrow et les versions disponibles de pandas et de duckdb.

## 2025-13-janvier (Version `2.0.0`)

Version de production initiale de la version Python du processeur Banff.
* Compatible avec banff v3.1
* Pour une description détaillée des nouvelles fonctionnalités et des différences entre les versions basées sur SAS, veuillez consulter notre [guide de migration](./migrating-from-sas-python.md)

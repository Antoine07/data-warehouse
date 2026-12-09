# Exercice — Auditer le lot préparé

**Objectif** — Justifier les rejets et contrôler la relance. **Prérequis** — Écriture dans PostgreSQL et requêtes avec `GROUP BY`.

**Départ.** Reprenez dans votre notebook le CSV `data/deliveries.csv`, la connexion PostgreSQL et la jointure avec les trajets. Avant de transformer le lot, attribuez à chaque ligne son numéro `ligne_source`, en commençant à 2 après l’en-tête du CSV.

1. **Préparez le lot.** Réunissez la normalisation, la sélection des versions et les contrôles métier vus dans le chapitre. Gardez une ligne par livraison acceptée dans `preparees`. Conservez dans `rejets` le numéro de ligne, l’identifiant et un motif pour chaque ligne écartée, versions comprises.
2. **Chargez ensemble les deux tables** `staging.livraisons_preparees` et `staging.rejets_livraisons` avec la transaction de la carte précédente. Dans `psql`, `\d staging.livraisons_preparees` affiche les colonnes attendues.
3. **Vérifiez le résultat.** Comptez les rejets par motif, retrouvez les lignes de `L011` et comparez la somme des effectifs des deux tables à celui du CSV. Contrôlez l’unicité de `livraison_id` dans le lot préparé. Relancez le chargement et comparez les mêmes contrôles.

**À rendre.** Le notebook, les requêtes de contrôle, les relevés des deux exécutions et une explication d’un rejet de `L011`.

<details><summary>Indices gradués</summary>

1. Le numéro de ligne du CSV se trouve dans `ligne_source`.
2. Comparer `count(*)` à `count(DISTINCT livraison_id)` dans le lot préparé.

</details>

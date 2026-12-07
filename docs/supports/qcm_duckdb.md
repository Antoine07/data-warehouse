---
marp: true
html: true
---

## QCM — Moteur et entrepôt

Une équipe stocke dans DuckDB des tables harmonisées issues de plusieurs sources. Quel est le rôle de DuckDB dans cette architecture ?

- **A.** Il définit les indicateurs métier utilisés dans les rapports.
- **B.** Il affiche les tableaux de bord aux utilisateurs.
- **C.** Il exécute les requêtes SQL sur les tables analytiques.

<details><summary>Réponse expliquée</summary>

**C.** DuckDB est le moteur de base de données. Les tables organisées pour l’analyse et leur historique constituent l’entrepôt.

</details>

---

## QCM — Moteur embarqué

Où le moteur DuckDB s’exécute-t-il quand un notebook Python ouvre une connexion locale ?

- **A.** Dans le processus Python du notebook.
- **B.** Dans le processus du serveur PostgreSQL.
- **C.** Dans un serveur DuckDB distant.

<details><summary>Réponse expliquée</summary>

**A.** DuckDB est embarqué dans l’application qui l’utilise. Dans ce cas, Python lance le moteur localement.

</details>

---

## QCM — Stockage en colonnes

Quel intérêt présente le stockage en colonnes pour une requête qui additionne une seule mesure ?

- **A.** Le moteur prépare une copie de chaque ligne complète.
- **B.** Le moteur regroupe automatiquement les données par date.
- **C.** Le moteur peut lire surtout la colonne utilisée.

<details><summary>Réponse expliquée</summary>

**C.** Une agrégation peut lire les valeurs de la colonne utile. Le travail de lecture dépend des colonnes sollicitées et du format des données.

</details>

---

## QCM — Profilage avec DESCRIBE

Avant une conversion, que permet de vérifier `DESCRIBE` sur le résultat d’une lecture de fichier ?

- **A.** Les identifiants qui apparaissent plusieurs fois.
- **B.** Les noms des colonnes et leurs types.
- **C.** Les clés qui correspondent dans un autre fichier.

<details><summary>Réponse expliquée</summary>

**B.** `DESCRIBE` décrit la structure du résultat. Les doublons et les correspondances demandent des requêtes sur les valeurs.

</details>

---

## QCM — Compter les valeurs renseignées

Une colonne `montant` contient `12`, `NULL` et `0`. Que renvoie `COUNT(montant)` ?

- **A.** 2
- **B.** 3
- **C.** 1

<details><summary>Réponse expliquée</summary>

**A.** `COUNT(montant)` ignore `NULL`. Zéro est une valeur renseignée, donc deux valeurs sont comptées.

</details>

---

## QCM — Conversion tolérante

Que renvoie `TRY_CAST('inconnu' AS INTEGER)` dans DuckDB ?

- **A.** `NULL`
- **B.** `0`
- **C.** Une erreur de conversion qui interrompt la requête.

<details><summary>Réponse expliquée</summary>

**A.** `TRY_CAST` renvoie `NULL` lorsqu’il échoue. On peut ensuite contrôler les lignes concernées.

</details>

---

## QCM — Valeur de remplacement

Quel est le résultat de `COALESCE(NULL, 4, 8)` ?

- **A.** `4`
- **B.** `8`
- **C.** `NULL`

<details><summary>Réponse expliquée</summary>

**A.** `COALESCE` renvoie la première valeur renseignée dans l’ordre des arguments.

</details>

---

## QCM — Jointure interne

On relie des commandes à des clients avec un `INNER JOIN` sur l’identifiant du client. Quelles commandes apparaissent ?

- **A.** Toutes les commandes, avec un nom vide en cas d’absence.
- **B.** Celles qui ont une correspondance dans la table des clients.
- **C.** Les commandes sans correspondance dans la table des clients.

<details><summary>Réponse expliquée</summary>

**B.** Une jointure interne produit les lignes pour lesquelles la condition de jointure trouve une correspondance dans les deux tables.

</details>

---

## QCM — Jointure gauche

Dans `articles LEFT JOIN categories`, que devient un article dont le code de catégorie ne correspond à aucune ligne ?

- **A.** Il reste dans le résultat avec la première catégorie disponible.
- **B.** Il disparaît du résultat lorsque la jointure ne trouve aucune catégorie.
- **C.** Il reste dans le résultat et les champs de la catégorie valent `NULL`.

<details><summary>Réponse expliquée</summary>

**C.** `LEFT JOIN` conserve les lignes de la table placée à gauche. Les colonnes de droite sont à `NULL` pour ces lignes.

</details>

---

## QCM — Jointure droite

Dans `reservations RIGHT JOIN salles`, que devient une salle qui n’a aucune réservation ?

- **A.** Elle reste visible avec des champs de réservation à `NULL`.
- **B.** Elle apparaît avec les valeurs de sa dernière réservation.
- **C.** Elle disparaît puisque la table des réservations est à gauche.

<details><summary>Réponse expliquée</summary>

**A.** `RIGHT JOIN` conserve les lignes de la table de droite. Ici, cette table contient les salles.

</details>

---

## QCM — Condition de jointure

Une table `commandes` contient `client_id`. La table `clients` contient un identifiant unique `id`. Quelle condition rattache chaque commande à son client ?

- **A.** `ON commandes.id = clients.id`
- **B.** `ON commandes.client_id IS NOT NULL`
- **C.** `ON commandes.client_id = clients.id`

<details><summary>Réponse expliquée</summary>

**C.** La condition `ON` compare la référence portée par la commande avec la clé du client.

</details>

---

## QCM — Agrégation et grain

Une table contient une ligne par paiement. Quel est le grain du résultat de `SELECT agence, SUM(montant) FROM paiements GROUP BY agence` ?

- **A.** Une ligne par paiement, avec le montant de son agence.
- **B.** Une ligne pour l’ensemble des agences.
- **C.** Une ligne par agence présente dans les paiements.

<details><summary>Réponse expliquée</summary>

**C.** `GROUP BY agence` forme un groupe par agence. `SUM` calcule un total pour chacun de ces groupes.

</details>

---

## QCM — Filtrer un groupe

Quelle clause permet de garder les catégories qui comptent au moins trois lignes après un `GROUP BY` ?

- **A.** `WHERE COUNT(*) >= 3`
- **B.** `HAVING COUNT(*) >= 3`
- **C.** `LIMIT 3`

<details><summary>Réponse expliquée</summary>

**B.** `HAVING` filtre les groupes après le calcul des agrégats. `WHERE` agit sur les lignes en entrée.

</details>

---

## QCM — Fonction de fenêtre

Que produit `SUM(montant) OVER ()` à côté du montant de chaque ligne ?

- **A.** Un seul total qui remplace toutes les lignes.
- **B.** Le total général, affiché sur chaque ligne.
- **C.** Un cumul qui dépend de l’ordre des lignes.

<details><summary>Réponse expliquée</summary>

**B.** `OVER ()` utilise l’ensemble des lignes du résultat pour le calcul et conserve chaque ligne.

</details>

---

## QCM — Lire un Pareto

Que représente la courbe d’un diagramme de Pareto du chiffre d’affaires ?

- **A.** Le montant de chaque élément sur le même axe que les barres.
- **B.** La part cumulée du chiffre d’affaires quand les éléments sont classés du plus fort au plus faible.
- **C.** L’évolution chronologique des ventes.

<details><summary>Réponse expliquée</summary>

**B.** Les barres montrent les montants individuels. La courbe additionne leurs contributions dans l’ordre décroissant.

</details>

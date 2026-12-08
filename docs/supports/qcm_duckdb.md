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

---

## QCM — Plusieurs correspondances à la jointure

Une table contient deux commandes. La première a deux lignes de détail. La deuxième n’en a aucune. Combien de lignes donne un `LEFT JOIN` avec les commandes à gauche et leurs détails à droite ?

- **A.** Deux lignes.
- **B.** Trois lignes.
- **C.** Quatre lignes.

<details><summary>Réponse expliquée</summary>

**B.** La première commande apparaît deux fois, une fois par détail. La deuxième reste visible sur une ligne avec des colonnes de détail à `NULL`.

</details>

---

## QCM — Lignes sans correspondance

On relie des clients à leurs commandes avec un `LEFT JOIN` depuis `clients`. Les commandes ont l’alias `c` et leur identifiant `c.id` est renseigné dans la table. Quel filtre garde les clients sans commande ?

- **A.** `WHERE c.id IS NULL`
- **B.** `WHERE clients.id IS NULL`
- **C.** `WHERE c.id IS NOT NULL`

<details><summary>Réponse expliquée</summary>

**A.** Pour un client sans commande, la jointure conserve sa ligne et les champs issus de `c` valent `NULL`. Le filtre teste l’identifiant du côté des commandes.

</details>

---

## QCM — Lire une moyenne mobile

```sql
SELECT day, temperature,
       AVG(temperature) OVER (
           ORDER BY day
           ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
       ) AS moving_average
FROM temperatures;
```

Il y a une mesure par jour du jour 1 au jour 6. Pour le jour 4, quelles mesures entrent dans le calcul ?

- **A.** Celles des jours 1, 2 et 3.
- **B.** Celles des jours 4, 5 et 6.
- **C.** Celles des jours 2, 3 et 4.

<details><summary>Réponse expliquée</summary>

**C.** `2 PRECEDING` prend les deux lignes précédentes dans l’ordre des jours. `CURRENT ROW` inclut la ligne du jour 4.

</details>

---

## QCM — Moyenne mobile au début du tableau

On calcule la moyenne de la ligne courante et des deux lignes précédentes. Les deux premières températures valent 4 et 8 °C. Quelle moyenne apparaît sur la deuxième ligne ?

- **A.** 6 °C.
- **B.** 8 °C.
- **C.** `NULL`.

<details><summary>Réponse expliquée</summary>

**A.** À la deuxième ligne, la fenêtre contient les deux mesures disponibles. La moyenne vaut (4 + 8) ÷ 2, soit 6 °C.

</details>

---

## QCM — Deux axes du diagramme de Pareto

Dans un Pareto des coûts par cause de retour, la deuxième barre vaut 30 € et le point de la courbe au même rang vaut 75 %. Comment lire ces valeurs ?

- **A.** Les deux premières causes coûtent ensemble 30 €. La deuxième représente 75 % du coût total.
- **B.** La deuxième cause coûte 30 €. Les deux premières représentent ensemble 75 % du coût total.
- **C.** Le coût total vaut 30 €. La première cause représente 75 % de ce coût.

<details><summary>Réponse expliquée</summary>

**B.** La barre donne le montant de la cause au rang considéré. La courbe donne la part du total représentée par toutes les causes jusqu’à ce rang.

</details>

---

## QCM — Premier rang qui atteint le seuil

Dans un diagramme de Pareto, la part cumulée atteint 53 %, 78 % et 92 % aux trois premiers rangs. Quels éléments faut-il retenir pour atteindre au moins 80 % du total ?

- **A.** Le premier élément.
- **B.** Les deux premiers éléments.
- **C.** Les trois premiers éléments.

<details><summary>Réponse expliquée</summary>

**C.** Le cumul atteint seulement 78 % avec les deux premiers éléments. Le troisième le fait passer à 92 % et fait donc partie de la sélection.

</details>

---

## QCM — Lire une CTE

```sql
WITH revenus AS (
    SELECT categorie, SUM(montant) AS ca
    FROM ventes
    GROUP BY categorie
)
SELECT categorie, ca FROM revenus;
```

Que désigne `revenus` dans cette requête ?

- **A.** Le résultat intermédiaire nommé que le dernier `SELECT` utilise.
- **B.** Une table enregistrée dans la base après la requête.
- **C.** Une colonne ajoutée à `ventes`.

<details><summary>Réponse expliquée</summary>

**A.** Une CTE, ou expression de table commune, donne un nom à un résultat intermédiaire avec `WITH`. Ici, la suite de la requête utilise ce résultat avec `FROM revenus`.

</details>

---

## QCM — Nettoyer puis convertir une remise

```sql
TRY_CAST(
    COALESCE(NULLIF(TRIM(discount), ''), '0')
    AS DECIMAL(9, 6)
)
```

Que renvoie cette expression pour un champ qui contient seulement des espaces, puis pour un champ qui contient `abc` ?

- **A.** `0` dans les deux cas.
- **B.** `0` pour les espaces, `NULL` pour `abc`.
- **C.** `NULL` dans les deux cas.

<details><summary>Réponse expliquée</summary>

**B.** `TRIM` retire les espaces et `NULLIF` transforme la chaîne vide en `NULL`. `COALESCE` fournit alors le texte `'0'`, que `TRY_CAST` convertit en décimal. Le texte `'abc'` arrive jusqu’à `TRY_CAST`, qui renvoie `NULL` à l’échec de la conversion.

</details>

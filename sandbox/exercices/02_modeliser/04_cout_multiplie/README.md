# Exercice — Corriger un coût multiplié après une jointure

**Objectif** — Repérer une incohérence de grains. **Prérequis** — Grain de livraison et cardinalité.

La tournée `T-A` a trois livraisons. Une nouvelle table de préparation contient deux mesures pour cette tournée, une par rapport transmis. Une jointure par `tournee_id` produit six lignes. Expliquez le problème et proposez une règle qui préserve le grain de la mesure que vous voulez agréger.

**Livrable et réussite** — Le nombre de lignes attendu, le niveau de regroupement retenu et un contrôle avant et après la jointure.

<details><summary>Indices gradués</summary>

1. Comparer les nombres de lignes de chaque côté de la jointure.
2. Déterminer si les deux rapports sont des versions ou des mesures indépendantes avant de les agréger.

</details>

# Exercice — Corriger un coût multiplié après une jointure

**Objectif** — Repérer une incohérence de grains. **Prérequis** — Grain de livraison et cardinalité.

La tournée `T-A` a trois livraisons, chacune avec son coût. Une autre table contient deux rapports distincts pour cette tournée. Un collègue joint les tables sur `tournee_id` et additionne les coûts obtenus.

1. Dessinez les correspondances entre les livraisons et les rapports. Déduisez le nombre de lignes produit par cette jointure et l’effet sur le coût total.
2. Proposez une règle de préparation des rapports pour conserver une ligne par livraison. Expliquez comment vérifier que les coûts sont cohérents avant et après la jointure.

**À rendre.** Le dessin, le calcul du nombre de lignes et la règle avec son contrôle.

<details><summary>Indices gradués</summary>

1. Comparer les nombres de lignes de chaque côté de la jointure.
2. Déterminer si les deux rapports sont des versions ou des mesures indépendantes avant de les agréger.

</details>

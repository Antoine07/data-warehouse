# Exercice — Corriger une jointure qui perd des livraisons

**Objectif** — Déboguer l’enrichissement avec les traces. **Prérequis** — `merge`, cardinalité et trace facultative.

Reprenez les lignes de `brutes` avec les identifiants normalisés de `cles` et nommez ce DataFrame `livraisons`. Le DataFrame `trajets` vient de `sources.trajets`.

Un collègue exécute `livraisons.merge(trajets, on="livraison_id")`. Il obtient moins de lignes que dans le CSV. Corrigez la jointure pour conserver chaque ligne du dispatch et vérifier l’unicité des clés côté trajets. Comparez les effectifs avant et après. Examinez `distance_m` pour `L006` et expliquez la valeur affichée.

**À rendre.** L’instruction corrigée, les effectifs et votre observation sur `L006`.

<details><summary>Indices gradués</summary>

1. La jointure pandas est interne par défaut.
2. Vérifier la contrainte d’unicité attendue du côté des trajets.

</details>

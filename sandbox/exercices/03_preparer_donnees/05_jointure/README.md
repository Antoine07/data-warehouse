# Exercice — Corriger une jointure qui perd des livraisons

**Objectif** — Déboguer l’enrichissement avec les traces. **Prérequis** — `merge`, cardinalité et trace facultative.

Un collègue exécute `livraisons.merge(trajets, on="livraison_id")`. Il obtient moins de lignes que dans le CSV. Corriger l’instruction, puis vérifier le nombre de lignes et la distance de `L006`.

**Livrable et réussite** — Une jointure corrigée qui garde les 15 lignes et détecte un identifiant dupliqué côté trajets.

<details><summary>Indices gradués</summary>

1. La jointure pandas est interne par défaut.
2. Vérifier la contrainte d’unicité attendue du côté des trajets.

</details>

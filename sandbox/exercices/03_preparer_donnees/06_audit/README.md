# Exercice — Auditer le lot préparé

**Objectif** — Justifier les rejets et contrôler la relance. **Prérequis** — Écriture dans PostgreSQL et requêtes avec `GROUP BY`.

Dans votre notebook, reprenez les transformations précédentes pour obtenir les livraisons préparées et les rejets. Chargez les deux tableaux dans une même transaction. Comptez les rejets par motif et repérez les lignes qui concernent `L011`. Relancez le chargement, contrôlez l’unicité du lot préparé et choisissez un rejet à expliquer au responsable d’exploitation.

**Livrable et réussite** — Une requête de contrôle, le bilan de `L011`, et la preuve que les 15 lignes sont réparties entre le lot préparé et le registre des rejets lors des deux exécutions.

<details><summary>Indices gradués</summary>

1. Le numéro de ligne du CSV se trouve dans `ligne_source`.
2. Comparer `count(*)` à `count(DISTINCT livraison_id)` dans le lot préparé.

</details>

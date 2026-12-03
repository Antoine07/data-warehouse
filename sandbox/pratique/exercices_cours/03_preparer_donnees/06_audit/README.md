# Exercice — Auditer le lot préparé

**Objectif** — Justifier les rejets et contrôler la relance. **Prérequis** — Mode `--charger` et requêtes avec `GROUP BY`.

Charger le lot, puis compter les rejets par motif et repérer les lignes qui concernent `L011`. Relancer le chargement et contrôler l’unicité du lot préparé. Choisir un rejet à expliquer au responsable d’exploitation.

**Livrable et réussite** — Une requête de contrôle, le bilan de `L011`, et la preuve que les 15 lignes sont réparties entre le lot préparé et le registre des rejets lors des deux exécutions.

<details><summary>Indices gradués</summary>

1. Le numéro de ligne du CSV se trouve dans `ligne_source`.
2. Comparer `count(*)` à `count(DISTINCT livraison_id)` dans le lot préparé.

</details>

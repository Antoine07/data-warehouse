# Exercice 04 — Conserver une preuve de l’export

`04_raw_load/task.sql` · `python run.py 04`

Passez au fichier complet. Le lanceur expose `data/deliveries.csv` sous le nom `source_file`, en texte. Il copie aussi les quatre tables PostgreSQL vers `raw.trips`, `raw.drivers`, `raw.vehicles` et `raw.zones`.

Créez `raw.deliveries` avec toutes les colonnes intactes et un numéro `source_line` qui commence à 2 (en-tête exclu). Relancez deux fois. Vérifiez le volume, les espaces de la deuxième livraison et la virgule du premier coût.

**À rendre.** La table brute et le même décompte après deux exécutions.

<details><summary>Deux indices si besoin</summary>

1. `CREATE OR REPLACE TABLE … AS SELECT …` remplace l’instantané.
2. Dans une lecture séquentielle simple, `row_number() OVER ()` numérote les lignes dès 1.

</details>

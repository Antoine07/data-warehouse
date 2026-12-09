# Exercice 05 — Vérifier un mini-ETL

Dans `test_mini_etl.py`, les quantités et les prix de `sales_raw` sont du texte. Convertissez-les avec `TRY_CAST` en entier et en décimal. Retenez les lignes de quantité strictement positive, puis calculez le nombre de ventes retenues et la somme des produits quantité × prix.

À partir des lignes de la partie Arrange, déterminez à la main quelles ventes passent le filtre. Déduisez leur nombre et leur montant total. Comparez ces deux valeurs à celles renvoyées par DuckDB dans la partie Assert. Utilisez un `Decimal` pour le montant attendu.

**Lancer le test.** Depuis `/atelier`, exécutez `python -m pytest -v exercices/pytest_duckdb/05_mini_etl`.

**À rendre.** Le test qui passe, avec sa docstring et les étapes AAA.

Une fois les exercices du support complétés, exécutez-les ensemble avec `python -m pytest -v exercices/pytest_duckdb`.

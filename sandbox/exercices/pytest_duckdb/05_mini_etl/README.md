# Exercice 05 — Vérifier un mini-ETL

Dans `test_mini_etl.py`, les quantités et les prix de `sales_raw` sont du texte. Convertissez-les avec `TRY_CAST` en entier et en décimal. Retenez les lignes de quantité strictement positive, puis calculez le nombre de ventes retenues et la somme des produits quantité × prix.

Vérifiez qu’il reste **une vente** et que le total vaut `Decimal("200.00")`. Le nombre de lignes permet de contrôler le rejet de la quantité illisible. La quantité négative permet de détecter un filtre oublié.

**Lancer le test.** Depuis `/atelier`, exécutez `python -m pytest -v exercices/pytest_duckdb/05_mini_etl`.

**À rendre.** Le test qui passe, avec sa docstring et les étapes AAA.

Une fois les exercices du support complétés, exécutez-les ensemble avec `python -m pytest -v exercices/pytest_duckdb`.

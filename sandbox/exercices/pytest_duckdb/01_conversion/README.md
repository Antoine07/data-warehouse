# Exercice 01 — Convertir une quantité

Complétez `test_conversion.py`. Convertissez la quantité textuelle `"12"` en `INTEGER` avec `TRY_CAST`. Récupérez une seule valeur avec `fetchone()[0]`, puis vérifiez qu’elle est de type entier et qu’elle représente la même quantité.

Dans la requête, `?` représente le paramètre. Passez `[quantity]` comme second argument de `db.execute`.

**Lancer le test.** Depuis `/atelier`, exécutez `python -m pytest -v exercices/pytest_duckdb/01_conversion`.

**À rendre.** Le test qui passe, avec sa docstring et les étapes AAA.

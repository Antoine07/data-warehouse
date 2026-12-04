# Faire échouer le test sur une erreur de frontière

Écrivez un test avec `@pytest.mark.parametrize`. Pour chaque cas, videz `registre` dans la base du test et insérez une livraison promise à 09:00. Essayez successivement 08:59, 09:00, 09:01 et une heure réelle absente. Exécutez la requête de l’exercice 2. Associez manuellement chaque heure à la valeur attendue.

**Manipulation.** Dans votre SQL, remplacez provisoirement `<=` par `<`. Identifiez le seul cas qui doit échouer, puis rétablissez la bonne règle.

Écrivez le test dans `test_boundary.py`, puis lancez `python -m pytest -q 10_boundary_cases/test_boundary.py` depuis `/atelier/exercices/exercices_duckdb`.

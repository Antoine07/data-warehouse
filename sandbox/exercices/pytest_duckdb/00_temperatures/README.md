# Exercice 00 — Tester le nettoyage des températures

Complétez les deux fonctions de `temperatures.py`. Elles reçoivent un tableau NumPy. Écrivez les tests dans `test_temperatures.py` en suivant les étapes AAA.

1. **Filtrez les températures.** `positive_temperatures` garde les valeurs strictement positives. Complétez le test sur `[-2, 0, 5, 8]`, puis ajoutez un cas avec des valeurs toutes négatives et un autre avec `np.nan`. Utilisez `np.testing.assert_array_equal` pour comparer les tableaux.
2. **Testez le nettoyage.** `clean_temperatures` remplace les valeurs manquantes ou hors de l’intervalle [−20, 25] °C, bornes incluses, par la moyenne des valeurs valides. Sur `[2, 8, np.nan, 65]`, calculez à la main le tableau attendu, puis comparez-le au résultat de la fonction.
3. **Contrôlez le lot de janvier.** Le fichier de test charge `january` depuis `data/january_temperatures.csv`. Vérifiez que le résultat contient 31 valeurs, toutes renseignées et dans l’intervalle autorisé. Vérifiez que les valeurs initialement valides sont conservées à leur position.
4. **Prévoyez le cas sans valeur valide.** La fonction doit lever `ValueError` si le tableau ne contient aucune valeur valide. Vérifiez ce comportement dans un test avec `pytest.raises(ValueError)`.

Depuis `/atelier`, lancez `python -m pytest -v exercices/pytest_duckdb/00_temperatures`.

Rendez les fonctions et leurs tests. Ajoutez une docstring à chaque test.

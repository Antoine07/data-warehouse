# Du compteur au débit moyen

Les relevés sont dans `data/water_readings.csv`. Calculez la consommation et le débit entre deux relevés, puis le débit global sur toute la période. Comparez au résultat de la moyenne des deux débits.

Dans `pipeline.py`, interrogez la table `water_intervals`. Ajoutez un test avec deux index identiques.

**À rendre.** L’ordre des opérations ETL, la requête du débit global et le test.

Depuis ce dossier, lancez `python pipeline.py` et `python -m pytest -q`.

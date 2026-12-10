# Du compteur au débit moyen

Le service de suivi de la consommation d’eau veut connaître le débit moyen sur l’ensemble de la période observée. Vous allez suivre les relevés du CSV jusqu’à DuckDB, puis compléter le calcul et le tester.

**Départ.** Dans JupyterLab, ouvrez le dossier `etl_compteur` dans `exercices`. Depuis un terminal ouvert dans ce dossier, lancez `python pipeline.py` pour afficher les intervalles calculés à partir de `data/water_readings.csv`.

1. **Repérez les étapes.** Dans `pipeline.py`, retrouvez les instructions qui extraient, transforment et chargent les données. Dessinez ces trois étapes dans l’ordre et indiquez pour chacune l’outil utilisé et ce qu’elle produit. Dessinez ensuite la version ELT et précisez ce que contiendrait la première table créée dans DuckDB.
2. **Comparez les deux débits.** Pour chaque paire de relevés consécutifs du CSV, calculez à la main la durée, le volume consommé et le débit. Contrôlez vos calculs avec les colonnes `minutes`, `liters` et `liters_per_minute` de `water_intervals`. À l’endroit indiqué dans `pipeline.py`, ajoutez une requête qui affiche sur une ligne le débit global de la période (`debit_global`) et la moyenne arithmétique des débits par intervalle (`moyenne_des_debits`), en L/min. Indiquez lequel répond à la demande du service et expliquez le rôle des durées dans chaque calcul.
3. **Testez un compteur à l’arrêt.** Ajoutez un test dans `test_pipeline.py` en vous inspirant du test fourni. Préparez deux relevés aux minutes 0 et 5 avec le même index de 200 L. Appelez `measure_intervals`. Vérifiez qu’un seul intervalle est produit, puis vérifiez son volume et son débit.

Pour vérifier votre travail, lancez ces commandes dans le dossier `etl_compteur`.

```bash
python pipeline.py
python -m pytest -q test_pipeline.py
```

**À rendre.** Les deux schémas annotés, les deux débits avec leur interprétation et les fichiers `pipeline.py` et `test_pipeline.py` complétés.

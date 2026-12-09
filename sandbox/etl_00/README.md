# Du compteur au débit moyen

**Départ.** Dans JupyterLab, ouvrez le dossier `etl_00`, puis le fichier `pipeline.py`. Le CSV `water_readings.csv`, dans `data`, contient des relevés datés en minutes et un index de compteur en litres cumulés.

1. **Lisez le pipeline.** Identifiez où le CSV est lu, où `measure_intervals` calcule les écarts et où `water_intervals` est créée. Dessinez l’ordre des étapes. Indiquez à quel moment le calcul aurait lieu dans un ELT.
2. **Calculez les débits.** À partir du CSV, relevez pour chaque intervalle la durée en minutes et la variation du compteur en litres. Dans `pipeline.py`, interrogez `water_intervals` pour afficher le débit global sur toute la période et la moyenne simple des débits par intervalle, en L/min. Expliquez le rôle des durées dans leur comparaison.
3. **Testez le compteur à l’arrêt.** Dans `test_pipeline.py`, ajoutez un cas avec deux relevés pris à des minutes différentes et le même index en litres. Appelez `measure_intervals` et vérifiez le volume et le débit de l’intervalle.

**À rendre.** Le schéma des étapes, les deux débits avec leur interprétation, la requête SQL et le nouveau test.

Depuis un terminal dans le dossier `etl_00`, lancez les commandes suivantes.

```bash
python pipeline.py
python -m pytest -q test_pipeline.py
```

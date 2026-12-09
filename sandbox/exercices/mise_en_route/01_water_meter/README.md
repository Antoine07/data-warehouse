# Du compteur au débit moyen

**Départ.** Ouvrez `exercices/mise_en_route/01_water_meter/pipeline.py` dans JupyterLab. Le fichier `data/water_readings.csv` contient des relevés datés en minutes et un index de compteur en litres cumulés.

1. **Lisez le pipeline.** Identifiez où le CSV est lu, où `measure_intervals` calcule les écarts et où `water_intervals` est créée. Dessinez l’ordre des étapes. Indiquez à quel moment le calcul aurait lieu dans un ELT.
2. **Calculez les débits.** À partir du CSV, relevez pour chaque intervalle la durée en minutes et la variation du compteur en litres. Dans `pipeline.py`, interrogez `water_intervals` pour afficher le débit global sur toute la période et la moyenne simple des débits par intervalle, en L/min. Expliquez le rôle des durées dans leur comparaison.
3. **Testez le compteur à l’arrêt.** Dans `test_pipeline.py`, ajoutez un cas avec deux relevés pris à des minutes différentes et le même index en litres. Appelez `measure_intervals` et vérifiez le volume et le débit de l’intervalle.

**À rendre.** Le schéma des étapes, les deux débits avec leur interprétation, la requête SQL et le nouveau test.

Depuis le terminal de JupyterLab, lancez les commandes suivantes.

```bash
cd /atelier/exercices/mise_en_route/01_water_meter
python pipeline.py
python -m pytest -q
```

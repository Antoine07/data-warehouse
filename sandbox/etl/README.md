# Lancer le corrigé ETL

Dans JupyterLab, ouvrez un terminal dans le dossier `etl_00`. Depuis la racine de l’atelier, la commande `cd etl_00` ouvre ce dossier.

```bash
python compteur.py
```

1. **Tester.** Le script lance les deux tests de `test_compteur.py`. Un échec arrête le script à cette étape.
2. **Extraire et transformer.** Après le succès des tests, pandas lit `water_readings.csv` dans `data` et calcule les intervalles entre relevés.
3. **Charger et afficher.** DuckDB charge les intervalles en mémoire, puis affiche le débit global et la moyenne des débits par intervalle.

## Lancer uniquement les tests

Depuis `etl_00`, exécutez cette commande.

```bash
python -m pytest -q test_compteur.py
```

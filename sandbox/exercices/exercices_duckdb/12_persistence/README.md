# Rouvrir une base DuckDB et vérifier une relance

Dans un test utilisant `tmp_path`, chargez le registre avec `open_database(tmp_path / "registre.duckdb")`, fourni dans `run_query.py`. Fermez la connexion puis rouvrez le fichier avec `duckdb.connect(..., read_only=True)`. Vérifiez les données de `registre` et le type de la colonne `cout`.

Rejouez le chargement avec le même chemin et vérifiez les deux passages. Vous devez retrouver quatre lignes, quatre identifiants distincts, une heure réelle absente et un coût total de 37,00 CHF. La colonne `cout` reste de type `DECIMAL(9,2)`.

Écrivez le test dans `test_persistence.py`, puis lancez `python -m pytest -q 12_persistence/test_persistence.py` depuis `/atelier/exercices/exercices_duckdb`.

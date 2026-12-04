```python
import duckdb

with duckdb.connect() as memoire:
    memoire.execute("CREATE TABLE exemple AS SELECT 1 AS valeur")

with duckdb.connect("persistance.duckdb") as fichier:
    fichier.execute("CREATE OR REPLACE TABLE exemple AS SELECT 1 AS valeur")

with duckdb.connect("persistance.duckdb", read_only=True) as fichier:
    fichier.sql("SELECT valeur FROM exemple").show()
```

Le résultat rouvert vaut **1**. La table en mémoire a la durée de vie de sa connexion.

# Exercice — Trouver les catégories sans article

Créez les deux tables de l’exemple dans une connexion DuckDB en mémoire.

```python
from pathlib import Path
import duckdb

db = duckdb.connect()
sql = Path("/atelier/exercices/jointures_sql/01_categories_sans_article/donnees.sql")
db.execute(sql.read_text())
```

1. Joignez `posts AS p` à `categories AS c` avec `RIGHT JOIN`. Affichez le nom des catégories et le titre des articles associés.
2. Filtrez le résultat pour afficher uniquement les catégories sans article. Que vaut `p.id` sur ces lignes ?

Rendez la requête et le résultat.

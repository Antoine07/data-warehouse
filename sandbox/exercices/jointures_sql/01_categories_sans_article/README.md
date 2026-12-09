# Exercice — Trouver les catégories sans article

Dans JupyterLab, chargez le jeu de l’exercice dans une connexion DuckDB en mémoire. Le script crée `posts` et `categories`.

```python
from pathlib import Path
import duckdb

db = duckdb.connect()
sql = Path("/atelier/exercices/jointures_sql/01_categories_sans_article/donnees.sql")
db.execute(sql.read_text())
```

1. Joignez `posts AS p` à `categories AS c` avec `RIGHT JOIN`. Affichez le nom des catégories et le titre des articles associés.
2. Examinez `p.id`, puis utilisez-le pour isoler les catégories sans article. Affichez leur identifiant `c.id` et leur nom `c.nom`.

**À rendre.** Les deux requêtes, leurs résultats et une phrase qui explique la valeur de `p.id` quand aucun article ne correspond.

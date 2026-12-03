Le parcours pas à pas se trouve dans `sandbox/pratique/support_preparatoires/01_prepartoire.ipynb`. Une version exécutable est fournie dans la sandbox après la création de `sales_raw`.

```python
from pathlib import Path

correction = Path("/atelier/mise_en_route/09_sales_pareto/corrige/sales_clean.sql")
db.execute(correction.read_text())
```

On retrouve **40 ventes** et **4 rejets** pour **44 lignes brutes**. Les rejets concernent V02, V41, V42 et V43. V05 conserve un taux de zéro et `discount_missing = TRUE`.

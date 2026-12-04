Dans le notebook de l’exercice, exécutez le script de référence après avoir ouvert `shop.duckdb` et créé la vue `sales_raw`.

```python
from pathlib import Path

correction = Path("/atelier/corrections/duckdb/04_nettoyer_ventes/sales_clean.sql")
db.execute(correction.read_text())
```

Le notebook `nettoyer_ventes.ipynb` montre les mêmes étapes avec les tables intermédiaires.

On retrouve **40 ventes** et **4 rejets** pour **44 lignes brutes**. Les rejets concernent V02, V41, V42 et V43. V05 conserve un taux de zéro et `discount_missing = TRUE`.

# Exercice — Créer sales_clean et sales_rejected

Ouvrez `shop.duckdb` dans le même dossier que votre notebook et enregistrez le catalogue auprès de cette connexion. Exposez le CSV brut dans une vue temporaire pour contrôler ses valeurs avant de les convertir.

```python
db.close()
db = duckdb.connect("shop.duckdb")
db.register("products", products)
db.execute("""
    CREATE OR REPLACE TEMP VIEW sales_raw AS
    SELECT * FROM read_csv('/atelier/data/sales.csv', all_varchar = true)
""")
```

À partir de `sales_raw`, créez `sales_clean` pour les ventes retenues et `sales_rejected` pour les lignes écartées. Conservez les valeurs brutes et un motif dans `sales_rejected`.

1. Retenez un exemplaire de chaque ligne identique. Pour un `sale_id` avec plusieurs versions différentes, mettez ces lignes de côté pour examen.
2. Gardez les ventes dont les deux identifiants sont renseignés, la quantité entière strictement positive, le prix strictement positif et la remise comprise entre 0 et 1. Utilisez `TRY_CAST` pour repérer les valeurs illisibles.
3. Convertissez `price` en décimal sous le nom `unit_price`. Remplacez une remise vide par zéro et gardez un booléen `discount_missing` pour la repérer.

**À rendre.** Les deux tables dans `shop.duckdb`, les motifs de rejet et un décompte qui retrouve le volume brut.

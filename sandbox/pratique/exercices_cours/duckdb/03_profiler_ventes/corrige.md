```python
db.sql("""
    SELECT *
    FROM sales_raw
    WHERE sale_id IN (
        SELECT sale_id FROM sales_raw
        GROUP BY sale_id
        HAVING COUNT(*) > 1
    )
    ORDER BY sale_id
""").show()
```

**44 lignes, 43 identifiants.** V02 apparaît deux fois à l’identique. Deux lignes de même identifiant peuvent aussi présenter des valeurs différentes. Quels champs compareriez-vous avant de supprimer une ligne ? Le type détecté pour `price` est `VARCHAR`. Retrouvez la valeur qui empêche de lire cette colonne comme un nombre.

```python
db.sql("""
    SELECT *
    FROM sales_raw
    WHERE NULLIF(TRIM(sale_id), '') IS NULL
       OR NULLIF(TRIM(product_id), '') IS NULL
       OR NULLIF(TRIM(quantity), '') IS NULL
       OR NULLIF(TRIM(price), '') IS NULL
       OR NULLIF(TRIM(discount), '') IS NULL
    ORDER BY sale_id
""").show()
```

`TRIM` retire les espaces en bordure et `NULLIF` transforme la chaîne vide en `NULL`. Sur cet export, la requête trouve une cellule vide dans la colonne `discount` de **V05**.

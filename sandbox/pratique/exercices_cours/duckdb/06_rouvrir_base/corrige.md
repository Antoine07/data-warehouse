```python
import duckdb

with duckdb.connect("shop.duckdb", read_only=True) as shop:
    shop.sql("""
        SELECT SUM(quantity * unit_price * (1 - discount)) AS net_eur
        FROM sales_clean
        WHERE sale_id IN ('V01', 'V04')
    """).show()
```

V01 donne **180 €** et V04 **400 €**, soit **580 €**. `SELECT discount FROM sales_clean WHERE sale_id = 'V01'` retrouve **10 %**. Les tables préparées sont déjà dans le fichier.

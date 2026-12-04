```sql
SELECT s.sale_id, s.product_id
FROM sales_clean AS s
LEFT JOIN products AS p ON s.product_id = p.product_id
WHERE p.product_id IS NULL
ORDER BY s.sale_id;
```

La requête retourne **V07, P99**. La jointure interne retire cette ligne avant le diagnostic.

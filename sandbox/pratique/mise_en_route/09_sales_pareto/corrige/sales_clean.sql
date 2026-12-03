CREATE OR REPLACE TABLE sales_clean AS
WITH distinct_sales AS (
    SELECT DISTINCT sale_id, product_id, quantity, price, discount
    FROM sales_raw
), typed_sales AS (
    SELECT
        NULLIF(TRIM(sale_id), '') AS sale_id,
        NULLIF(TRIM(product_id), '') AS product_id,
        CASE WHEN regexp_full_match(TRIM(quantity), '-?[0-9]+')
             THEN TRY_CAST(quantity AS INTEGER) END AS quantity,
        TRY_CAST(price AS DECIMAL(9, 2)) AS unit_price,
        TRY_CAST(discount AS DECIMAL(9, 6)) AS discount_value,
        NULLIF(TRIM(discount), '') IS NULL AS discount_missing,
        COUNT(*) OVER (PARTITION BY TRIM(sale_id)) AS versions
    FROM distinct_sales
)
SELECT sale_id, product_id, quantity, unit_price,
       COALESCE(discount_value, 0) AS discount, discount_missing
FROM typed_sales
WHERE versions = 1
  AND sale_id IS NOT NULL AND product_id IS NOT NULL
  AND quantity > 0 AND unit_price > 0
  AND (discount_missing OR discount_value BETWEEN 0 AND 1);

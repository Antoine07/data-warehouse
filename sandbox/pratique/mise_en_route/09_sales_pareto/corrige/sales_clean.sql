BEGIN TRANSACTION;

CREATE OR REPLACE TEMP TABLE sales_checked AS
WITH copies AS (
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY sale_id, product_id, quantity, price, discount
    ) AS copy_number
    FROM sales_raw
), typed_sales AS (
    SELECT
        sale_id AS sale_id_raw,
        product_id AS product_id_raw,
        quantity AS quantity_raw,
        price AS price_raw,
        discount AS discount_raw,
        NULLIF(TRIM(sale_id), '') AS sale_id,
        NULLIF(TRIM(product_id), '') AS product_id,
        CASE WHEN regexp_full_match(TRIM(quantity), '-?[0-9]+')
             THEN TRY_CAST(quantity AS INTEGER) END AS quantity,
        TRY_CAST(price AS DECIMAL(9, 2)) AS unit_price,
        TRY_CAST(discount AS DECIMAL(9, 6)) AS discount_value,
        NULLIF(TRIM(discount), '') IS NULL AS discount_missing,
        copy_number,
        COUNT(*) FILTER (WHERE copy_number = 1) OVER (PARTITION BY TRIM(sale_id)) AS versions
    FROM copies
)
SELECT *, CASE
    WHEN copy_number > 1 THEN 'duplicate'
    WHEN sale_id IS NULL OR product_id IS NULL THEN 'missing_id'
    WHEN versions > 1 THEN 'conflicting_sale'
    WHEN quantity IS NULL OR quantity <= 0 THEN 'invalid_quantity'
    WHEN unit_price IS NULL OR unit_price <= 0 THEN 'invalid_price'
    WHEN NOT discount_missing AND (discount_value IS NULL OR discount_value NOT BETWEEN 0 AND 1)
        THEN 'invalid_discount'
END AS rejection_reason
FROM typed_sales;

CREATE OR REPLACE TABLE sales_clean AS
SELECT sale_id, product_id, quantity, unit_price,
       COALESCE(discount_value, 0) AS discount, discount_missing
FROM sales_checked
WHERE rejection_reason IS NULL;

CREATE OR REPLACE TABLE sales_rejected AS
SELECT sale_id_raw AS sale_id, product_id_raw AS product_id,
       quantity_raw AS quantity, price_raw AS price, discount_raw AS discount,
       rejection_reason
FROM sales_checked
WHERE rejection_reason IS NOT NULL;

DROP TABLE sales_checked;
COMMIT;

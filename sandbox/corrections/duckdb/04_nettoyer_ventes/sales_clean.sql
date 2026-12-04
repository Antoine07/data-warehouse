BEGIN TRANSACTION;

-- 1. Retirer les copies exactes tout en conservant les valeurs brutes.
CREATE OR REPLACE TEMP TABLE sales_unique AS
SELECT DISTINCT sale_id, product_id, quantity, price, discount
FROM sales_raw;

-- 2. Convertir les valeurs. La remise d’origine reste disponible pour l’audit.
CREATE OR REPLACE TEMP TABLE sales_typed AS
SELECT *,
       NULLIF(TRIM(sale_id), '') AS sale_id_clean,
       NULLIF(TRIM(product_id), '') AS product_id_clean,
       CASE WHEN regexp_full_match(TRIM(quantity), '-?[0-9]+')
            THEN TRY_CAST(quantity AS INTEGER)
       END AS units,
       TRY_CAST(price AS DECIMAL(9, 2)) AS unit_price,
       TRY_CAST(discount AS DECIMAL(9, 6)) AS discount_rate,
       NULLIF(TRIM(discount), '') IS NULL AS discount_missing
FROM sales_unique;

-- 3. Donner une cause au rejet. Le premier contrôle qui échoue est retenu.
CREATE OR REPLACE TEMP TABLE sales_checked AS
SELECT *,
       CASE
           WHEN sale_id_clean IS NULL OR product_id_clean IS NULL THEN 'missing_id'
           WHEN sale_id_clean IN (
               SELECT sale_id_clean
               FROM sales_typed
               GROUP BY sale_id_clean
               HAVING COUNT(*) > 1
           ) THEN 'conflicting_sale'
           WHEN units IS NULL OR units <= 0 THEN 'invalid_quantity'
           WHEN unit_price IS NULL OR unit_price <= 0 THEN 'invalid_price'
           WHEN NOT discount_missing AND (discount_rate IS NULL OR discount_rate NOT BETWEEN 0 AND 1)
               THEN 'invalid_discount'
       END AS rejection_reason
FROM sales_typed;

-- 4. Enregistrer les ventes retenues et les rejets dans la même transaction.
CREATE OR REPLACE TABLE sales_clean AS
SELECT sale_id_clean AS sale_id, product_id_clean AS product_id,
       units AS quantity, unit_price, COALESCE(discount_rate, 0) AS discount, discount_missing
FROM sales_checked
WHERE rejection_reason IS NULL;

CREATE OR REPLACE TABLE sales_rejected AS
WITH duplicates AS (
    SELECT sale_id, product_id, quantity, price, discount FROM sales_raw
    EXCEPT ALL
    SELECT sale_id, product_id, quantity, price, discount FROM sales_unique
)
SELECT sale_id, product_id, quantity, price, discount, rejection_reason
FROM sales_checked
WHERE rejection_reason IS NOT NULL
UNION ALL
SELECT sale_id, product_id, quantity, price, discount, 'duplicate'
FROM duplicates;

DROP TABLE sales_checked;
DROP TABLE sales_typed;
DROP TABLE sales_unique;

COMMIT;

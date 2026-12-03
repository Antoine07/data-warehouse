WITH montants AS (
    SELECT try_cast(replace(trim(cout_chf), ',', '.') AS DECIMAL(9,2)) AS cout
    FROM brut
)
SELECT count(cout) AS lisibles,
       count(*) FILTER (WHERE cout IS NULL) AS illisibles,
       count(*) FILTER (WHERE cout = 0) AS nuls_en_chf
FROM montants;

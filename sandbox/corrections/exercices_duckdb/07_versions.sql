WITH versions AS (
    SELECT upper(trim(livraison_id)) AS id, exporte_a::TIMESTAMPTZ AS export,
           livree_a::TIMESTAMPTZ AS remise
    FROM brut
    WHERE upper(trim(livraison_id)) IN ('L002', 'L011')
), dernieres AS (
    SELECT * FROM versions
    QUALIFY export = max(export) OVER (PARTITION BY id)
)
SELECT id, count(*) AS candidates,
       CASE WHEN count(*) = 1 THEN max(remise) AT TIME ZONE 'UTC' END AS remise_utc
FROM dernieres
GROUP BY id
ORDER BY id;

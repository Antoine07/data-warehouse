CREATE OR REPLACE TABLE staging.audit AS
SELECT v.*, t.distance_m,
       CASE
           WHEN version_issue IS NOT NULL THEN version_issue
           -- Ajoutez ici les règles du lot.
       END AS reason
FROM staging.versions v
LEFT JOIN raw.trips t ON t.livraison_id = v.delivery_id
LEFT JOIN raw.drivers d ON d.chauffeur_id = v.driver_id;

SELECT reason, count(*) AS n FROM staging.audit GROUP BY reason;

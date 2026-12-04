-- Le fichier utilise Z ou un décalage ±hh:mm en fin de chaîne.
CREATE OR REPLACE MACRO as_instant(value) AS
    CASE WHEN regexp_matches(value, '(Z|[+-][0-9]{2}:[0-9]{2})$')
         THEN try_cast(value AS TIMESTAMPTZ) END;

CREATE OR REPLACE TABLE staging.typed AS
SELECT source_line, upper(trim(livraison_id)) AS delivery_id,
       upper(trim(tournee_id)) AS route_id, upper(trim(vehicule_id)) AS vehicle_id,
       upper(trim(zone_id)) AS zone_id,
       chauffeur_id AS driver_id, statut AS status,
       promise_a AS promised_at, livree_a AS delivered_at,
       exporte_a AS exported_at, cout_chf AS cost_chf
FROM raw.deliveries;

SELECT * FROM staging.typed;

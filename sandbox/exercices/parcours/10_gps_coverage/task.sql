-- Quel coût cette requête inclut-elle à tort ?
SELECT route_id, sum(cost_chf) / (sum(distance_m) / 1000.0) AS chf_per_km
FROM warehouse.fact_delivery WHERE status = 'LIVREE' GROUP BY route_id;

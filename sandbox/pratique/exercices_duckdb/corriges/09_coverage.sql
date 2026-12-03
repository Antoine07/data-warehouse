SELECT r.tournee, count(*) AS effectuees, count(t.distance_m) AS mesurees,
       round(100.0 * count(t.distance_m) / count(*), 1) AS couverture_pct,
       avg(t.distance_m) AS moyenne_m
FROM registre AS r
LEFT JOIN traces AS t ON t.id = r.id
WHERE r.statut = 'LIVREE'
GROUP BY r.tournee
ORDER BY r.tournee;

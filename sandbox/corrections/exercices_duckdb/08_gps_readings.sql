SELECT r.id, t.distance_m
FROM registre AS r
LEFT JOIN traces AS t ON t.id = r.id
WHERE r.statut = 'LIVREE'
ORDER BY r.id;

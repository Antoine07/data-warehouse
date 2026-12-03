SELECT upper(trim(livraison_id)) AS id, count(*) AS occurrences
FROM brut
GROUP BY upper(trim(livraison_id))
HAVING count(*) > 1
ORDER BY id;

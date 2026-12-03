SELECT tournee,
       count(reelle <= promise) AS evaluables,
       count(*) FILTER (WHERE reelle <= promise) AS ponctuelles,
       sum(cout) AS total_chf
FROM registre
WHERE statut = 'LIVREE'
GROUP BY tournee
ORDER BY tournee;

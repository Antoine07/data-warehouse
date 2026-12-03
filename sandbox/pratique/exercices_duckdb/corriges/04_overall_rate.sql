SELECT round(100.0 * count(*) FILTER (WHERE reelle <= promise)
             / nullif(count(reelle <= promise), 0), 1) AS taux_pct
FROM registre
WHERE statut = 'LIVREE';

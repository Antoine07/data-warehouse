```sql
SELECT motif, count(*) AS lignes
FROM staging.rejets_livraisons GROUP BY motif ORDER BY motif;

SELECT ligne_source, motif FROM staging.rejets_livraisons
WHERE livraison_id = 'L011' ORDER BY ligne_source;

SELECT count(*) AS lignes, count(DISTINCT livraison_id) AS livraisons
FROM staging.livraisons_preparees;
```

Les lignes 13 et 14 de `L011` partagent le même horodatage d’export, avec deux coûts. Elles sont en `version_ambigue`. On retrouve **7 lignes pour 7 livraisons** et **8 rejets** à chaque passage. `L011` reste à vérifier auprès du dispatch avant intégration à un lot ultérieur.

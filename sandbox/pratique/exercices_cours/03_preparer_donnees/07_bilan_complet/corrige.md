```sql
SELECT tournee_id, count(*) AS effectuees,
       count(*) FILTER (WHERE ponctuelle) AS ponctuelles,
       count(distance_m) AS distances_connues,
       sum(distance_m) AS metres_observes,
       sum(cout_chf) AS cout_total_chf,
       sum(retard_minutes) AS retard_total_minutes
FROM staging.livraisons_preparees
WHERE statut = 'LIVREE'
GROUP BY tournee_id ORDER BY tournee_id;
```

**15** lignes brutes, **3** versions écartées ou ambiguës, **5** autres rejets et **7** livraisons préparées, dont une annulée.

| Tournée | Effectuées | À l’heure | Distances connues | Distance observée | Coût total | Retard cumulé |
| --- | --- | --- | --- | --- | --- | --- |
| T-A | 3 | 2 | 3 | 10,1 km | 38,50 CHF | 10 min |
| T-B | 2 | 1 | 1 | 8,9 km | 23,50 CHF | 15 min |
| T-C | 1 | 0 | 1 | 23,8 km | 18,00 CHF | 50 min |
| Total | 6 | 3 | 5 | 42,8 km | 80,00 CHF | 75 min |

La ponctualité vaut **50 %**, la couverture GPS **83,3 %** et le coût moyen **13,33 CHF**. Le retard moyen vaut **12,5 minutes** pour l’ensemble des six livraisons effectuées et **25 minutes** pour les trois livraisons en retard.

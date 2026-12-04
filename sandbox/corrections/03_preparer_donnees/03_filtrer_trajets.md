```sql
SELECT livraison_id, distance_m
FROM sources.trajets
WHERE distance_m < 0
ORDER BY livraison_id;
```

La requête retrouve **L010**, avec **−250 m**. La valeur d’origine reste disponible pour expliquer le rejet.

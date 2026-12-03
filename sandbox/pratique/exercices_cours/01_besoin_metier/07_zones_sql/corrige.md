```sql
SELECT zone_id, libelle FROM sources.zones ORDER BY zone_id;

SELECT zone_id, libelle FROM sources.zones WHERE libelle = 'Nyon';
```

La première requête donne `Z-GE-C`, `Z-GE-O` et `Z-VD`. La seconde donne uniquement `Z-VD`, Nyon.

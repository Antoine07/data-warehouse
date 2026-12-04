```sql
CREATE OR REPLACE TABLE raw.deliveries AS
SELECT row_number() OVER () + 1 AS source_line, *
FROM source_file;
```

Les **15** lignes sont toujours présentes. La numérotation commence à **2**. Le coût de L001 garde sa virgule et l’identifiant brut de la deuxième ligne garde ses espaces.

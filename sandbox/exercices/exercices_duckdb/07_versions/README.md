# Choisir la dernière version et signaler les égalités

Dans `query.sql`, étudiez seulement L002 et L011 dans `brut`. Normalisez les identifiants. Pour chaque identifiant, gardez **toutes** les lignes à la date d’export la plus récente. Renvoyez l’identifiant, le nombre de candidates et l’heure de remise de la candidate unique. Si deux candidates subsistent, renvoyez `NULL` pour la remise.

**Indice.** Comparez les instants en `TIMESTAMPTZ`. Pour le résultat, exprimez la remise en heure UTC dans un `TIMESTAMP` sans fuseau. L’export de L002 à 11 h locales retient une remise à 08 h 40 UTC. Pour L011, que masquerait un `LIMIT 1` ?

Depuis `/atelier/exercices/exercices_duckdb`, lancez `python run_query.py 07_versions/query.sql`.

# Joindre des traces sans perdre de livraison

Dans `query.sql`, partez des livraisons effectuées de `registre` et ajoutez leur mesure dans `traces`. Renvoyez l’identifiant et la distance en mètres. Faites un premier essai avec `INNER JOIN`, notez l’identifiant disparu, puis corrigez votre jointure.

**Contrôle.** Trois livraisons doivent rester visibles. Une mesure absente reste `NULL`.

Depuis `/atelier/exercices/exercices_duckdb`, lancez `python run_query.py 08_gps_readings/query.sql`.

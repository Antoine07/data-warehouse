# Retrouver les doublons masqués par le format des codes

Dans `query.sql`, interrogez `brut`. Regroupez d’abord par `livraison_id` tel quel. Recommencez en supprimant les espaces extérieurs et en uniformisant la casse. Gardez uniquement les identifiants présents plusieurs fois. Renvoyez l’identifiant normalisé et le nombre d’occurrences.

**Indice.** Utilisez `HAVING` pour filtrer un résultat de groupe. Quel doublon échappait au premier essai ?

Depuis `/atelier/exercices/exercices_duckdb`, lancez `python run_query.py 05_duplicates/query.sql`.

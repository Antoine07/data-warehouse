# Exercice — Profiler les ventes brutes

Reprenez `db` et la vue temporaire `sales_raw` créée dans la carte précédente. Les colonnes sont encore en texte.

1. Comparez le nombre de lignes au nombre d’identifiants de vente distincts. Expliquez l’écart éventuel.
2. Affichez toutes les lignes dont le `sale_id` apparaît plusieurs fois. Triez le résultat par `sale_id` pour examiner ensemble les occurrences d’un même identifiant.
3. Cherchez les lignes où `sale_id`, `product_id`, `quantity`, `price` ou `discount` est vide. Traitez les espaces seuls comme une valeur vide et indiquez le champ concerné.

**À rendre.** Les requêtes, les deux compteurs et les lignes repérées. Faites le diagnostic sur les valeurs brutes.

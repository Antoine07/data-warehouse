# Exercice — Afficher les ventes avec leur fiche produit

Dans la même connexion `db`, reliez `sales_clean` (alias `s`) et `products` (alias `p`) avec un `INNER JOIN` sur `product_id`.

Affichez `s.sale_id`, `s.product_id` et `p.product_name`. Triez par `s.sale_id` et gardez les six premières lignes avec `LIMIT`.

Rendez la requête et vérifiez le nom du produit associé à V04 dans le catalogue.

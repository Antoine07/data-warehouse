# Exercice — Compter les ventes avec et sans fiche produit

Reliez `sales_clean` à `products` avec un `LEFT JOIN` sur `product_id`.

1. Comptez toutes les ventes avec `COUNT(*)`.
2. Comptez les ventes avec une fiche en utilisant `COUNT(p.product_id)`, où `p` désigne le catalogue.
3. Déduisez combien de ventes sont sans fiche.

Rendez la requête et expliquez pourquoi les deux compteurs diffèrent.

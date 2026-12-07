# Exercice — Totaliser les quantités par catégorie

Reprenez le `LEFT JOIN` entre `sales_clean` et `products`. Donnez le libellé `Sans catégorie` aux ventes dont la catégorie est à `NULL` avec `COALESCE`.

Regroupez les ventes par catégorie et calculez le nombre d’articles vendus avec `SUM(quantity)`.

Rendez la requête et le résultat. Vérifiez que la somme des quantités par catégorie retrouve le total de `sales_clean`.

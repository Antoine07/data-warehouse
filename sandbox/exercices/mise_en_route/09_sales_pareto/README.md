# Exercice — Construire et interpréter un diagramme de Pareto

Reprenez `sales_clean` dans `shop.duckdb`. Avant de coder, calculez à la main les contributions de deux produits qui génèrent 60 € et 40 €.

Calculez ensuite le chiffre d’affaires et les contributions de chaque produit dans DuckDB. Tracez les montants en barres, le cumul en pourcentage sur le second axe et la ligne du seuil de 80 %.

**À rendre.** Les requêtes SQL, les deux graphiques et des réponses justifiées.

1. Quels produits faut-il prendre pour atteindre au moins 80 % du chiffre d’affaires ?
2. Pourquoi la somme des contributions vaut-elle 1 et comment le vérifier sur le lot ?
3. Tracez le même graphique par catégorie avec `/atelier/data/products.csv`. Regroupez les ventes sans fiche produit sous `Hors catalogue` et vérifiez que les deux totaux coïncident.

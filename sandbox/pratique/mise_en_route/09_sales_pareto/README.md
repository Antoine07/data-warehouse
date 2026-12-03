# Exercice — Construire et interpréter un diagramme de Pareto

Reprenez `sales_clean` dans `shop.duckdb`. Avant de coder, calculez à la main les contributions de deux produits qui génèrent 60 € et 40 €.

Calculez ensuite le chiffre d’affaires et les contributions de chaque produit dans DuckDB. Tracez les montants en barres, le cumul en pourcentage sur le second axe et la ligne du seuil de 80 %.

**À rendre.** La requête SQL, le graphique et des réponses justifiées.

1. Quels produits faut-il prendre pour atteindre au moins 80 % du chiffre d’affaires ?
2. Quel effet aurait une deuxième occurrence de V02 sur le montant, la part et le rang de P02 ?
3. Pourquoi la somme des contributions vaut-elle 1 et comment le vérifier sur le lot ?
4. Reprenez l’analyse par catégorie avec `/atelier/data/products.csv`. Rendez visible le montant des ventes sans fiche produit et vérifiez le total.

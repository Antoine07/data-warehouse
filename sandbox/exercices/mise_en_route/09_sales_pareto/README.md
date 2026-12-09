# Exercice — Construire et interpréter un diagramme de Pareto

**Départ.** Utilisez `sales_clean` dans `/atelier/duckdb/shop.duckdb` et le catalogue `/atelier/data/products.csv`. Sur un exemple à part, calculez à la main les contributions et le cumul de deux produits qui génèrent 60 € et 40 €.

1. **Préparez le tableau par produit.** À partir de toutes les ventes propres, calculez le chiffre d’affaires net pour chaque `product_id`, sa part du total et la part cumulée. Triez du plus grand chiffre d’affaires au plus petit. En cas d’égalité, utilisez le code produit pour stabiliser le classement.
2. **Tracez et interprétez.** Affichez les montants en euros en barres et le cumul en pourcentage sur le second axe. Tracez le seuil de 80 %. Relevez les produits du début du classement jusqu’au premier qui atteint ou dépasse le seuil, inclus. Vérifiez la somme des parts.
3. **Refaites l’analyse par catégorie.** Reliez les ventes au catalogue avec `product_id`, en conservant toutes les ventes. Affectez le libellé `Hors catalogue` aux ventes sans fiche. Reproduisez le tableau et le graphique en regroupant par catégorie. Comparez les chiffres d’affaires totaux des deux analyses.

**À rendre.** Les requêtes, les deux tableaux et graphiques, les produits retenus au seuil et les contrôles de cohérence.

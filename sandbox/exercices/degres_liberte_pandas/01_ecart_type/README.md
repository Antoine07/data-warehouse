# Exercice — Comparer les écarts-types par produit

Dans un notebook JupyterLab, créez un DataFrame avec les colonnes `produit` et `montant`, à raison d’une ligne par vente.

| Produit | Montants des ventes (€) |
| --- | --- |
| Souris | 12, 16, 20 |
| Écran | 120, 132 |
| Câble | 6 |

1. Regroupez les ventes par produit. Affichez l’effectif, la moyenne et les degrés de liberté de chaque groupe.
2. Affichez les écarts-types calculés avec `ddof=0` et `ddof=1` dans deux colonnes. Pour la Souris, expliquez l’écart entre les deux résultats à partir de leurs diviseurs.
3. Examinez le résultat avec `ddof=1` pour le Câble. Expliquez-le à partir de l’effectif du groupe.

**À rendre.** Le tableau par produit et les deux explications.

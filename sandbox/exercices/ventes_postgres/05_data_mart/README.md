# Exercice 05 — Construire le data mart des produits

Un **data mart** rassemble les données utiles à un métier ou à une équipe, souvent à partir d’un entrepôt de données. Ici, `mart_products` résume les données de `fact_sales` pour suivre les ventes par produit.

Complétez `data_mart.py` en regroupant les lignes de `atelier_ventes.fact_sales` par `product`. Calculez `revenue` en euros nets, `sales_count` en lignes de vente et `units` en unités vendues. Ajoutez le montant moyen par vente `average_sale` en euros.

Écrivez ces colonnes et le nom du produit dans `atelier_ventes.mart_products`, avec une ligne par produit. Relisez la table et vérifiez que les sommes de `sales_count` et de `revenue` retrouvent l’effectif et le total net de `fact_sales`. Ce data mart sert à l’exercice 06.

**À rendre.** Le script, le tableau issu de PostgreSQL et les deux contrôles.

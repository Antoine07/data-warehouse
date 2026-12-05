# Exercice 05 — Construire le data mart des produits

Un **data mart** rassemble les données utiles à un métier ou à une équipe, souvent à partir d’un entrepôt de données. Ici, `mart_products` résume les données de `fact_sales` pour suivre les ventes par produit.

Complétez `data_mart.py`. Regroupez les ventes par produit pour obtenir `revenue` (chiffre d’affaires net), `sales_count` (nombre de ventes) et `units` (nombre d’unités). Ajoutez le montant moyen par vente `average_sale`.

Créez `atelier_ventes.mart_products` avec une ligne par produit. Ce data mart sert à l’exercice 06.

**À rendre.** Le script et la table de synthèse par produit.

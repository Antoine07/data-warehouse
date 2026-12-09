# Exercice — Construire et interroger l’étoile des ventes

Le fichier `data/ventes_etoile.csv` contient six ventes préparées à partir du registre du TP. L’ETL a déjà calculé les montants nets et attribué les identifiants de date et de produit.

Dans une cellule JupyterLab, ouvrez la base de l’exercice.

```python
%run /atelier/exercices/schema_etoile/01_ventes/demarrer.py
```

Le script fournit la connexion `db`, la vue `sales_clean` et les trois tables vides avec leurs clés.

1. Observez les ventes. Indiquez ce que représentera une ligne de chaque table et quelles clés relieront les faits aux dimensions.
2. Chargez `dim_product` et `dim_date`, puis `fact_sales`. Utilisez `SELECT DISTINCT` pour retenir une ligne par produit et une ligne par date dans les dimensions. Vérifiez le nombre de ventes chargées.
3. Interrogez l’étoile. Calculez le chiffre d’affaires net par produit, puis par année et mois. Vérifiez que chaque regroupement retrouve le total du fichier préparé.

<details><summary>Indice sur le chargement SQL</summary>

`INSERT INTO … SELECT …` écrit les lignes d’une requête dans une table existante. Utilisez `YEAR(sale_date)`, `MONTH(sale_date)` et `DAY(sale_date)` pour préparer les colonnes de la dimension date.

</details>

**À rendre.** Les requêtes de chargement, les deux résultats agrégés et le contrôle du nombre de ventes et du total net.

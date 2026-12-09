# Exercice — Construire et interroger l’étoile des ventes

Une enseigne veut comparer son chiffre d’affaires net par produit, par période et par magasin. Vous allez charger l’étoile, puis produire un tableau pour chacun de ces axes.

**Départ.** Dans un notebook JupyterLab, exécutez cette cellule une fois au début de l’exercice.

```python
%run /atelier/exercices/schema_etoile/01_ventes/demarrer.py
```

Le script ouvre une base en mémoire avec la connexion `db` et crée les quatre tables vides. Il affiche les deux sources que vous interrogerez en SQL.

- `sales_clean` lit `data/ventes_etoile.csv`. Chaque ligne est une vente dont le montant `net_amount` a déjà été calculé.
- `stores_source` lit `data/magasins_etoile.csv`. Chaque ligne associe un `store_id` à un nom `store_name`.

1. **Vérifiez les sources.** Écrivez une requête qui affiche les codes magasin des ventes absents de `stores_source`. Indiquez ce que représente une ligne dans chacune des quatre tables à remplir.
2. **Chargez les dimensions.** Depuis `sales_clean`, insérez une ligne par produit dans `dim_product` avec son code et son nom, puis une ligne par date dans `dim_date` avec son code, sa date, son année, son mois et son jour. Depuis `stores_source`, chargez le code et le nom de chaque magasin dans `dim_store`.
3. **Chargez `fact_sales`.** Insérez une ligne par vente depuis `sales_clean`. Gardez `sale_id`, les trois clés étrangères, la quantité, le prix, le taux de remise et le montant net.
4. **Calculez les indicateurs.** Écrivez trois requêtes à partir de `fact_sales`, chacune avec la dimension concernée. Affichez le nom du produit et son chiffre d’affaires net, puis l’année et le mois avec leur chiffre d’affaires net, puis le nom du magasin et son chiffre d’affaires net. Appuyez-vous sur le dernier tableau pour identifier le magasin en tête.
5. **Contrôlez le chargement.** Comparez les nombres de lignes de `sales_clean` et de `fact_sales`. Additionnez les montants de chaque tableau agrégé et comparez chacun des trois totaux à la somme de `net_amount` dans la source.

<details><summary>Indice sur le chargement SQL</summary>

`INSERT INTO … SELECT …` insère des lignes dans une table existante. `DISTINCT` réduit les répétitions de produits ou de dates. Les fonctions `YEAR`, `MONTH` et `DAY` extraient les composantes d’une date. Relancer le script de départ recrée une base vide.

</details>

**À rendre.** Le notebook avec les contrôles des sources, les requêtes de chargement, les trois tableaux et les vérifications finales. Justifiez le classement du magasin à partir de son chiffre d’affaires.

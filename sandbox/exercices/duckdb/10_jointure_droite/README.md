# Exercice — Retrouver les produits sans vente dans un extrait

Quels produits du catalogue n’apparaissent dans aucune des ventes V01 à V06 ? Créez la vue de l’extrait dans votre connexion `db`.

```sql
CREATE OR REPLACE TEMP VIEW sales_sample AS
SELECT sale_id, product_id
FROM sales_clean
WHERE sale_id BETWEEN 'V01' AND 'V06';
```

Reliez `sales_sample AS s` à `products AS p` avec un `RIGHT JOIN` sur `product_id`. Le catalogue est à droite, donc toutes ses fiches sont conservées lors de la jointure.

Rendez une requête qui affiche le code et le nom des produits sans vente dans l’extrait. Quelle valeur prend `s.sale_id` pour ces produits ?

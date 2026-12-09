# Exercice — Créer sales_clean et sales_rejected

<figure class="course-diagram warehouse-flow sales-cleaning" aria-label="Les étapes du nettoyage des ventes et le chemin des copies retirées">
<div class="sales-cleaning-steps">
<div class="diagram-node sales-flow-step"><strong><code>sales_raw</code></strong><span>Vue des ventes brutes en texte</span></div>
<span class="sales-flow-arrow" aria-hidden="true">↓</span>
<div class="diagram-node sales-flow-step sales-dedup-step">
<strong><code>sales_unique</code></strong><span>Un exemplaire de chaque ligne</span>
<div class="sales-duplicates">Copies retirées vers <code>sales_rejected</code></div>
</div>
<span class="sales-flow-arrow" aria-hidden="true">↓</span>
<div class="diagram-node sales-flow-step"><strong><code>sales_typed</code></strong><span>Identifiants normalisés et valeurs converties</span></div>
<span class="sales-flow-arrow" aria-hidden="true">↓</span>
<div class="diagram-node sales-flow-step"><strong><code>sales_checked</code></strong><span>Règles métier et motif de rejet</span></div>
</div>
<div class="diagram-pipeline">
<div class="diagram-junction diagram-split" aria-hidden="true"></div>
<div class="diagram-branches">
<div class="diagram-node sales-clean-output"><strong><code>sales_clean</code></strong><span>Ventes retenues</span></div>
<div class="diagram-node sales-rejected-output"><strong><code>sales_rejected</code></strong><span>Lignes avec un motif et copies retirées</span></div>
</div>
</div>
<figcaption>Les deux tables finales sont écrites ensemble dans une transaction.</figcaption>
</figure>

**Départ.** Exécutez cette cellule dans JupyterLab pour ouvrir la base du TP, lire le catalogue et exposer le CSV brut. Utilisez ensuite cette connexion `db` pour le nettoyage, les jointures et le Pareto.

```python
import duckdb
import pandas as pd

db = duckdb.connect("/atelier/duckdb/shop.duckdb")
products = pd.read_csv("/atelier/data/products.csv")
db.register("products", products)
db.execute("""
    CREATE OR REPLACE TEMP VIEW sales_raw AS
    SELECT * FROM read_csv('/atelier/data/sales.csv', all_varchar = true)
""")
```

1. **Comptez et dédupliquez.** Relevez le nombre de lignes de `sales_raw`. Gardez un exemplaire de chaque ligne strictement identique et tracez les copies retirées. Si un `sale_id` a encore plusieurs versions après ce passage, mettez toutes ces versions de côté.
2. **Contrôlez les valeurs.** Vérifiez que `sale_id` et `product_id` sont renseignés après retrait des espaces de bord. La quantité doit être écrite comme un entier et être strictement positive. Le prix doit être strictement positif. Une remise renseignée doit être comprise entre 0 et 1, bornes incluses. Utilisez `TRY_CAST` pour repérer les valeurs illisibles. Contrôlez la forme de la quantité avant sa conversion en entier.
3. **Préparez les deux tables.** Dans `sales_clean`, gardez les identifiants, `quantity` en entier, `price` converti en décimal sous le nom `unit_price` et `discount` converti en décimal. Appliquez zéro aux remises vides et tracez ce remplacement dans `discount_missing`. Dans `sales_rejected`, gardez les colonnes brutes et un motif par ligne écartée, copies comprises.
4. **Enregistrez et contrôlez.** Créez les deux tables permanentes dans la même transaction avec `BEGIN` et `COMMIT`. Vérifiez que chaque `sale_id` retenu est unique et que la somme des deux effectifs retrouve le nombre de lignes de `sales_raw`.

**À rendre.** Les requêtes de préparation et de contrôle ainsi que les deux tables du fichier DuckDB.

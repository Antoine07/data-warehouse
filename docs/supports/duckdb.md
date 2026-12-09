---
marp: true
html: true
---

# Combien de ventes dans cet export ?

Une boutique reçoit deux fichiers chaque matin. Dans `sales.csv`, chaque ligne décrit une vente exportée. Dans `products.csv`, chaque ligne décrit un produit du catalogue.

| Extrait de sales.csv | Produit | Quantité | Prix unitaire | Remise |
| --- | --- | ---: | ---: | ---: |
| V01 | P01 | 2 | 100 € | 10 % |
| V02 | P02 | 3 | 50 € | 0 % |
| V02 | P02 | 3 | 50 € | 0 % |

---

## Quelle place pour DuckDB dans l’entrepôt ?

La boutique enregistre ses ventes en continu. Chaque matin, l’analyste veut retrouver le détail de la veille et refaire ses calculs sans solliciter les caisses.

<figure class="course-diagram warehouse-flow" aria-label="Les ventes de PostgreSQL et les fichiers CSV convergent vers Python et pandas. Les données préparées sont chargées dans DuckDB, qui alimente les analyses SQL, les indicateurs et les rapports.">
<div class="diagram-pipeline">
<div class="diagram-branches">
<div class="diagram-node"><strong>PostgreSQL</strong><span>Ventes en caisse · OLTP</span></div>
<div class="diagram-node"><strong>Fichiers CSV</strong><span>Catalogue et exports</span></div>
</div>
<div class="diagram-junction" aria-hidden="true"></div>
</div>
<div class="diagram-node diagram-center"><strong>Python et pandas</strong><span>Extraire, nettoyer, vérifier</span></div>
<div class="warehouse-load"><span aria-hidden="true">↓</span> Charger</div>
<div class="diagram-node diagram-center warehouse-store"><strong>DuckDB · entrepôt local</strong><span>shop.duckdb · une ligne par vente retenue</span></div>
<div class="diagram-problem">
<div class="diagram-junction diagram-split" aria-hidden="true"></div>
<div class="diagram-branches">
<div class="diagram-node"><strong>Analyse SQL</strong><span>Retrouver V01</span></div>
<div class="diagram-node"><strong>Indicateurs</strong><span>Chiffre d’affaires net</span></div>
<div class="diagram-node"><strong>Rapports</strong><span>Ventes par catégorie</span></div>
</div>
</div>
</figure>

**Un entrepôt de données** organise les données de plusieurs sources et leur historique pour l’analyse. **DuckDB** est le système de gestion de base de données (SGBD) choisi ici pour stocker et interroger ces tables. PostgreSQL peut aussi héberger un entrepôt.

---

## Exercice — Compter chaque vente une fois

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/01_granularite/README.md)

---

## Où s’exécute DuckDB ?

**DuckDB est un moteur SQL analytique embarqué.** Dans le notebook, Python lance le moteur dans son propre processus. Vous pouvez lire directement un export et l’interroger, même si la boutique vous a transmis uniquement des fichiers.

<figure class="course-diagram prep-flow" aria-label="Les fichiers sont lus par le moteur DuckDB intégré à Python, puis le résultat apparaît dans le notebook.">
<div class="prep-files"><code>sales.csv</code><code>products.csv</code></div>
<span aria-hidden="true">→</span>
<div class="prep-host"><strong>Processus Python</strong><span>DuckDB · exécute le SQL</span></div>
<span aria-hidden="true">→</span>
<div class="prep-output"><strong>Résultat</strong><small>Tableau dans JupyterLab</small></div>
</figure>

**Pourquoi est-il léger à installer ?** Dans cette configuration, DuckDB fonctionne sans serveur supplémentaire. pandas est une bibliothèque Python qui manipule des tableaux en mémoire. DuckDB sait interroger ces tableaux, lire des fichiers et conserver des tables sur disque.

**À préparer.** Dans JupyterLab, créez un notebook Python sous `/atelier/duckdb/`. Exécutez les cellules du support dans l’ordre. Les données sont dans `/atelier/data/`.

`duckdb.connect(":memory:")` ouvre une base en mémoire. Un chemin de fichier passé à `connect()` ouvre une base sur disque. `db.close()` ferme la connexion.

[Comprendre le moteur DuckDB](https://duckdb.org/why_duckdb)

---

## Enregistrer une vente ou en analyser mille ?

| Besoin de la boutique | Usage dans cet exemple |
| --- | --- |
| Plusieurs caisses enregistrent des ventes simultanément. | PostgreSQL, serveur partagé pour les transactions (OLTP). |
| Une analyste compare les quantités vendues à partir des exports. | DuckDB, calcul analytique local (OLAP). |

**Pourquoi des colonnes ?** DuckDB organise ses tables en colonnes. Pour additionner les quantités de cet extrait, le moteur peut se limiter à la colonne centrale et traiter ses valeurs par lots. Cette approche favorise les agrégations sur beaucoup de lignes. Le gain dépend du volume, du format et de la requête.

<figure class="course-diagram prep-columns" aria-label="Extrait de trois ventes. La colonne quantité contient 2, 3 et 4. La somme vaut 9.">
<div><strong>sale_id</strong><span>V01</span><span>V02</span><span>V04</span></div>
<div class="prep-selected"><strong>quantity</strong><span>2</span><span>3</span><span>4</span></div>
<div><strong>price</strong><span>100</span><span>50</span><span>100</span></div>
<figcaption>SUM(quantity) = 9 articles</figcaption>
</figure>

Le montant brut des trois ventes illustrées vaut **750 €**. Pour le calculer, on lit la quantité et le prix unitaire de chaque ligne.

Sur une connexion `db`, `db.execute("CREATE OR REPLACE TABLE demo AS SELECT 42 AS valeur")` crée une table à partir d’une requête. Affichez son contenu avec `db.sql("SELECT * FROM demo").show()`.

---

## Exercice — Comparer mémoire et fichier

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/02_mode_connexion/README.md)

---

## Une première requête dans Python

La vente **V01** porte sur deux claviers à 100 € avec une remise de 10 %. Prédisez le montant net avant d’exécuter la cellule.

```python
import duckdb

db = duckdb.connect()
db.sql("SELECT 2 * 100 * (1 - 0.10) AS net_eur").show()
```

- `connect()` ouvre une base en mémoire. Gardez la connexion `db` pour la suite.
- `sql()` prépare la requête. `AS` donne un nom à la colonne calculée.
- `show()` exécute la requête et affiche le résultat.

<details><summary>Lire le résultat et vérifier la remise</summary>

La colonne `net_eur` contient **180,00 €**. La remise de 10 % retire 20 € aux 200 € de départ. Que renvoie la requête si la remise passe à 100 % ?

</details>

---

## Quelles valeurs manquent dans l’export ?

Le fichier `sales.csv` contient les lignes de l’export. Quel écart attendez-vous entre le nombre de lignes et le nombre d’identifiants de vente ?

```python
db.sql("DESCRIBE SELECT * FROM read_csv('/atelier/data/sales.csv')").show()

db.execute("""
    CREATE OR REPLACE TEMP VIEW sales_raw AS
    SELECT * FROM read_csv('/atelier/data/sales.csv', all_varchar = true)
""")

db.sql("""
    SELECT COUNT(*) AS rows_read,
           COUNT(DISTINCT sale_id) AS sale_ids
    FROM sales_raw
""").show()
```

`DESCRIBE` affiche les noms et les types détectés. `COUNT(*)` compte toutes les lignes. `COUNT(DISTINCT sale_id)` compte les identifiants renseignés différents.

`TRIM` retire les espaces en bordure, puis `NULLIF(valeur, '')` transforme une chaîne vide en `NULL`. On peut alors repérer les champs vides avec `IS NULL`.

---

## Exercice — Profiler les ventes brutes

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/03_profiler_ventes/README.md)

---

## Passer de pandas à DuckDB et revenir

Quels produits appartiennent à la catégorie Maison ? Chargez le catalogue avec pandas, puis enregistrez le DataFrame auprès de DuckDB pour l’interroger en SQL.

<figure class="course-diagram prep-flow" aria-label="Le DataFrame products est filtré par DuckDB et le résultat devient le DataFrame home_items.">
<div class="prep-output"><strong>products</strong><small>12 produits · pandas</small></div>
<span aria-hidden="true">→</span>
<div class="prep-host"><strong>DuckDB</strong><span>WHERE category = 'Maison'</span></div>
<span aria-hidden="true">→</span>
<div class="prep-output"><strong>home_items</strong><small>2 produits · pandas</small></div>
</figure>

```python
import pandas as pd

products = pd.read_csv("/atelier/data/products.csv")
db.register("products", products)
home_items = db.sql("""
    SELECT product_id, product_name FROM products
    WHERE category = 'Maison'
    ORDER BY product_id
""").df()
display(home_items)
```

`.df()` renvoie un nouveau DataFrame avec **P05 · Lampe** et **P08 · Multiprise**. Combien de lignes contient encore `products` ? Vérifiez avec `len(products)`.

---

## Convertir les valeurs en gardant leur origine

La boutique applique une remise de zéro quand la case est vide. Affichez les ventes pour lesquelles le taux appliqué vaut zéro.

```python
db.sql("""
    SELECT sale_id,
           discount AS source_rate,
           COALESCE(TRY_CAST(discount AS DECIMAL(9, 6)), 0) AS applied_rate,
           NULLIF(TRIM(discount), '') IS NULL AS discount_missing
    FROM sales_raw
    WHERE discount_missing OR TRY_CAST(discount AS DECIMAL(9, 6)) = 0
    ORDER BY discount_missing DESC, sale_id
""").show()
```

Deux lignes du résultat permettent de comparer les cas.

| Vente | Taux dans le CSV | `applied_rate` | `discount_missing` | Montant net |
| --- | --- | --- | --- | --- |
| V04 | 0 | 0 | `FALSE` | 4 × 100 € = 400 € |
| V05 | Vide, donc `NULL` | 0 | `TRUE` | 2 × 80 € = 160 € |

Le filtre garde les remises vides et les zéros saisis. `COALESCE` applique zéro à une case vide. Le booléen `discount_missing` permet de retrouver son origine dans `sales_clean`. Dans le pipeline complet, contrôlez d’abord les remises renseignées. Une remise renseignée que `TRY_CAST` transforme en `NULL` doit recevoir un motif de rejet.

<details><summary>Vérifier les prix renseignés</summary>

Cherchez les prix renseignés que `TRY_CAST` ne parvient pas à convertir en nombre.

```python
db.sql("""
    WITH prix AS (
        SELECT sale_id, price AS price_raw,
               TRY_CAST(price AS DECIMAL(9, 2)) AS unit_price
        FROM sales_raw
    )
    SELECT sale_id, price_raw, unit_price
    FROM prix
    WHERE NULLIF(TRIM(price_raw), '') IS NOT NULL AND unit_price IS NULL
    ORDER BY sale_id
""").show()
```

Cette requête identifie les prix renseignés dont la conversion échoue. Le prix brut permet de documenter le rejet.

</details>

---

## Exercice — Créer sales_clean et sales_rejected

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/04_nettoyer_ventes/README.md)

---

## Regrouper les ventes par produit

Sur l’extrait V01 à V06, quels produits ont été vendus au moins deux fois ? Calculez la quantité totale et la quantité moyenne par vente à partir de `sales_clean`.

```python
db.sql("""
    SELECT product_id, SUM(quantity) AS units,
           AVG(quantity) AS mean_units
    FROM sales_clean
    WHERE sale_id IN ('V01', 'V02', 'V03', 'V04', 'V05', 'V06')
    GROUP BY product_id
    HAVING COUNT(*) >= 2
    ORDER BY product_id
""").show()
```

`WHERE` filtre les lignes avant le regroupement. `GROUP BY` crée un groupe par produit. `HAVING` garde les groupes qui contiennent au moins deux ventes.

<details><summary>Vérifier le groupe retenu</summary>

**P01** regroupe V01 et V04, soit **6 articles** et **3 par vente**. **P02** regroupe V02 et V06, soit **8 articles** et **4 par vente**. En comptant le doublon de V02, combien d’articles obtiendrait-on pour P02 ?

</details>

---

## Que devient un produit inconnu ?

Dans cet exemple de démonstration, une vente porte un code absent du catalogue. On place les ventes à gauche pour garder chaque vente, même quand aucun produit ne correspond.

```python
db.sql("""
    WITH ventes_demo(sale_id, product_id) AS (
        VALUES ('D01', 'A01'), ('D02', 'A99')
    ), catalogue_demo(product_id, product_name) AS (
        VALUES ('A01', 'Carnet')
    )
    SELECT s.sale_id, s.product_id, p.product_name
    FROM ventes_demo AS s
    LEFT JOIN catalogue_demo AS p ON s.product_id = p.product_id
    ORDER BY s.sale_id
""").show()
```

| Vente | Produit | Nom trouvé |
| --- | --- | --- |
| D01 | A01 | Carnet |
| D02 | A99 | `NULL` |

Une jointure interne garde uniquement les correspondances. Pour conserver tout le catalogue, placez-le à droite d’un `RIGHT JOIN` ou à gauche d’un `LEFT JOIN`.

---

## Exercice — Retrouver les ventes sans fiche produit

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/05_catalogue/README.md)

---

## Exercice — Afficher les ventes avec leur fiche produit

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/07_jointure_produits/README.md)

---

## Exercice — Compter les ventes avec et sans fiche produit

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/08_jointure_effectifs/README.md)

---

## Exercice — Totaliser les quantités par catégorie

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/09_jointure_categories/README.md)

---

## Exercice — Retrouver les produits sans vente dans un extrait

[Énoncé de l’exercice](../../sandbox/exercices/duckdb/10_jointure_droite/README.md)

---

## Mini-TP — Analyse de Pareto

La boutique veut savoir **quels produits contribuent le plus au chiffre d’affaires net**. Travaillez sur les ventes de `sales_clean` dans `shop.duckdb`.

| Quantité | Prix unitaire | Taux de remise | Montant net de la vente |
| --- | --- | --- | --- |
| <var>q</var><sub>i</sub> | <var>p</var><sub>i</sub> | <var>r</var><sub>i</sub> | <var>m</var><sub>i</sub> = <var>q</var><sub>i</sub> × <var>p</var><sub>i</sub> × (1 − <var>r</var><sub>i</sub>) |

Pour un produit <var>j</var>, **CAⱼ = ∑ᵢ mᵢ**, en sommant les ventes de ce seul produit. Sa contribution vaut **wⱼ = CAⱼ ÷ ∑ₖ CAₖ**. Le cumul additionne ces contributions dans l’ordre décroissant de chiffre d’affaires.

---

## Calculer et tracer les contributions

1. Dans une CTE `revenue`, calculez le chiffre d’affaires net par `product_id` à partir de `quantity`, `unit_price` et `discount`. Une remise manquante vaut zéro.
2. Utilisez `SUM(ca) OVER ()` pour obtenir le total général. Calculez la contribution relative et protégez la division lorsque ce total vaut zéro.
3. Calculez le cumul avec une fenêtre qui va de la première ligne à la ligne courante. Triez par chiffre d’affaires décroissant, puis par `product_id` pour départager les égalités. Utilisez le même ordre pour l’affichage.
4. Récupérez un DataFrame `df` avec les colonnes `product_id`, `ca`, `contribution` et `cumulative`.

<details><summary>Indice sur la fenêtre SQL</summary>

```sql
ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
```

Ce cadre s’applique après le tri de la fenêtre. La contribution et le cumul restent entre 0 et 1 dans cet atelier. Multipliez par 100 pour les afficher en pourcentage.

</details>

[Fonctions de fenêtrage DuckDB](https://duckdb.org/docs/stable/sql/functions/window_functions)

Avec Matplotlib, affichez le chiffre d’affaires par produit en **barres** sur l’axe de gauche. Superposez la **courbe des contributions cumulées en pourcentage** sur l’axe de droite. Tracez la ligne du seuil à **80 %**.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 5))
ax2 = ax.twinx()
```

---

## Exercice — Construire et interpréter un diagramme de Pareto

[Énoncé de l’exercice](../../sandbox/exercices/mise_en_route/09_sales_pareto/README.md)

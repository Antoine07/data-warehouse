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

<figure class="course-diagram warehouse-flow" aria-label="Les ventes de PostgreSQL et les fichiers CSV ou Parquet convergent vers Python et pandas. Les données préparées sont chargées dans DuckDB, qui alimente les analyses SQL, les indicateurs et les rapports.">
<div class="diagram-pipeline">
<div class="diagram-branches">
<div class="diagram-node"><strong>PostgreSQL</strong><span>Ventes en caisse · OLTP</span></div>
<div class="diagram-node"><strong>CSV et Parquet</strong><span>Catalogue et exports</span></div>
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

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/duckdb/01_granularite/README.md)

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

**À préparer.** Dans JupyterLab, créez un notebook Python et exécutez les cellules du support dans l’ordre. Le dossier `sandbox/data/` du dépôt est accessible dans le conteneur sous `/atelier/data/`.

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

---

## Exercice — Comparer mémoire et fichier

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/duckdb/02_mode_connexion/README.md)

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

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/duckdb/03_profiler_ventes/README.md)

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
    WITH remises AS (
        SELECT sale_id, discount AS source_rate,
               TRY_CAST(COALESCE(NULLIF(TRIM(discount), ''), '0')
                        AS DECIMAL(9, 6)) AS applied_rate,
               NULLIF(TRIM(discount), '') IS NULL AS discount_missing
        FROM sales_raw
    )
    SELECT sale_id, source_rate, applied_rate, discount_missing
    FROM remises
    WHERE applied_rate = 0
    ORDER BY discount_missing DESC, sale_id
""").show()
```

Deux lignes du résultat permettent de comparer les cas.

| Vente | Taux dans le CSV | `applied_rate` | `discount_missing` | Montant net |
| --- | --- | --- | --- | --- |
| V04 | 0 | 0 | `FALSE` | 4 × 100 € = 400 € |
| V05 | Vide, donc `NULL` | 0 | `TRUE` | 2 × 80 € = 160 € |

`COALESCE` applique le zéro prévu par la règle métier à la remise vide. Le booléen `discount_missing` garde la trace de cette décision dans `sales_clean`.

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

La requête retrouve **V43**. Son prix brut vaut `erreur` et la conversion donne `NULL`. Cette vente va dans `sales_rejected` pour vérification dans la source.

</details>

---

## Exercice — Créer sales_clean et sales_rejected

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/duckdb/04_nettoyer_ventes/README.md)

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

La vente V07 mentionne P99. L’équipe veut la repérer même si le catalogue ne contient aucune fiche correspondante. Réutilisez le DataFrame `products`.

```python
db.sql("""
    SELECT s.sale_id, s.product_id, p.product_name
    FROM sales_clean AS s
    LEFT JOIN products AS p ON s.product_id = p.product_id
    WHERE s.sale_id IN ('V04', 'V07')
    ORDER BY s.sale_id
""").show()
```

| Vente | Produit | Nom trouvé |
| --- | --- | --- |
| V04 | P01 | Clavier |
| V07 | P99 | NULL |

---

## Exercice — Retrouver les ventes sans fiche produit

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/duckdb/05_catalogue/README.md)

---

## Garder le résultat après la séance

La connexion `db` est ouverte sur `shop.duckdb`. Enregistrez le catalogue dans la même base que les ventes.

```python
db.execute("CREATE OR REPLACE TABLE catalog AS SELECT * FROM products")
db.sql("SELECT COUNT(*) FROM catalog").show()
```

**Contrôle.** La table `catalog` contient **12 lignes**. Elle est enregistrée dans `shop.duckdb` avec `sales_clean`.

---

## Retrouver une vente demain

Après redémarrage du noyau, rouvrez la base en lecture seule. La cellule suivante retrouve les lignes du catalogue déjà enregistrées.

```python
import duckdb

with duckdb.connect("shop.duckdb", read_only=True) as shop:
    shop.sql("SELECT * FROM catalog ORDER BY product_id").show()
```

---

## Exercice — Recalculer un montant après réouverture

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/duckdb/06_rouvrir_base/README.md)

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

[Énoncé de l’exercice](../../sandbox/pratique/mise_en_route/09_sales_pareto/README.md)

---

## QCM — Grain

Quel grain conserve `sales_clean` ?

- **A.** Une ligne par produit
- **B.** Une ligne par vente retenue
- **C.** Une ligne par catégorie

<details><summary>Réponse expliquée</summary>

**B.** Les ventes restent disponibles avant leur agrégation.

</details>

---

## QCM — Persistance

Quelle table peut être retrouvée après fermeture de la connexion ?

- **A.** Une table de `:memory:`
- **B.** Un DataFrame non sauvegardé
- **C.** Une table créée dans `shop.duckdb`

<details><summary>Réponse expliquée</summary>

**C.** Le fichier stocke les tables persistantes.

</details>

---

## QCM — Remises

Que signifie `discount_missing = TRUE` quand `discount = 0` ?

- **A.** La remise était absente dans l’export
- **B.** Le zéro était saisi dans l’export
- **C.** Le prix a échoué au contrôle

<details><summary>Réponse expliquée</summary>

**A.** Le taux appliqué est celui de la règle métier et le booléen conserve son origine.

</details>

---

## QCM — Jointure

Quelle jointure garde une vente qui n’a aucune fiche produit ?

- **A.** Une jointure interne
- **B.** Une jointure gauche depuis les ventes
- **C.** Une jointure croisée

<details><summary>Réponse expliquée</summary>

**B.** La vente de gauche reste visible avec des attributs de catalogue à NULL.

</details>

---

## QCM — Cumul

Quel ordre utiliser pour le diagramme de Pareto ?

- **A.** Par identifiant de vente
- **B.** Dans l’ordre du CSV
- **C.** Par chiffre d’affaires décroissant, puis par code produit en cas d’égalité

<details><summary>Réponse expliquée</summary>

**C.** Le cumul doit commencer par les produits qui contribuent le plus.

</details>

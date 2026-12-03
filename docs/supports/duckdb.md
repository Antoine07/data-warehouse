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

**À vous.** Si vous additionnez les montants de ces trois lignes, de combien risquez-vous de surévaluer les ventes ?

<details><summary>Vérifier le calcul</summary>

V02 apparaît deux fois à l’identique. Sa seconde occurrence ajoute **3 × 50 = 150 €**. Avant de calculer un total, il faut savoir ce que représente une ligne.

</details>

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

**Exercice 1.** Si l’on conserve seulement le chiffre d’affaires du jour, pourra-t-on encore vérifier la remise de V01 ? Quelle ligne faut-il garder ?

<details><summary>Où se fait la transformation en ETL et en ELT ?</summary>

Dans le schéma, pandas prépare les ventes avant leur chargement. C’est un **ETL**. En **ELT**, on charge d’abord les lignes brutes dans la base, puis on les transforme sur place en SQL. Dans les deux cas, conservez le détail utile avant d’agréger.

</details>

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

**Exercice 2.** On crée une table avec `duckdb.connect()` et une autre avec `duckdb.connect("shop.duckdb")`. Après fermeture des connexions et redémarrage du noyau, quelle table pourra-t-on rouvrir ?

<details><summary>Quand faut-il un accès partagé ?</summary>

Dans le mode embarqué de l’atelier, un seul processus à la fois ouvre le fichier DuckDB en écriture. Pour plusieurs applications qui modifient les mêmes données en parallèle, la boutique utilise son serveur PostgreSQL. [Accès concurrents dans DuckDB](https://duckdb.org/docs/1.5/connect/concurrency)

</details>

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

**À vous.** Quelles colonnes faudrait-il lire pour calculer le montant brut avant remise ?

<details><summary>Vérifier le calcul</summary>

Il faut multiplier la quantité par le prix de chaque ligne. Ici, 2 × 100 + 3 × 50 + 4 × 100 = **750 €**.

</details>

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

## Interroger le CSV directement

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

<details><summary>Repérer les identifiants répétés</summary>

```python
db.sql("""
    SELECT *
    FROM sales_raw
    WHERE sale_id IN (
        SELECT sale_id FROM sales_raw
        GROUP BY sale_id
        HAVING COUNT(*) > 1
    )
    ORDER BY sale_id
""").show()
```

**44 lignes, 43 identifiants.** V02 apparaît deux fois à l’identique. Deux lignes de même identifiant peuvent aussi présenter des valeurs différentes. Quels champs compareriez-vous avant de supprimer une ligne ? Le type détecté pour `price` est `VARCHAR`. Retrouvez la valeur qui empêche de lire cette colonne comme un nombre.

</details>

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

## Quelles valeurs manquent dans l’export ?

**À vous.** Affichez les lignes de `sales_raw` qui contiennent au moins un champ vide. Dans quelle colonne manque-t-il une valeur ?

<details><summary>Repérer les cellules vides en SQL</summary>

```python
db.sql("""
    SELECT *
    FROM sales_raw
    WHERE NULLIF(TRIM(sale_id), '') IS NULL
       OR NULLIF(TRIM(product_id), '') IS NULL
       OR NULLIF(TRIM(quantity), '') IS NULL
       OR NULLIF(TRIM(price), '') IS NULL
       OR NULLIF(TRIM(discount), '') IS NULL
    ORDER BY sale_id
""").show()
```

`TRIM` retire les espaces en bordure et `NULLIF` transforme la chaîne vide en `NULL`. Sur cet export, la requête trouve une cellule vide dans la colonne `discount` de **V05**.

</details>

<details><summary>Comparer une remise absente et un zéro saisi</summary>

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

</details>

<details><summary>Repérer un prix illisible</summary>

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

Ouvrez `shop.duckdb` dans le même dossier que votre notebook et enregistrez le catalogue auprès de cette connexion. Exposez le CSV brut dans une vue temporaire pour contrôler ses valeurs avant de les convertir.

```python
db.close()
db = duckdb.connect("shop.duckdb")
db.register("products", products)
db.execute("""
    CREATE OR REPLACE TEMP VIEW sales_raw AS
    SELECT * FROM read_csv('/atelier/data/sales.csv', all_varchar = true)
""")
```

À partir de `sales_raw`, créez `sales_clean` pour les ventes retenues et `sales_rejected` pour les lignes écartées. Conservez les valeurs brutes et un motif dans `sales_rejected`.

1. Retenez un exemplaire de chaque ligne identique. Pour un `sale_id` avec plusieurs versions différentes, mettez ces lignes de côté pour examen.
2. Gardez les ventes dont les deux identifiants sont renseignés, la quantité entière strictement positive, le prix strictement positif et la remise comprise entre 0 et 1. Utilisez `TRY_CAST` pour repérer les valeurs illisibles.
3. Convertissez `price` en décimal sous le nom `unit_price`. Remplacez une remise vide par zéro et gardez un booléen `discount_missing` pour la repérer.

**Contrôle.** Les **44 lignes** donnent **40 ventes** et **4 rejets**. Retrouvez dans `sales_rejected` l’exemplaire en trop de V02 et les lignes V41, V42 et V43. V05 figure dans les ventes avec une remise de zéro et l’indicateur de remise manquante.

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

**À vous.** Remplacez `LEFT JOIN` par `INNER JOIN`. Quelle ligne disparaît ? Pourquoi le contrôle des ventes inconnues doit-il précéder le calcul du chiffre d’affaires par catégorie ?

---

## Garder le résultat après la séance

La connexion `db` est ouverte sur `shop.duckdb`. Ajoutez le catalogue à la même base et exportez une copie au format Parquet.

```python
db.execute("CREATE OR REPLACE TABLE catalog AS SELECT * FROM products")
db.sql("SELECT * FROM catalog").write_parquet("catalog.parquet")

db.sql("SELECT COUNT(*) FROM read_parquet('catalog.parquet')").show()
```

**Contrôle.** Vous devez retrouver **12 lignes**. Le fichier `shop.duckdb` contient `sales_clean` et `catalog`. Le fichier `catalog.parquet` permet de transmettre les colonnes typées du catalogue à un autre outil.

**À vous.** Après avoir redémarré le noyau, comment retrouver ces douze lignes sans relire le CSV ?

<details><summary>Rouvrir la base</summary>

```python
import duckdb

with duckdb.connect("shop.duckdb", read_only=True) as shop:
    shop.sql("SELECT * FROM catalog ORDER BY product_id").show()
```

</details>

[API Python de DuckDB](https://duckdb.org/docs/stable/clients/python/overview) · [Lecture et écriture de Parquet](https://duckdb.org/docs/stable/data/parquet/overview)

---

## Retrouver une vente demain

**Exercice 3.** Prédisez le chiffre d’affaires net des ventes V01 et V04. V01 donne 180 € après remise. V04 contient quatre claviers à 100 € sans remise.

**Redémarrez le noyau**, puis exécutez cette seule cellule dans le même dossier.

```python
import duckdb

with duckdb.connect("shop.duckdb", read_only=True) as shop:
    shop.sql("""
        SELECT SUM(quantity * unit_price * (1 - discount)) AS net_eur
        FROM sales_clean
        WHERE sale_id IN ('V01', 'V04')
    """).show()
```

Retrouvez ensuite la remise de V01 avec une requête sur `sales_clean`. Quelle étape du schéma pourriez-vous éviter pour produire un deuxième rapport demain ?

---

## Mini-TP — Analyse de Pareto

La boutique veut savoir **quels produits contribuent le plus au chiffre d’affaires net**. Travaillez sur les ventes de `sales_clean` dans `shop.duckdb`.

| Quantité | Prix unitaire | Taux de remise | Montant net de la vente |
| --- | --- | --- | --- |
| <var>q</var><sub>i</sub> | <var>p</var><sub>i</sub> | <var>r</var><sub>i</sub> | <var>m</var><sub>i</sub> = <var>q</var><sub>i</sub> × <var>p</var><sub>i</sub> × (1 − <var>r</var><sub>i</sub>) |

Pour un produit <var>j</var>, **CAⱼ = ∑ᵢ mᵢ**, en sommant les ventes de ce seul produit. Sa contribution vaut **wⱼ = CAⱼ ÷ ∑ₖ CAₖ**. Le cumul additionne ces contributions dans l’ordre décroissant de chiffre d’affaires.

**À la main.** Calculez la contribution lorsque deux produits génèrent respectivement 60 € et 40 €. À partir de quel produit le cumul atteint-il 80 % ?

---

## Calculer les contributions avec DuckDB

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

---

## Tracer et interpréter le diagramme

Avec Matplotlib, affichez le chiffre d’affaires par produit en **barres** sur l’axe de gauche. Superposez la **courbe des contributions cumulées en pourcentage** sur l’axe de droite. Tracez la ligne du seuil à **80 %**.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 5))
ax2 = ax.twinx()
```

**À rendre.** Votre requête SQL, le graphique et une réponse argumentée à ces questions.

1. Quels produits faut-il prendre en partant du plus gros chiffre d’affaires pour atteindre au moins 80 % ? Incluez le produit qui fait franchir le seuil.
2. Quel effet a une deuxième occurrence de V02 sur le montant de P02, sa part et son classement ?
3. Pourquoi la somme des contributions vaut-elle 1 lorsque le total est positif ? Vérifiez-la en SQL ou en Python.
4. Comment obtenir le même tableau par catégorie ? Faites une jointure avec `/atelier/data/products.csv`, rendez visible le montant des ventes sans fiche produit et vérifiez que le total général est conservé.

[Deuxième axe vertical avec Matplotlib](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html)

---
marp: true
html: true
---

# Sept lignes, combien de ventes ?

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

<details><summary>Syllabus de la séance · 45 minutes</summary>

**Prérequis.** Savoir ouvrir un notebook, manipuler un DataFrame pandas et lire un SELECT.

**Objectif.** Expliquer le rôle de chaque outil dans un entrepôt, interroger un export avec DuckDB, justifier un comptage, contrôler une jointure et conserver le résultat.

**Déroulé.** 10 min pour identifier les usages et le grain des données, 12 min pour interroger les CSV et pandas, 15 min pour transformer, regrouper et joindre, 8 min pour sauvegarder et relire.

**Évaluation.** Dans les exercices SQL 3 à 7, remettre les requêtes et justifier les écarts entre nombre de lignes, ventes distinctes et ventes rattachées au catalogue.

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

**À préparer.** Dans JupyterLab, créez un notebook Python dans `mise_en_route/08_sales_pipeline/`, à côté des deux CSV. Exécutez les cellules du support dans l’ordre.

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
<div><strong>price</strong><span>100</span><span>50</span><span>25</span></div>
<figcaption>SUM(quantity) = 9 articles</figcaption>
</figure>

**À vous.** Quelles colonnes faudrait-il lire pour calculer le montant brut avant remise ?

<details><summary>Vérifier le calcul</summary>

Il faut multiplier la quantité par le prix de chaque ligne. Ici, 2 × 100 + 3 × 50 + 4 × 25 = **450 €**.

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
db.sql("DESCRIBE SELECT * FROM read_csv('sales.csv')").show()

db.sql("""
    SELECT COUNT(*) AS rows_read,
           COUNT(DISTINCT sale_id) AS sale_ids
    FROM read_csv('sales.csv')
""").show()
```

`DESCRIBE` affiche les noms et les types détectés. `COUNT(*)` compte toutes les lignes. `COUNT(DISTINCT sale_id)` compte les identifiants renseignés différents.

<details><summary>Comparer les deux compteurs</summary>

**7 lignes, 6 identifiants.** V02 apparaît deux fois. Dans un autre fichier, deux lignes de même identifiant pourraient contenir des valeurs différentes. Quels champs compareriez-vous avant de supprimer une ligne ?

</details>

---

## Passer de pandas à DuckDB et revenir

Quels produits appartiennent à la catégorie Maison ? Chargez le petit catalogue avec pandas. DuckDB peut utiliser le nom du DataFrame comme source SQL.

<figure class="course-diagram prep-flow" aria-label="Le DataFrame products est filtré par DuckDB et le résultat devient le DataFrame home_items.">
<div class="prep-output"><strong>products</strong><small>3 produits · pandas</small></div>
<span aria-hidden="true">→</span>
<div class="prep-host"><strong>DuckDB</strong><span>WHERE category = 'Maison'</span></div>
<span aria-hidden="true">→</span>
<div class="prep-output"><strong>home_items</strong><small>1 produit · pandas</small></div>
</figure>

```python
import pandas as pd

products = pd.read_csv("products.csv")
home_items = db.sql("""
    SELECT product_id, name FROM products
    WHERE category = 'Maison'
""").df()
display(home_items)
```

`.df()` renvoie un nouveau DataFrame avec **P03 · Lampe**. Combien de lignes contient encore `products` ? Vérifiez avec `len(products)`.

---

## Interpréter une remise absente

V05 porte sur deux articles à 50 €. La case de remise est vide. La boutique applique une remise de zéro dans ce cas et souhaite garder une trace des remises absentes.

```python
db.sql("""
    SELECT sale_id, CAST(price AS DECIMAL(9, 2)) AS unit_eur,
           COALESCE(discount, 0) AS rate,
           CASE WHEN discount IS NULL THEN 'missing'
                ELSE 'recorded' END AS status
    FROM read_csv('sales.csv')
    WHERE sale_id = 'V05'
""").show()
```

**Résultat.** V05 · 50,00 € · 0 · `missing`. `CAST` convertit le prix. `COALESCE` fournit le premier argument renseigné. `CASE` garde la provenance du taux.

<details><summary>Et si le prix contient le texte « erreur » ?</summary>

```python
db.sql("SELECT TRY_CAST('erreur' AS DECIMAL(9, 2)) AS price").show()
```

`TRY_CAST` renvoie `NULL` si cette conversion échoue. `CAST` lèverait une erreur. Un prix illisible doit-il rendre un produit gratuit ?

</details>

---

## Regrouper les ventes par produit

Le produit P02 apparaît sur plusieurs lignes. Combien d’articles ont été vendus si l’on retire les lignes identiques ? On suppose ici qu’une ligne complète décrit une vente.

```python
db.sql("""
    SELECT product_id, SUM(quantity) AS units,
           AVG(quantity) AS mean_units
    FROM (SELECT DISTINCT * FROM read_csv('sales.csv')) AS sales
    WHERE quantity > 0
    GROUP BY product_id
    HAVING COUNT(*) >= 2
""").show()
```

`WHERE` filtre les lignes avant le regroupement. `GROUP BY` crée un groupe par produit. `HAVING` garde les groupes qui contiennent au moins deux ventes.

<details><summary>Vérifier le groupe retenu</summary>

**P02** regroupe V02 et V05, soit 3 + 2 = **5 articles**, en moyenne **2,5 par vente**. Sans `DISTINCT`, combien d’articles compterait-on pour P02 ?

</details>

---

## Que devient un produit inconnu ?

La vente V06 mentionne P99. L’équipe veut la repérer même si le catalogue ne contient aucune fiche correspondante. Réutilisez le DataFrame `products`.

```python
db.sql("""
    SELECT s.sale_id, s.product_id, p.name
    FROM read_csv('sales.csv') AS s
    LEFT JOIN products AS p ON s.product_id = p.product_id
    WHERE s.sale_id IN ('V04', 'V06')
    ORDER BY s.sale_id
""").show()
```

| Vente | Produit | Nom trouvé |
| --- | --- | --- |
| V04 | P03 | Lampe |
| V06 | P99 | NULL |

**À vous.** Remplacez `LEFT JOIN` par `INNER JOIN`. Quelle ligne disparaît ? Pourquoi le contrôle des ventes inconnues doit-il précéder le calcul du chiffre d’affaires par catégorie ?

---

## Garder le résultat après la séance

La connexion `db` vit en mémoire. Pour retrouver le catalogue demain, créez une table dans une base sur disque et exportez une copie au format Parquet.

```python
with duckdb.connect("shop.duckdb") as shop:
    shop.execute("""
        CREATE OR REPLACE TABLE catalog AS SELECT * FROM products
    """)
    shop.sql("SELECT * FROM catalog").write_parquet("catalog.parquet")

db.sql("SELECT COUNT(*) FROM read_parquet('catalog.parquet')").show()
```

**Contrôle.** Vous devez retrouver **3 lignes**. Le fichier `shop.duckdb` contient la table. Le fichier `catalog.parquet` permet de transmettre ses colonnes typées à un autre outil.

**À vous.** Après avoir redémarré le noyau, comment retrouver ces trois lignes sans relire le CSV ?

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

**Exercice 3.** À partir des deux ventes V01 et V04, prédisez le chiffre d’affaires net. Que pourrez-vous encore vérifier si le noyau redémarre ?

```python
import duckdb
import pandas as pd

sales = pd.read_csv("sales.csv")
sample = sales[sales["sale_id"].isin(["V01", "V04"])].copy()
sample["net_eur"] = sample["quantity"] * sample["price"] * (1 - sample["discount"])

with duckdb.connect("shop.duckdb") as shop:
    shop.execute("CREATE OR REPLACE TABLE demo_sales AS SELECT * FROM sample")
```

**Redémarrez le noyau**, puis exécutez cette seule cellule dans le même dossier.

```python
import duckdb

with duckdb.connect("shop.duckdb", read_only=True) as shop:
    shop.sql("SELECT SUM(net_eur) FROM demo_sales").show()
```

Retrouvez ensuite la remise de V01 avec une requête sur `demo_sales`. Quelle étape du schéma pourriez-vous éviter pour produire un deuxième rapport demain ?

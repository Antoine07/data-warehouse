---
marp: true
html: true
---

# Des ventes préparées au schéma en étoile

Une enseigne veut comparer le chiffre d’affaires de ses produits et de ses magasins au fil des mois. L’ETL prépare les ventes et calcule les montants nets. Le schéma en étoile place ces ventes au centre et les relie aux tables qui décrivent les produits, les dates et les magasins.

- **Grain** — Il définit ce que représente une ligne. Ici, une ligne de `fact_sales` correspond à une vente d’un seul produit. La vente de trois souris occupe donc une ligne avec une quantité de trois.
- **Mesures** — La table de faits contient les valeurs à analyser. `COUNT(*)` compte les lignes de vente, `SUM(quantity)` compte les unités vendues et `SUM(net_amount)` calcule le chiffre d’affaires net.
- **Dimensions** — `dim_product` donne le nom du produit, `dim_date` décrit la date et `dim_store` donne le nom du magasin. Ces informations permettent de regrouper les mêmes ventes selon la question posée.

Les deux CSV se complètent. `ventes_etoile.csv` contient les ventes et le code du magasin sur chaque ligne. `magasins_etoile.csv` contient une ligne par magasin et donne le nom associé à chaque code. Ce second fichier alimente `dim_store`.

**Exemple de lecture.** La vente de démonstration `D001` porte sur trois souris à 25 € avec une remise de 20 %. Son montant net vaut **3 × 25 € × (1 − 0,20) = 60 €**.

| Vente | Code produit | Code date | Code magasin | Quantité | Montant net |
| --- | --- | --- | --- | ---: | ---: |
| D001 | P90 | 20260304 | M90 | 3 | 60 € |

---

## Lire le diagramme en étoile

<figure class="course-diagram prep-flow sales-star" aria-label="fact_sales relie chaque vente à une ligne de dim_product, de dim_date et de dim_store">
  <div class="prep-output diagram-focus">
    <strong><code>fact_sales</code></strong>
    <span><code>sale_id</code> (PK)</span>
    <span><code>product_id</code>, <code>date_id</code>, <code>store_id</code> (FK)</span>
    <span><code>quantity</code>, <code>price</code>, <code>discount</code>, <code>net_amount</code></span>
  </div>
  <span class="star-product-link" aria-hidden="true">←</span>
  <div class="prep-output star-product">
    <strong><code>dim_product</code></strong>
    <span><code>product_id</code> (PK)</span>
    <span><code>product</code></span>
  </div>
  <span class="star-date-link" aria-hidden="true">→</span>
  <div class="prep-output star-date">
    <strong><code>dim_date</code></strong>
    <span><code>date_id</code> (PK)</span>
    <span><code>sale_date</code>, <code>year</code>, <code>month</code>, <code>day</code></span>
  </div>
  <span class="star-store-link" aria-hidden="true">↓</span>
  <div class="prep-output star-store">
    <strong><code>dim_store</code></strong>
    <span><code>store_id</code> (PK)</span>
    <span><code>store_name</code></span>
  </div>
</figure>

La **clé primaire** (PK) `sale_id` identifie une ligne de `fact_sales`. Une **clé étrangère** (FK) référence la clé primaire d’une dimension. Suivons les trois références de la vente de démonstration `D001`.

1. Dans `dim_product`, `P90` désigne la **Souris**.
2. Dans `dim_date`, `20260304` désigne le **4 mars 2026**. `year` et `month` permettent de regrouper cette vente avec celles de **mars 2026**.
3. Dans `dim_store`, `M90` désigne **Gare**. Le référentiel fournit ce nom à toutes les ventes portant ce code.

Plusieurs ventes peuvent partager la même référence. Les clés primaires et étrangères garantissent qu’une jointure sur ces clés retrouve une seule description par vente. On charge les dimensions avant les faits pour que les références existent.

Les **60 €** de cette vente contribuent au total des souris, au total de mars 2026 et au total du magasin Gare selon l’axe choisi. En associant date et magasin, on peut comparer les magasins mois par mois. Un data mart comme `mart_products` peut enregistrer une synthèse par produit.

<details><summary>Voir une jointure entre un fait et une dimension</summary>

Sur une étoile chargée, cette requête ajoute le nom du produit à chaque vente. La clause `ON` compare les deux codes produit. `net_amount` vient de la table de faits.

```sql
SELECT f.sale_id, p.product, f.net_amount
FROM fact_sales AS f
JOIN dim_product AS p ON p.product_id = f.product_id;
```

</details>

---

## Préparer les sources et créer les tables

Dans une cellule SQL DuckDB, exécutez ces commandes pour charger les deux CSV comme vues et créer les tables vides du schéma en étoile. Le chemin `/atelier/data/` correspond au dossier de données du TP.

```sql
CREATE OR REPLACE VIEW sales_clean AS
SELECT * FROM read_csv_auto('/atelier/data/ventes_etoile.csv');

CREATE OR REPLACE VIEW stores_source AS
SELECT * FROM read_csv_auto('/atelier/data/magasins_etoile.csv');

CREATE TABLE dim_product (
    product_id VARCHAR PRIMARY KEY,
    product VARCHAR NOT NULL
);

CREATE TABLE dim_date (
    date_id INTEGER PRIMARY KEY,
    sale_date DATE NOT NULL,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    day INTEGER NOT NULL
);

CREATE TABLE dim_store (
    store_id VARCHAR PRIMARY KEY,
    store_name VARCHAR NOT NULL
);

CREATE TABLE fact_sales (
    sale_id VARCHAR PRIMARY KEY,
    product_id VARCHAR NOT NULL REFERENCES dim_product(product_id),
    date_id INTEGER NOT NULL REFERENCES dim_date(date_id),
    store_id VARCHAR NOT NULL REFERENCES dim_store(store_id),
    quantity INTEGER NOT NULL,
    price DECIMAL(12, 2) NOT NULL,
    discount DECIMAL(5, 4) NOT NULL,
    net_amount DECIMAL(14, 2) NOT NULL
);
```

Les vues donnent accès aux données sources sans les copier. Les tables commencent vides. Si vous devez recommencer après un chargement, recréez une base DuckDB en mémoire avant de relancer ces commandes.

---

## Exercice — Construire et interroger l’étoile

L’énoncé de l’exercice se trouve dans le fichier [`README`](../../sandbox/exercices/schema_etoile/01_ventes/README.md). Utilisez les vues et tables créées avec les commandes de la slide précédente.

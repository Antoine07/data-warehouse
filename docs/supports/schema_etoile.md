---
marp: true
html: true
---

# Des ventes préparées au schéma en étoile

Une boutique veut suivre son chiffre d’affaires net par produit et par mois. L’ETL prépare les ventes et calcule les montants nets. Le schéma en étoile organise ces données pour répondre aux deux questions.

- **Grain** — Une ligne de `fact_sales` représente une vente d’un seul produit. Une vente de trois claviers occupe une ligne avec une quantité de trois.
- **Faits** — Les lignes de vente portent les mesures. On additionne les quantités pour compter les unités vendues et les montants nets pour calculer le chiffre d’affaires.
- **Dimensions** — Une ligne de `dim_product` décrit un produit. Une ligne de `dim_date` décrit une date. Le produit et le mois donnent deux axes d’analyse des mêmes ventes.

Trois claviers à 50 € avec une remise de 10 % donnent un montant net de **3 × 50 × (1 − 0,10) = 135 €**. Cette vente contribue au chiffre d’affaires du clavier et à celui du mois de vente.

---

## Lire le diagramme en étoile

<figure class="course-diagram prep-flow sales-star" aria-label="fact_sales relie chaque vente à une ligne de dim_product et à une ligne de dim_date">
  <div class="prep-output">
    <strong><code>dim_product</code></strong>
    <span><code>product_id</code> (PK)</span>
    <span><code>product</code></span>
  </div>
  <span aria-hidden="true">←</span>
  <div class="prep-output diagram-focus">
    <strong><code>fact_sales</code></strong>
    <span><code>sale_id</code> (PK)</span>
    <span><code>product_id</code>, <code>date_id</code> (FK)</span>
    <span><code>quantity</code>, <code>price</code>, <code>discount</code>, <code>net_amount</code></span>
  </div>
  <span aria-hidden="true">→</span>
  <div class="prep-output">
    <strong><code>dim_date</code></strong>
    <span><code>date_id</code> (PK)</span>
    <span><code>sale_date</code>, <code>year</code>, <code>month</code>, <code>day</code></span>
  </div>
</figure>

La **clé primaire** (PK) identifie une ligne de façon unique. Chaque **clé étrangère** (FK) de la table de faits fait référence à une ligne de dimension. Un même produit ou une même date peut ainsi être associé à plusieurs ventes. Chargez les dimensions avant les faits pour que les références existent.

Pour calculer le chiffre d’affaires mensuel, joignez `fact_sales` à `dim_date` sur `date_id`, regroupez par année et mois, puis additionnez `net_amount`. Un data mart comme `mart_products` peut enregistrer une synthèse par produit.

---

## Exercice — Construire et interroger l’étoile

[Énoncé de l’exercice](../../sandbox/exercices/schema_etoile/01_ventes/README.md)

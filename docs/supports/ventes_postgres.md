---
marp: true
html: true
---

# Relier pandas à PostgreSQL

**pandas** prépare les données dans un DataFrame. **SQLAlchemy** fournit le moteur de connexion. **Psycopg** est le pilote qui communique avec PostgreSQL.

Dans un notebook JupyterLab, préparez un DataFrame de deux articles. Docker fournit l’adresse de connexion dans `DATABASE_URL`.

```python
from os import environ

import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine(environ["DATABASE_URL"])

articles = pd.DataFrame({
    "article": ["Stylo", "Cahier"],
    "stock": [12, 5],
})
display(articles)
```

---

## Écrire et relire une table

Dans une deuxième cellule du même notebook, créez le schéma `exemple`, écrivez les deux articles, puis relisez la table.

```python
with engine.begin() as connection:
    connection.execute(text("CREATE SCHEMA IF NOT EXISTS exemple"))
    articles.to_sql(
        "articles", connection,
        schema="exemple", index=False, if_exists="replace",
    )

loaded = pd.read_sql("SELECT * FROM exemple.articles", engine)
display(loaded)
```

`text()` convertit la chaîne SQL en instruction exécutable par SQLAlchemy. `connection.execute()` l’envoie à PostgreSQL.

`exemple.articles` désigne la table `articles` dans le schéma créé. Avec `index=False`, pandas écrit les colonnes `article` et `stock`. L’option `replace` permet de relancer la cellule en recréant la table.

<details><summary>Voir les six ventes</summary>

| Vente | Produit | Quantité | Prix unitaire (€) | Remise |
| --- | --- | ---: | ---: | ---: |
| V01 | Écran | 2 | 100 | 10 % |
| V02 | Clavier | 5 | 50 | 0 % |
| V03 | Écran | 3 | 100 | 20 % |
| V04 | Casque | 4 | 80 | Absente |
| V05 | Clavier | 2 | 50 | 15 % |
| V06 | Écran | 6 | 100 | 0 % |

</details>

<details><summary>Voir le parcours des ventes dans l’atelier</summary>

<figure class="course-diagram warehouse-flow" aria-labelledby="ventes-architecture-legende">
  <div class="diagram-node diagram-center"><strong>CSV des ventes</strong><span>Quantités, prix, remises</span></div>
  <div class="warehouse-load" aria-hidden="true"><span>↓</span></div>
  <div class="diagram-node diagram-center"><strong>pandas</strong><span>Repérer les remises et calculer le net</span></div>
  <div class="warehouse-load"><span aria-hidden="true">↓</span> Charger via SQLAlchemy et Psycopg</div>
  <div class="diagram-node diagram-center warehouse-store"><strong>PostgreSQL</strong><span>fact_sales · Une ligne par vente</span></div>
  <div class="warehouse-load"><span aria-hidden="true">↓</span> Agréger par produit avec pandas</div>
  <div class="diagram-pipeline">
    <div class="diagram-junction diagram-split" aria-hidden="true"></div>
    <div class="diagram-branches">
      <div class="diagram-node"><strong><code>mart_<wbr>products</code></strong><span>Chiffre d’affaires et panier moyen</span></div>
      <div class="diagram-node"><strong><code>mart_<wbr>variability</code></strong><span>Dispersion des montants par produit</span></div>
    </div>
  </div>
  <figcaption id="ventes-architecture-legende">La table de faits conserve une ligne par vente. Les data marts et les graphiques résument les ventes par produit.</figcaption>
</figure>

</details>

Le CSV `ventes_atelier_postgres.csv` se trouve dans `data`. Les scripts utilisent `DATABASE_URL` pour se connecter à PostgreSQL. Commencez par l’exercice 01, qui crée `atelier_ventes.fact_sales`.

Dans JupyterLab, ouvrez `exercices`, puis `ventes_postgres` et le dossier de votre exercice. Lancez le script depuis ce dossier. Pour afficher les graphiques, ouvrez un notebook dans le même dossier et utilisez `%run` suivi du nom du fichier, par exemple `%run pareto.py` à l’exercice 06.

---

## Exercice 01 — Nettoyer et charger les ventes

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/01_nettoyer/README.md)

---

## Calculer le prix moyen d’une unité

- **Moyenne des prix par ligne** · Σ <var>p</var><sub>i</sub> ÷ nombre de lignes.
- **Moyenne pondérée par les quantités** · Σ (<var>q</var><sub>i</sub> × <var>p</var><sub>i</sub>) ÷ Σ <var>q</var><sub>i</sub>.

Dans la moyenne pondérée, une vente de cinq unités compte cinq fois. Le numérateur est le montant brut des ventes et le dénominateur est le nombre total d’unités. Le résultat décrit le prix moyen d’une unité **avant remise**.

---

## Exercice 02 — Comparer deux prix moyens

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/02_moyennes/README.md)

---

## Mesurer le poids d’un produit

Additionnez les montants nets des lignes d’un même produit. Vous obtenez son chiffre d’affaires <var>CA</var><sub>j</sub>. Sa contribution <var>w</var><sub>j</sub> vaut <var>CA</var><sub>j</sub> ÷ <var>CA</var><sub>total</sub>.

Un produit à 600 € sur un total de 1 000 € contribue à hauteur de 60 %. Les contributions peuvent se lire sur un graphique en barres.

---

## Exercice 03 — Mesurer la contribution des produits

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/03_contributions/README.md)

<details><summary>Correction — graphique et lecture</summary>
<figure class="course-diagram sales-reference">
  <a href="../assets/ventes_postgres/contributions.png"><img src="../assets/ventes_postgres/contributions.png" alt="Contribution au chiffre d’affaires. Écran 60,90 %, Clavier 20,00 % et Casque 19,10 %." loading="lazy"></a>
  <figcaption>Le chiffre d’affaires total vaut 1 675 €. Les trois contributions totalisent 100 %, aux arrondis près.</figcaption>
</figure>
</details>

---

## Lire un Z-score

Le **Z-score** indique à combien d’**écarts-types** une vente se trouve de la moyenne. L’écart-type mesure la dispersion des montants autour de cette moyenne. Il s’exprime ici en euros.

Supposons une moyenne de **100 €** et un écart-type de **20 €**. Chaque pas de 20 € correspond à un écart-type.

| Montant de la vente | 60 € | 80 € | 100 € | 120 € | 140 € |
| --- | ---: | ---: | ---: | ---: | ---: |
| Z-score | −2 | −1 | 0 | +1 | +2 |

Un Z-score négatif situe la vente sous la moyenne. À zéro, le montant est égal à la moyenne. Un score positif situe la vente au-dessus.

[Revoir la variance et les degrés de liberté avec pandas](../degres_liberte_pandas.html)

---

## Calculer un Z-score et appliquer un seuil

Pour un montant <var>x</var>, soustrayez la moyenne <var>μ</var>, puis divisez par l’écart-type <var>σ</var>.

**<var>z</var> = (<var>x</var> − <var>μ</var>) ÷ <var>σ</var>**

Avec les mêmes repères, une vente à **150 €** donne **(150 − 100) ÷ 20 = 2,5**. Elle se situe 2,5 écarts-types au-dessus de la moyenne.

La règle **|<var>z</var>| > 2** signale un écart de plus de deux écarts-types de chaque côté de la moyenne. Ici, 150 € dépasse le seuil et 140 € l’atteint exactement. Comparez le score au seuil avant de l’arrondir.

Dans l’exercice, les six ventes forment le lot de référence. Utilisez `std(ddof=0)` pour calculer son écart-type de population, la racine carrée de sa variance. Si cet écart-type vaut zéro, le Z-score est indéfini.

---

## Exercice 04 — Repérer les ventes atypiques

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/04_zscore/README.md)

<details><summary>Correction — graphique et lecture</summary>
<figure class="course-diagram sales-reference">
  <a href="../assets/ventes_postgres/zscore.png"><img src="../assets/ventes_postgres/zscore.png" alt="Scores standardisés des six ventes avec les seuils −2 et 2. V06 atteint environ 1,9992." loading="lazy"></a>
  <figcaption>Au seuil strict de 2, aucune vente n’est signalée. Avec un seuil de 1,5, seule V06 est signalée.</figcaption>
</figure>
</details>

---

## Agréger les faits dans un data mart

<figure class="course-diagram prep-flow" aria-label="Des lignes de vente au bilan par produit">
  <div class="prep-output"><strong><code>fact_sales</code></strong><span>Une ligne par vente</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong>Regrouper par produit</strong><span>Sommer les montants et compter les ventes</span></div>
  <span aria-hidden="true">→</span>
  <div class="prep-output"><strong><code>mart_products</code></strong><span>Une ligne par produit</span></div>
</figure>

Le panier moyen par ligne de vente <var>PM</var><sub>j</sub> vaut <var>CA</var><sub>j</sub> ÷ <var>N</var><sub>j</sub>, où <var>N</var><sub>j</sub> compte les ventes du produit. Le nombre d’unités vendues est un autre indicateur, calculé en sommant les quantités.

---

## Exercice 05 — Construire le data mart des produits

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/05_data_mart/README.md)

---

## Lire une contribution cumulée

Classez les produits par chiffre d’affaires décroissant. Au rang <var>k</var>, la part cumulée <var>F</var><sub>k</sub> vaut Σ<sub>i ≤ k</sub> <var>CA</var><sub>i</sub> ÷ <var>CA</var><sub>total</sub>.

Sur un diagramme de Pareto, les barres représentent le chiffre d’affaires et la courbe représente la part cumulée. Pour atteindre 80 %, gardez tous les produits jusqu’au premier rang où le cumul atteint ou dépasse le seuil.

---

## Exercice 06 — Calculer le chiffre d’affaires cumulé

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/06_pareto/README.md)

<details><summary>Correction — graphique et lecture</summary>
<figure class="course-diagram sales-reference">
  <a href="../assets/ventes_postgres/pareto.png"><img src="../assets/ventes_postgres/pareto.png" alt="Diagramme de Pareto. Le cumul atteint 60,90 % après Écran, 80,90 % après Clavier et 100 % après Casque." loading="lazy"></a>
  <figcaption>Écran et Clavier suffisent pour atteindre le seuil de 80 %. Leur cumul est de 80,90 %.</figcaption>
</figure>
</details>

---

## Comparer la dispersion relative

Deux personnes reçoivent chacune une augmentation de **1 000 €**. Quel poids représente cette hausse dans chaque salaire de départ ?

| Salaire de départ | Calcul | Hausse relative |
| ---: | ---: | ---: |
| 15 000 € | 1 000 ÷ 15 000 | ≈ 6,67 % |
| 2 000 € | 1 000 ÷ 2 000 | 50 % |

Le salaire de départ donne l’échelle de référence de la hausse. Pour une série de ventes, on prend la moyenne <var>x̄</var> comme référence. Le **coefficient de variation** rapporte la dispersion absolue, mesurée par l’écart-type <var>s</var>, à cette moyenne.

**<var>CV</var> = <var>s</var> ÷ <var>x̄</var>**

---

## Pourquoi diviser par la moyenne ?

Les deux produits ont des montants moyens de vente très différents. Leurs écarts-types s’expriment tous deux en euros.

| Indicateur | Clavier | Ordinateur |
| --- | ---: | ---: |
| Montant moyen d’une vente | 50 € | 1 000 € |
| Écart-type | 10 € | 100 € |
| Coefficient de variation | 20 % | 10 % |

Les ventes de l’ordinateur ont une dispersion plus élevée en euros. Rapportées à leur montant moyen, les ventes du clavier sont plus dispersées.

L’écart-type et la moyenne ont la même unité. Leur rapport est **sans dimension**. Passer des euros aux centimes multiplie les deux nombres par 100 et conserve le coefficient.

**10 € ÷ 50 € = 1 000 centimes ÷ 5 000 centimes = 0,20 = 20 %**

Dans le data mart, ce rapport permet de comparer la variabilité des montants de vente entre produits. Pour chaque produit, utilisez l’écart-type échantillonnal `std(ddof=1)`. Dans l’exercice, le coefficient est défini lorsque le produit a au moins deux ventes et une moyenne strictement positive.

---

## Exercice 07 — Comparer les coefficients de variation

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/07_variabilite/README.md)

<details><summary>Correction — graphique et lecture</summary>
<figure class="course-diagram sales-reference">
  <a href="../assets/ventes_postgres/variabilite.png"><img src="../assets/ventes_postgres/variabilite.png" alt="Coefficients de variation. Clavier 69,66 %, Écran 66,81 % et Casque indéfini pour une seule vente." loading="lazy"></a>
  <figcaption>Clavier présente la plus grande dispersion relative parmi les produits évaluables. Casque a une seule vente et son coefficient est indéfini.</figcaption>
</figure>
</details>

[Faire le QCM sur le data mart](../qcm_ventes_postgres.html)

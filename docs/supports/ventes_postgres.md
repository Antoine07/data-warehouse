---
marp: true
html: true
---

# Préparer l’analyse des ventes

Dans JupyterLab, placez le terminal à la racine `/atelier`. pandas, SQLAlchemy, Psycopg et Matplotlib sont disponibles dans l’image du cours. Dans un notebook ouvert à cette racine, vérifiez la connexion.

```python
from os import environ
from sqlalchemy import create_engine, text

engine = create_engine(environ["DATABASE_URL"])

with engine.connect() as connection:
    print(connection.execute(text("SELECT current_database()")).scalar_one())
```

La connexion doit afficher `formation`. **SQLAlchemy** fournit l’interface utilisée par pandas. **Psycopg** est le pilote PostgreSQL.

Ouvrez les exercices dans l’ordre. Le premier charge les six lignes de `data/ventes_atelier_postgres.csv` dans le schéma `atelier_ventes`. Pour afficher les graphiques, lancez le fichier indiqué avec `%run` depuis un notebook.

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

---

## Du registre brut à la table de faits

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

Pour une vente, le **montant net** est <var>m</var><sub>i</sub> = <var>q</var><sub>i</sub> × <var>p</var><sub>i</sub> × (1 − <var>r</var><sub>i</sub>). Une remise de 20 % laisse 80 % du montant. Pour l’atelier, une remise absente vaut zéro et une colonne séparée garde la trace de cette absence.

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

<details><summary>Graphique de référence</summary>
<figure class="course-diagram sales-reference">
  <a href="../assets/ventes_postgres/contributions.png"><img src="../assets/ventes_postgres/contributions.png" alt="Contribution au chiffre d’affaires. Écran 60,90 %, Clavier 20,00 % et Casque 19,10 %." loading="lazy"></a>
  <figcaption>Le chiffre d’affaires total vaut 1 675 €. Les trois contributions totalisent 100 %, aux arrondis près.</figcaption>
</figure>
</details>

---

## Mesurer l’écart d’une vente à la moyenne

Calculez la moyenne <var>μ</var> des montants et leur variance · Σ (<var>x</var><sub>i</sub> − <var>μ</var>)² ÷ <var>n</var>. L’écart-type <var>σ</var> est la racine carrée de cette variance. On décrit ici les six ventes du lot avec `std(ddof=0)`.

Le **Z-score** <var>z</var><sub>i</sub> = (<var>x</var><sub>i</sub> − <var>μ</var>) ÷ <var>σ</var> exprime l’écart à la moyenne en unités d’écart-type. Il est indéfini quand <var>σ</var> vaut zéro.

On signale une vente si |<var>z</var><sub>i</sub>| > 2. Comparez au seuil avec le score complet et examinez les ventes signalées pour comprendre leur contexte.

---

## Exercice 04 — Repérer les ventes atypiques

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/04_zscore/README.md)

<details><summary>Graphique de référence</summary>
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

<details><summary>Graphique de référence</summary>
<figure class="course-diagram sales-reference">
  <a href="../assets/ventes_postgres/pareto.png"><img src="../assets/ventes_postgres/pareto.png" alt="Diagramme de Pareto. Le cumul atteint 60,90 % après Écran, 80,90 % après Clavier et 100 % après Casque." loading="lazy"></a>
  <figcaption>Écran et Clavier suffisent pour atteindre le seuil de 80 %. Leur cumul est de 80,90 %.</figcaption>
</figure>
</details>

---

## Comparer la dispersion relative

Le **coefficient de variation** rapporte l’écart-type <var>s</var> à la moyenne <var>x̄</var> · <var>CV</var> = <var>s</var> ÷ <var>x̄</var>. Il compare la dispersion de produits dont les ventes ont des montants moyens différents.

Pour chaque produit, pandas calcule ici l’écart-type échantillonnal avec `std(ddof=1)`. Il faut au moins deux ventes et une moyenne positive pour calculer le coefficient dans cet exercice.

---

## Exercice 07 — Comparer les coefficients de variation

[Énoncé de l’exercice](../../sandbox/exercices/ventes_postgres/07_variabilite/README.md)

<details><summary>Graphique de référence</summary>
<figure class="course-diagram sales-reference">
  <a href="../assets/ventes_postgres/variabilite.png"><img src="../assets/ventes_postgres/variabilite.png" alt="Coefficients de variation. Clavier 69,66 %, Écran 66,81 % et Casque indéfini pour une seule vente." loading="lazy"></a>
  <figcaption>Clavier présente la plus grande dispersion relative parmi les produits évaluables. Casque a une seule vente et son coefficient est indéfini.</figcaption>
</figure>
</details>

---

## QCM — Choisir une moyenne

Quel calcul donne le prix moyen d’une unité vendue avant remise ?

- **A.** La moyenne simple des prix par ligne
- **B.** La somme des produits quantité × prix divisée par le nombre total d’unités
- **C.** Le chiffre d’affaires net divisé par le nombre de ventes

<details><summary>Réponse expliquée</summary>

**B.** La quantité donne son poids à chaque prix et le dénominateur compte les unités vendues.

</details>

---

## QCM — Interpréter une seule observation

Comment lire le coefficient de variation du Casque ?

- **A.** Sa valeur est zéro
- **B.** Sa valeur vaut le montant de sa seule vente
- **C.** Il est indéfini avec l’écart-type échantillonnal

<details><summary>Réponse expliquée</summary>

**C.** L’écart-type échantillonnal demande au moins deux observations. pandas renvoie `NaN` et le chargement enregistre un `NULL` dans le data mart.

</details>

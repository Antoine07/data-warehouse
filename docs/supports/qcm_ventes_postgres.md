---
marp: true
html: true
---

## QCM — Pilote PostgreSQL

Quel outil transmet les requêtes Python au serveur PostgreSQL dans la pile du cours ?

- **A.** pandas.
- **B.** Psycopg.
- **C.** Matplotlib.

<details><summary>Réponse expliquée</summary>

**B.** Psycopg est le pilote PostgreSQL. Il prend en charge les échanges entre le programme Python et le serveur.

</details>

---

## QCM — Rôle de SQLAlchemy

Quel rôle joue un moteur créé avec `create_engine` ?

- **A.** Il calcule les indicateurs avant que la base reçoive les données.
- **B.** Il représente les résultats de la base sous forme de graphique.
- **C.** Il fournit une interface de connexion à la base en s’appuyant sur le pilote.

<details><summary>Réponse expliquée</summary>

**C.** SQLAlchemy gère l’accès à la base et s’appuie ici sur Psycopg pour communiquer avec PostgreSQL.

</details>

---

## QCM — Lire avec pandas

Que retourne `pd.read_sql` lorsqu’on lui passe une requête `SELECT` et une connexion utilisable ?

- **A.** Un moteur SQLAlchemy qui décrit la connexion.
- **B.** Un DataFrame qui contient les lignes du résultat.
- **C.** Le nombre de lignes qu’une instruction `INSERT` a ajoutées.

<details><summary>Réponse expliquée</summary>

**B.** `read_sql` exécute la lecture et place le résultat dans une structure tabulaire que pandas peut manipuler.

</details>

---

## QCM — Chargement vers PostgreSQL

Une fois un DataFrame préparé avec pandas, quelle méthode permet d’écrire ses lignes dans une table SQL ?

- **A.** `read_sql`
- **B.** `to_sql`
- **C.** `sort_values`

<details><summary>Réponse expliquée</summary>

**B.** `to_sql` écrit les données tabulaires via une connexion. `read_sql` sert à les lire.

</details>

---

## QCM — Montant net

On vend 3 unités à 20 € chacune avec une remise de 25 %. Quel est le montant net ?

- **A.** 15 €
- **B.** 60 €
- **C.** 45 €

<details><summary>Réponse expliquée</summary>

**C.** Le montant brut vaut 60 €. Après la remise, la vente conserve 75 % de ce montant, soit 45 €.

</details>

---

## QCM — Tracer une imputation

Une règle remplace une remise absente par zéro. Comment distingue-t-on ensuite un zéro saisi d’un zéro appliqué par cette règle ?

- **A.** On arrondit les taux à deux décimales avant le chargement.
- **B.** On identifie les remises appliquées en filtrant sur le taux zéro.
- **C.** On conserve un indicateur signalant que la remise était absente.

<details><summary>Réponse expliquée</summary>

**C.** Les deux cas ont le même taux appliqué. Un indicateur d’origine permet de les distinguer.

</details>

---

## QCM — Moyenne pondérée

Quelle formule donne le prix moyen d’une unité vendue avant remise ?

- **A.** Somme des quantités multipliées par leur prix unitaire, divisée par la quantité totale.
- **B.** Somme des prix unitaires, divisée par le nombre de ventes.
- **C.** Somme des montants nets, divisée par le nombre de ventes.

<details><summary>Réponse expliquée</summary>

**A.** Le poids de chaque prix est la quantité vendue à ce prix. Le calcul porte ainsi sur l’ensemble des unités.

</details>

---

## QCM — Part du chiffre d’affaires

Un produit génère 90 € sur un chiffre d’affaires total de 450 €. Quelle est sa contribution ?

- **A.** 25 %
- **B.** 80 %
- **C.** 20 %

<details><summary>Réponse expliquée</summary>

**C.** La contribution est la part du total attribuable au produit. On calcule 90 ÷ 450 = 0,20.

</details>

---

## QCM — Rôle d’un data mart

Pourquoi construire un data mart à partir d’une table de faits ?

- **A.** Pour préparer des données adaptées aux analyses d’un métier ou d’une équipe.
- **B.** Pour recueillir tous les fichiers sources dans leur format d’origine.
- **C.** Pour saisir les opérations courantes des utilisateurs.

<details><summary>Réponse expliquée</summary>

**A.** Un data mart cible des usages analytiques précis. Il peut, par exemple, exposer des indicateurs par produit à l’équipe commerciale.

</details>

---

## QCM — Grain après agrégation

Un data mart regroupe des lignes de vente par famille de produits et par mois. Que représente une ligne ?

- **A.** Une famille de produits pour un mois donné.
- **B.** Une vente individuelle appartenant à une famille.
- **C.** Un mois pour l’ensemble des familles.

<details><summary>Réponse expliquée</summary>

**A.** Les deux axes de regroupement définissent ensemble le grain du résultat.

</details>

---

## QCM — Montant moyen par vente

Une table contient une ligne par vente, avec le montant net et la quantité. Comment calculer le montant net moyen par vente ?

- **A.** Diviser la somme des montants nets par le nombre d’unités.
- **B.** Diviser la somme des montants nets par le nombre de lignes.
- **C.** Diviser la somme des quantités par le nombre de lignes.

<details><summary>Réponse expliquée</summary>

**B.** Le dénominateur compte les ventes puisque chaque ligne représente une vente.

</details>

---

## QCM — Écart-type

Que mesure l’écart-type d’une série de montants ?

- **A.** La dispersion des montants autour de leur moyenne, dans la même unité que les montants.
- **B.** La part du plus grand montant dans le total.
- **C.** La distance entre le montant minimum et le montant maximum.

<details><summary>Réponse expliquée</summary>

**A.** L’écart-type est la racine carrée de la variance. Pour des montants en euros, il s’exprime aussi en euros.

</details>

---

## QCM — Z-score

Un montant a un Z-score de `−2`. Comment lire ce résultat ?

- **A.** Le montant vaut deux unités de moins que la moyenne.
- **B.** Le montant est à deux écarts-types au-dessus de la moyenne.
- **C.** Le montant est à deux écarts-types sous la moyenne.

<details><summary>Réponse expliquée</summary>

**C.** Le signe indique le côté de la moyenne. La valeur absolue indique une distance mesurée en écarts-types.

</details>

---

## QCM — Trier avant le cumul

Pour tracer un Pareto par catégorie, dans quel ordre faut-il calculer le chiffre d’affaires cumulé ?

- **A.** Dans l’ordre alphabétique des catégories.
- **B.** Du chiffre d’affaires le plus élevé au plus faible.
- **C.** Du chiffre d’affaires le plus faible au plus élevé.

<details><summary>Réponse expliquée</summary>

**B.** Le classement décroissant place les plus fortes contributions en premier. `cumsum()` additionne ensuite les montants dans cet ordre.

</details>

---

## QCM — Franchir le seuil de Pareto

Les parts cumulées d’un classement décroissant sont 52 %, 77 %, 91 % et 100 %. Combien d’éléments faut-il garder pour atteindre au moins 80 % ?

- **A.** 2
- **B.** 3
- **C.** 4

<details><summary>Réponse expliquée</summary>

**B.** Le troisième rang est le premier où le cumul atteint ou dépasse 80 %.

</details>

---

## QCM — Dispersion relative

Pour deux groupes de montants dont les moyennes positives diffèrent, quel indicateur compare la dispersion relativement à ces moyennes ?

- **A.** Le coefficient de variation.
- **B.** La somme des montants.
- **C.** L’écart-type seul.

<details><summary>Réponse expliquée</summary>

**A.** Le coefficient de variation divise l’écart-type par la moyenne du groupe.

</details>

---

## QCM — Une seule observation

Un produit a une seule vente de montant positif. Quel résultat obtient-on pour son coefficient de variation avec l’écart-type échantillonnal ?

- **A.** Le coefficient vaut zéro.
- **B.** Le coefficient vaut un.
- **C.** Le coefficient est indéfini.

<details><summary>Réponse expliquée</summary>

**C.** Avec `ddof=1`, il faut au moins deux valeurs pour calculer l’écart-type. Pandas renvoie `NaN` pour une seule observation et le coefficient reste manquant.

</details>

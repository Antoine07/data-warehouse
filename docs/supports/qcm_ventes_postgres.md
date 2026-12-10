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

---

## QCM — Calculer une variance

Un lot complet contient deux ventes, à 16 € et 24 €. La variance du lot est la moyenne des carrés des écarts à la moyenne. Combien vaut-elle ?

- **A.** 0 €²
- **B.** 32 €²
- **C.** 16 €²

<details><summary>Réponse expliquée</summary>

**C.** La moyenne vaut 20 €. Les écarts sont −4 € et +4 €. Leurs carrés valent chacun 16 €², donc la moyenne des deux carrés vaut 16 €².

</details>

---

## QCM — Retrouver l’écart-type

La variance d’une série de montants vaut 81 €². Quel est son écart-type ?

- **A.** 9 €
- **B.** 81 €
- **C.** 9 €²

<details><summary>Réponse expliquée</summary>

**A.** L’écart-type est la racine carrée de la variance. On obtient 9 € et on retrouve l’unité des montants de départ.

</details>

---

## QCM — Normaliser des chiffres d’affaires

Deux magasins ont des chiffres d’affaires totaux différents et positifs. On veut comparer le poids de chaque catégorie dans chacun des deux magasins. Quelle référence utiliser pour calculer les parts ?

- **A.** Le chiffre d’affaires des deux magasins réunis.
- **B.** Le chiffre d’affaires total du magasin concerné.
- **C.** Le nombre de catégories du magasin.

<details><summary>Réponse expliquée</summary>

**B.** On divise le chiffre d’affaires de la catégorie par le total de son magasin. Chaque répartition est ainsi exprimée sur une base de 100 % et les deux profils peuvent être comparés.

</details>

---

## QCM — Centrer et réduire un montant

Une vente vaut 72 €. Dans son groupe, la moyenne vaut 60 € et l’écart-type 8 €. Quel est son Z-score ?

- **A.** 12
- **B.** 9
- **C.** 1,5

<details><summary>Réponse expliquée</summary>

**C.** Centrer donne un écart de 72 − 60 = 12 €. Réduire revient à diviser cet écart par 8 €, soit 1,5 écart-type au-dessus de la moyenne.

</details>

---

## QCM — Lire les axes d’un Pareto

Un Pareto présente le chiffre d’affaires net par produit. Que représentent ses barres et sa courbe ?

- **A.** Le chiffre d’affaires de chaque produit en barres et la part cumulée du total en courbe.
- **B.** La part cumulée en barres et le chiffre d’affaires de chaque produit en courbe.
- **C.** Le chiffre d’affaires cumulé en barres et la part de chaque produit en courbe.

<details><summary>Réponse expliquée</summary>

**A.** Les barres se lisent sur l’axe des montants, en euros. La courbe se lit sur l’axe des pourcentages cumulés et permet de repérer le rang où un seuil est atteint.

</details>

---

## QCM — Passer du cumul à une contribution

La courbe d’un Pareto atteint 46 % au premier produit et 72 % au deuxième. Quelle part du chiffre d’affaires total provient du deuxième produit seul ?

- **A.** 46 %
- **B.** 26 %
- **C.** 72 %

<details><summary>Réponse expliquée</summary>

**B.** La courbe gagne 26 points de pourcentage entre les deux premiers rangs. Le deuxième produit représente donc 26 % du chiffre d’affaires total.

</details>

---

## QCM — Comparer deux coefficients de variation

La série A a une moyenne de 60 € et un écart-type de 12 €. La série B a une moyenne de 200 € et un écart-type de 20 €. Quelle série a la dispersion relative la plus élevée ?

- **A.** La série B.
- **B.** Les deux séries ont la même dispersion relative.
- **C.** La série A.

<details><summary>Réponse expliquée</summary>

**C.** Le coefficient de variation vaut 12 ÷ 60 = 20 % pour A et 20 ÷ 200 = 10 % pour B. A présente la plus grande dispersion rapportée à sa moyenne.

</details>

---

## QCM — CV et unité de mesure

On exprime les mêmes montants en milliers d’euros. Que devient le coefficient de variation ?

- **A.** Il garde la même valeur.
- **B.** Il est divisé par 1 000.
- **C.** Il est multiplié par 1 000.

<details><summary>Réponse expliquée</summary>

**A.** La moyenne et l’écart-type sont tous deux divisés par 1 000. Leur rapport reste identique.

</details>

---

## QCM — Contrôler le passage au data mart

Le diagramme relie `fact_sales`, à une ligne par vente, à `mart_products`, à une ligne par produit. Sur le même périmètre de ventes, quel contrôle vérifie que le chiffre d’affaires total a été conservé ?

- **A.** Comparer le nombre de lignes des deux tables.
- **B.** Comparer le montant moyen par ligne des deux tables.
- **C.** Comparer la somme des montants nets des ventes à la somme des chiffres d’affaires par produit.

<details><summary>Réponse expliquée</summary>

**C.** Chaque vente contribue au chiffre d’affaires de son produit. La somme des totaux par produit doit retrouver le total de la table de faits.

</details>

---

## QCM — Préparer un Pareto à partir du data mart

Un data mart contient une ligne par produit. Quelles informations suffisent pour tracer un Pareto du chiffre d’affaires net par produit ?

- **A.** Le nom du produit et son nombre de ventes.
- **B.** Le nom du produit et son chiffre d’affaires net.
- **C.** Le nom du produit et son montant net moyen par vente.

<details><summary>Réponse expliquée</summary>

**B.** Les chiffres d’affaires par produit permettent de classer les produits, de calculer le total général et de construire la courbe des parts cumulées.

</details>

---

## QCM — Comparer deux courbes de Pareto

Deux magasins classent chacun douze produits par chiffre d’affaires décroissant. Au troisième rang, le cumul atteint 85 % dans le magasin A et 55 % dans le magasin B. Quelle conclusion peut-on tirer ?

- **A.** Les trois premiers produits représentent une plus grande part du chiffre d’affaires dans le magasin A.
- **B.** Le chiffre d’affaires total du magasin A est supérieur à celui du magasin B.
- **C.** Le troisième produit du magasin A représente à lui seul 85 % de son chiffre d’affaires.

<details><summary>Réponse expliquée</summary>

**A.** Chaque cumul est rapporté au chiffre d’affaires de son magasin. Il représente la part des trois premiers produits réunis.

</details>

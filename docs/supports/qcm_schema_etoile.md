---
marp: true
html: true
---

## QCM — Rôle du schéma en étoile

Pourquoi construire un schéma en étoile pour les ventes d’une boutique ?

- **A.** Pour modifier le prix au moment de la commande.
- **B.** Pour analyser les mêmes mesures selon plusieurs axes.
- **C.** Pour conserver tous les fichiers reçus dans leur format d’origine.

<details><summary>Réponse expliquée</summary>

**B.** Les dimensions permettent de regrouper les mêmes ventes par produit, par période ou selon un autre axe choisi.

</details>

---

## QCM — Grain d’un fait

Le grain d’une table de faits est une ligne par ligne de commande. Une ligne enregistre cinq unités d’un même article. Combien de lignes de faits cette ligne de commande produit-elle ?

- **A.** Une seule ligne avec une quantité de cinq.
- **B.** Cinq lignes, une par unité.
- **C.** Une ligne par mois de livraison.

<details><summary>Réponse expliquée</summary>

**A.** Le grain définit l’événement enregistré. La quantité renseigne le nombre d’unités de cette ligne.

</details>

---

## QCM — Reconnaître une mesure

Quelle donnée sert directement à calculer le chiffre d’affaires net ?

- **A.** Le libellé de l’article.
- **B.** L’identifiant de la date.
- **C.** Le montant net de la vente.

<details><summary>Réponse expliquée</summary>

**C.** Le chiffre d’affaires net est la somme des montants nets des ventes retenues.

</details>

---

## QCM — Rôle d’une dimension

À quoi sert une dimension produit dans une étoile de ventes ?

- **A.** À conserver une ligne par passage en caisse.
- **B.** À décrire chaque produit pour filtrer et regrouper les ventes.
- **C.** À recalculer la remise de chaque vente.

<details><summary>Réponse expliquée</summary>

**B.** La dimension porte les informations descriptives qui donnent un contexte aux mesures.

</details>

---

## QCM — Clé primaire

Quelle propriété doit respecter `product_id` dans une dimension où c’est la clé primaire ?

- **A.** Chaque identifiant peut apparaître une fois par vente.
- **B.** Chaque identifiant est remplacé au moment de la jointure.
- **C.** Chaque identifiant désigne une seule ligne.

<details><summary>Réponse expliquée</summary>

**C.** La clé primaire permet de retrouver une ligne de la dimension sans ambiguïté.

</details>

---

## QCM — Clé étrangère

Que représente `date_id` dans une ligne de faits ?

- **A.** Une référence à la date décrite dans la dimension.
- **B.** La valeur du chiffre d’affaires net de la ligne.
- **C.** Le numéro d’ordre de la vente dans le fichier brut.

<details><summary>Réponse expliquée</summary>

**A.** La clé étrangère permet de retrouver les attributs de la date, par exemple le mois et l’année.

</details>

---

## QCM — Une dimension pour plusieurs faits

Que se passe-t-il si trois ventes concernent le même produit ?

- **A.** Les trois ventes fusionnent en une ligne de faits.
- **B.** Trois lignes de faits peuvent référencer la même ligne de dimension.
- **C.** La dimension produit contient une ligne pour chacune des trois ventes.

<details><summary>Réponse expliquée</summary>

**B.** La relation est de type un-à-plusieurs entre le produit et les ventes qui le concernent.

</details>

---

## QCM — Préparer une dimension

Un registre répète le même couple `product_id` et `product` sur plusieurs ventes. Comment obtenir une ligne par produit dans la dimension ?

- **A.** Utiliser `SELECT DISTINCT` sur ces deux colonnes lorsque le libellé est cohérent pour chaque code.
- **B.** Regrouper les lignes par identifiant de vente.
- **C.** Compter toutes les occurrences avec `COUNT(*)`.

<details><summary>Réponse expliquée</summary>

**A.** `DISTINCT` garde une occurrence de chaque couple identique. Un code associé à deux libellés différents demande un contrôle supplémentaire.

</details>

---

## QCM — Jointure sur la dimension produit

Quelle condition relie une vente à la description de son produit ?

- **A.** `f.sale_id = p.product_id`
- **B.** `f.net_amount = p.product_id`
- **C.** `f.product_id = p.product_id`

<details><summary>Réponse expliquée</summary>

**C.** La jointure relie la clé étrangère du fait à la clé primaire de la dimension.

</details>

---

## QCM — Agréger les montants

Pour obtenir le chiffre d’affaires net par produit, quelle agrégation faut-il utiliser après la jointure ?

- **A.** `COUNT(net_amount)` par produit.
- **B.** `SUM(net_amount)` par produit.
- **C.** `AVG(net_amount)` par produit.

<details><summary>Réponse expliquée</summary>

**B.** La somme donne le chiffre d’affaires du groupe. La moyenne donne le montant moyen par vente et le compte donne le nombre de montants renseignés.

</details>

---

## QCM — Quantités ou ventes

Un produit apparaît sur deux lignes de faits avec des quantités de 3 et 5. Comment retrouve-t-on les 8 unités vendues ?

- **A.** En additionnant les quantités.
- **B.** En comptant les lignes de faits.
- **C.** En comptant les produits distincts.

<details><summary>Réponse expliquée</summary>

**A.** La mesure `quantity` indique combien d’unités chaque vente représente. Le nombre de lignes donne ici deux ventes.

</details>

---

## QCM — Périodes distinctes

Les ventes couvrent plusieurs années. Quelles colonnes permettent de calculer le chiffre d’affaires de chaque mois séparément ?

- **A.** `month` seule.
- **B.** `day` et `month`.
- **C.** `year` et `month`.

<details><summary>Réponse expliquée</summary>

**C.** Le couple année et mois permet de distinguer deux mois portant le même numéro dans des années différentes.

</details>

---

## QCM — Ordre de chargement

Dans une base vide, les clés étrangères sont actives. Quelles tables faut-il remplir en premier ?

- **A.** La table de faits.
- **B.** Les dimensions référencées par les faits.
- **C.** La synthèse du chiffre d’affaires par produit.

<details><summary>Réponse expliquée</summary>

**B.** Chaque fait fait référence à un produit et à une date qui doivent déjà exister.

</details>

---

## QCM — Contrôler une jointure

Le grain est une ligne par vente. Quel contrôle aide à repérer des ventes perdues ou multipliées après avoir joint les deux dimensions ?

- **A.** Comparer le nombre de lignes et le total net avant et après les jointures.
- **B.** Comparer le nombre de colonnes des deux résultats.
- **C.** Vérifier que les résultats sont triés sur les dates.

<details><summary>Réponse expliquée</summary>

**A.** Chaque vente doit retrouver une seule ligne dans chaque dimension. Le nombre de ventes et le total net doivent donc coïncider avant et après les jointures.

</details>

---

## QCM — Du fait au data mart

Un data mart regroupe le chiffre d’affaires annuel par produit. Quel est le grain de cette synthèse ?

- **A.** Une ligne par vente d’un produit.
- **B.** Une ligne par produit et par année.
- **C.** Une ligne par date de vente.

<details><summary>Réponse expliquée</summary>

**B.** La synthèse additionne les faits de chaque couple produit et année.

</details>

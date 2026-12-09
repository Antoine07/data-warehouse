---
marp: true
html: true
---

# À quoi sert un schéma en étoile ?

Le schéma en étoile organise les données pour faciliter les analyses et le calcul des indicateurs métier.

Imaginons une entreprise qui conserve **un million de ventes**. Elle veut calculer son chiffre d’affaires par produit, par mois ou par année, par ville et par catégorie de clients. À chaque analyse, elle utilise les mêmes ventes et change l’axe de regroupement.

| Base transactionnelle (OLTP) | Entrepôt analytique (OLAP) |
| --- | --- |
| Enregistrer une vente. | Analyser le chiffre d’affaires par période. |
| Modifier une fiche produit. | Comparer les ventes entre produits. |
| Enregistrer un client. | Étudier les ventes par catégorie de clients. |

**L’idée fondamentale est de séparer ce que l’on mesure des axes selon lesquels on le mesure.** La table de faits porte les montants des ventes. Les dimensions fournissent les axes d’analyse.

Les jointures relient les faits aux dimensions. `GROUP BY` permet ensuite de regrouper les lignes et `SUM`, `AVG` ou `COUNT` calculent les indicateurs.

---

## Faits, mesures et dimensions

Le **grain** indique ce que représente une ligne. Pour le transporteur, une ligne de `fait_livraison` représente une livraison retenue, identifiée par `livraison_id`.

`L001` et `L002` appartiennent à la tournée `T-A`. Elles occupent deux lignes avec leurs propres coûts et horaires. Si le dispatch envoie deux versions de `L002`, une seule est retenue dans le fait.

| Rôle | Élément du modèle | Utilité |
| --- | --- | --- |
| Table de faits | `fait_livraison` | Porter les mesures et les liens vers les dimensions |
| Mesure | `cout_chf`, `distance_m`, `retard_minutes` | Calculer des totaux ou des moyennes sur un périmètre explicite |
| Attribut du fait | `statut`, `ponctuelle`, `tournee_id` | Filtrer ou regrouper les événements |
| Dimension | Jour, zone, véhicule, chauffeur | Décrire les axes d’analyse par des attributs lisibles |

La ponctualité se recalcule avec un numérateur et un dénominateur après chaque regroupement. Pour combiner deux tournées de tailles différentes, additionner leurs nombres de livraisons à l’heure et leurs nombres de livraisons évaluables.

---

## Exercice — Fixer le grain du fait

[Énoncé de l’exercice](../../sandbox/exercices/02_modeliser/01_grain/README.md)

---

## Lire une étoile

<figure class="course-diagram diagram-star" aria-labelledby="etoile-legende">
  <div class="diagram-node diagram-focus star-fait"><strong><code>fait_livraison</code></strong><span>Une ligne par livraison</span></div>
  <div class="diagram-node star-jour"><strong><code>dim_jour</code></strong><span>Jour promis et jour livré</span></div>
  <div class="diagram-node star-chauffeur"><strong><code>dim_chauffeur</code></strong><span>Chauffeur et agence</span></div>
  <div class="diagram-node star-vehicule"><strong><code>dim_vehicule</code></strong><span>Véhicule et type</span></div>
  <div class="diagram-node star-zone"><strong><code>dim_zone</code></strong><span>Zone et coordonnées</span></div>
  <figcaption id="etoile-legende">Chaque liaison représente une clé étrangère du fait vers une dimension.</figcaption>
</figure>

Pour calculer le coût total par zone, reliez `fait_livraison` à `dim_zone`, regroupez les livraisons par zone et additionnez `cout_chf`. Avec `dim_jour`, vous pouvez calculer le même indicateur par période.

Une même zone peut être référencée par plusieurs livraisons. Les coordonnées sont un attribut de `dim_zone`.

La dimension jour joue deux rôles. `jour_promis` fixe la période de l’indicateur. `jour_livre` donne la date locale de la remise effective et reste vide pour une annulation.

---

## Relier les clés et traiter les absences

`vehicule_id` est la **clé métier** fournie par le dispatch, par exemple `V01`. `vehicule_sk` est une **clé technique** attribuée dans l’entrepôt. Le chargement cherchera la clé technique à partir du code métier. Le chauffeur et la zone suivent la même règle.

| Situation | Règle du modèle |
| --- | --- |
| `L004` est annulée | Conserver le statut et la date promise. Laisser le jour livré et la ponctualité à `NULL`. |
| `L006` a été livrée avec une trace manquante | Garder la livraison et laisser la distance à `NULL`. |
| Le code chauffeur est inconnu | Isoler la ligne à la préparation pour vérification du référentiel. |

---

## Exercice — Choisir où ranger les champs

[Énoncé de l’exercice](../../sandbox/exercices/02_modeliser/02_champs/README.md)

---

## Lire les contraintes PostgreSQL

```sql
CREATE TABLE exemple_livraison (
    livraison_id text PRIMARY KEY,
    vehicule_sk bigint NOT NULL REFERENCES entrepot.dim_vehicule,
    distance_m integer CHECK (distance_m >= 0)
);
```

`PRIMARY KEY` impose une valeur unique et renseignée. `REFERENCES` exige un véhicule présent dans la dimension. `CHECK` refuse une distance négative et la colonne accepte `NULL`.

Créez les dimensions avant le fait. Les clés étrangères du fait pourront ainsi référencer des tables déjà définies.

---

## Contrôler une ligne avant son chargement

Vérifiez la présence de l’identifiant de livraison, puis son unicité dans le fait. Vérifiez ensuite que la clé du véhicule désigne une ligne de la dimension.

La colonne `distance_m` accepte une mesure positive, zéro ou une valeur absente. La contrainte `CHECK` écarte une valeur négative.

---

## Exercice — Reconnaître la contrainte en cause

[Énoncé de l’exercice](../../sandbox/exercices/02_modeliser/03_contraintes/README.md)

---

## Définir la frontière du modèle

Le fait décrit les livraisons. Si l’on reçoit plus tard le coût total d’une tournée, on peut étudier un fait au grain **une ligne par tournée** ou une règle d’allocation explicite.

Copier un coût de tournée de 60 CHF sur trois livraisons ferait apparaître 180 CHF à l’agrégation. Le grain de la source et celui de la mesure doivent correspondre.

Les zones et les heures du modèle répondent aux premiers besoins. Étudier un itinéraire détaillé demandera en plus la séquence des arrêts et les distances entre arrêts.

---

## Erreurs fréquentes

- Dessiner la table avant de définir ce que représente une ligne.
- Confondre une tournée avec une livraison et répéter son coût.
- Joindre le fait sur un libellé de zone qui peut changer.
- Remplacer une distance inconnue par zéro.
- Confondre le jour promis et le jour effectivement livré.

---

## Exercice — Corriger un coût multiplié après une jointure

[Énoncé de l’exercice](../../sandbox/exercices/02_modeliser/04_cout_multiplie/README.md)

---

## Projet fil rouge — La cible de l’entrepôt

Le schéma part de la fiche métier. La livraison est le fait central. Les dates, véhicules, chauffeurs et zones rendent les indicateurs comparables.

**Livrables** — Le schéma en étoile, une liste des règles `NULL` et unicité, et la correspondance des champs de source vers les champs cibles.

**Validation** — Le modèle représente `L004` sans jour livré et `L006` sans distance. Il offre une place à chacune des mesures nécessaires au responsable d’exploitation. Une seule ligne du fait peut porter l’identifiant `L002`.

---

## Vérifier le modèle avant le chargement

- **Grain** — La nature d’une ligne.
- **Fait** — L’événement mesuré, associé à ses clés et à son statut.
- **Dimension** — Le contexte descriptif qui sert à filtrer et à regrouper.
- **Cas d’usage** — Dans la distribution, une étoile par ligne de commande permet aussi de comparer des mesures par dépôt, date et produit.

Le schéma en étoile fixe le grain et les relations. Les clés, types et règles de nullité donnent des critères pour détecter les anomalies avant le chargement.

<details><summary>Questions de révision</summary>

1. Quel grain a `fait_livraison` ?
2. Quelle différence entre `vehicule_id` et `vehicule_sk` ?
3. Pourquoi deux clés pointent-elles vers `dim_jour` ?
4. Pourquoi le fait garde-t-il une distance à `NULL` ?
5. Pourquoi additionner les effectifs avant de recalculer la ponctualité ?

</details>

---

## Exercice — Dessiner le modèle et vérifier son grain

[Énoncé de l’exercice](../../sandbox/exercices/02_modeliser/05_modele_livraisons/README.md)

---

## QCM — Intérêt du schéma en étoile

Que permet un schéma en étoile pour les analyses ?

- **A.** Créer une copie de chaque vente pour chaque rapport.
- **B.** Étudier les mêmes mesures selon plusieurs axes comme le mois, la ville et le produit.
- **C.** Partager les opérations de saisie entre plusieurs écrans.

<details><summary>Réponse expliquée</summary>

**B.** Les dimensions fournissent plusieurs axes de regroupement autour d’une même table de faits.

</details>

---

## QCM — Grain

Quel choix définit le grain d’une table de faits ?

- **A.** Préciser ce que représente une ligne.
- **B.** Choisir l’ordre des colonnes à l’écran.
- **C.** Fixer la fréquence de rafraîchissement du dashboard.

<details><summary>Réponse expliquée</summary>

**A.** Le grain indique si une ligne représente, par exemple, une commande entière ou un article d’une commande.

</details>

---

## QCM — Table de faits

Quel contenu correspond à une table de faits au grain d’une ligne de commande ?

- **A.** Les produits du catalogue et leurs descriptions.
- **B.** Les quantités et montants de chaque ligne, avec les clés vers les dimensions.
- **C.** Les dates du calendrier avec leurs mois et années.

<details><summary>Réponse expliquée</summary>

**B.** Le fait conserve l’événement mesuré au grain choisi. Ses clés permettent de relier les mesures à leur contexte.

</details>

---

## QCM — Dimension

Où placer le nom et la région des magasins pour filtrer les mesures par région ?

- **A.** Dans une mesure de la table de faits.
- **B.** Dans une dimension magasin.
- **C.** Dans une dimension calendrier.

<details><summary>Réponse expliquée</summary>

**B.** La région décrit le magasin. Elle devient un axe d’analyse en joignant la dimension au fait.

</details>

---

## QCM — Mesure

Pour analyser des mouvements de stock, quel champ est une mesure à agréger ?

- **A.** La quantité déplacée.
- **B.** Le nom du dépôt.
- **C.** Le code du produit.

<details><summary>Réponse expliquée</summary>

**A.** Une quantité décrit ce qui est mesuré pendant le mouvement. Les codes et les libellés identifient ou décrivent son contexte.

</details>

---

## QCM — Clé étrangère

À quoi sert une clé étrangère dans une table de faits ?

- **A.** À fixer le nombre de décimales d’une mesure.
- **B.** À référencer la ligne de dimension associée au fait.
- **C.** À fusionner les faits d’un même groupe en une seule ligne.

<details><summary>Réponse expliquée</summary>

**B.** La clé étrangère relie le fait à une ligne de la dimension, par exemple le magasin où l’événement s’est produit.

</details>

---

## QCM — Clé métier et clé technique

Une source fournit un code magasin. L’entrepôt attribue un identifiant interne à chaque ligne de sa dimension magasin. Comment s’appelle cet identifiant interne ?

- **A.** Une clé technique.
- **B.** Une mesure.
- **C.** Un code métier fourni par la source.

<details><summary>Réponse expliquée</summary>

**A.** La clé technique est attribuée dans l’entrepôt. Le code métier sert à retrouver la dimension lors du chargement.

</details>

---

## QCM — Clé primaire

Qu’impose `PRIMARY KEY` aux valeurs de la clé d’une table ?

- **A.** Elles peuvent se répéter si les autres colonnes changent.
- **B.** Elles sont uniques quand elles sont renseignées, avec possibilité de `NULL`.
- **C.** Elles sont uniques et renseignées.

<details><summary>Réponse expliquée</summary>

**C.** La clé primaire doit identifier chaque ligne sans ambiguïté. Elle impose l’unicité et l’absence de `NULL`.

</details>

---

## QCM — Deux rôles d’une date

Pourquoi un fait peut-il référencer deux fois une même dimension calendrier ?

- **A.** Pour additionner deux fois la même mesure quand les dates coïncident.
- **B.** Pour enregistrer chaque événement deux fois à des grains différents.
- **C.** Pour relier deux événements distincts à leurs dates, comme la commande et son expédition.

<details><summary>Réponse expliquée</summary>

**C.** La même dimension fournit les attributs du calendrier à plusieurs clés de date qui jouent chacune un rôle.

</details>

---

## QCM — Mesure absente

Une consommation n’a pas été mesurée et la règle prévoit de garder l’événement. Quelle valeur décrit cette absence ?

- **A.** `0`
- **B.** La moyenne des consommations connues.
- **C.** `NULL`

<details><summary>Réponse expliquée</summary>

**C.** `NULL` signale une mesure inconnue. Zéro représente une mesure connue dont la valeur est nulle.

</details>

---

## QCM — Cardinalité du fait vers la dimension

Plusieurs ventes portent la même clé de magasin. Combien de lignes cette clé doit-elle identifier dans la dimension magasin ?

- **A.** Autant de lignes que de ventes.
- **B.** Une ligne par produit vendu.
- **C.** Une seule ligne.

<details><summary>Réponse expliquée</summary>

**C.** Plusieurs faits peuvent partager une dimension. Une correspondance unique garantit que chaque fait est enrichi une seule fois.

</details>

---

## QCM — Effet d’une clé dupliquée

Après une jointure, une ligne de fait de 48 € apparaît deux fois parce que sa clé correspond à deux lignes d’une dimension. Quel montant cette ligne apporte-t-elle au `SUM` du résultat ?

- **A.** 96 €
- **B.** 48 €
- **C.** 24 €

<details><summary>Réponse expliquée</summary>

**A.** Les deux lignes de la jointure portent chacune 48 €. Il faut rétablir la correspondance unique pour conserver la somme du fait.

</details>

---

## QCM — Grain d’une mesure

Un coût est fourni par facture, alors que le fait a une ligne par article facturé. Comment le modéliser pour éviter de multiplier ce coût ?

- **A.** Le conserver dans un fait au grain de la facture ou définir une règle d’allocation entre articles.
- **B.** Copier le montant complet sur chaque article et sommer ces valeurs.
- **C.** Attribuer le coût à chaque produit de la facture comme attribut descriptif.

<details><summary>Réponse expliquée</summary>

**A.** Le grain de la mesure doit correspondre au grain de sa table, sauf si une règle explicite répartit la mesure entre les lignes.

</details>

---

## QCM — Analyser selon une dimension

Pour calculer le chiffre d’affaires total par région de magasin, quel enchaînement correspond au schéma en étoile ?

- **A.** Sommer les montants du fait, puis chercher la région de ce total.
- **B.** Joindre le fait à la dimension magasin, regrouper par région et sommer les montants.
- **C.** Compter les lignes de la dimension magasin pour chaque région.

<details><summary>Réponse expliquée</summary>

**B.** La jointure rattache chaque montant à une région. L’agrégation additionne ensuite les montants d’une même région.

</details>

---

## QCM — Agréger un ratio

Quelles mesures faut-il conserver pour recalculer un taux de réussite à plusieurs niveaux d’agrégation ?

- **A.** Le taux arrondi pour chaque groupe.
- **B.** Le nombre de groupes et le meilleur taux.
- **C.** Le nombre de réussites et le nombre d’observations évaluables.

<details><summary>Réponse expliquée</summary>

**C.** Les deux effectifs s’additionnent. Le ratio peut ensuite être recalculé au niveau de regroupement choisi.

</details>

---
marp: true
html: true
---

# Une ligne par livraison

Le responsable d’exploitation veut filtrer la ponctualité par semaine, zone, véhicule et chauffeur. Le modèle doit conserver chaque livraison et permettre ces regroupements.

Le **grain** indique ce que représente une ligne. Dans `fait_livraison`, une ligne représente une livraison identifiée par `livraison_id`, dans son état retenu pour ce lot.

`L001` et `L002` appartiennent toutes les deux à `T-A`. Elles occupent deux lignes et possèdent des coûts et des horaires distincts. Une future analyse à l’échelle de la tournée pourra les regrouper.

Le fichier du dispatch peut contenir deux versions de `L002`. La table de faits attend une seule ligne pour cet identifiant.

---

## Faits, mesures et dimensions

| Rôle | Élément du modèle | Utilité |
| --- | --- | --- |
| Fait | `fait_livraison` | Regrouper les mesures d’une livraison et ses liens vers les dimensions |
| Mesure | `cout_chf`, `distance_m`, `retard_minutes` | Calculer des totaux ou des moyennes sur un périmètre explicite |
| Attribut du fait | `statut`, `ponctuelle`, `tournee_id` | Filtrer ou regrouper les événements |
| Dimension | Jour, zone, véhicule, chauffeur | Décrire les axes d’analyse par des attributs lisibles |

La ponctualité se recalcule avec un numérateur et un dénominateur après chaque regroupement. Pour combiner deux tournées de tailles différentes, additionner leurs nombres de livraisons à l’heure et leurs nombres de livraisons évaluables.

---

## Exercice — Fixer le grain du fait

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/02_modeliser/01_grain/README.md)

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

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/02_modeliser/02_champs/README.md)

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

Pour exécuter la correction complète de l’atelier, créer les dimensions et le fait à l’aide de `sandbox/pratique/modele_etoile.sql` depuis la racine du dépôt.

```sh
docker compose -f sandbox/compose.yaml exec -T postgres \
  psql -v ON_ERROR_STOP=1 -U student -d formation \
  < sandbox/pratique/modele_etoile.sql
```

**Résultat attendu** — Cinq tables vides dans `entrepot`. Leurs contraintes sont prêtes à accueillir les données préparées.

---

## Contrôler une ligne avant son chargement

Vérifiez la présence de l’identifiant de livraison, puis son unicité dans le fait. Vérifiez ensuite que la clé du véhicule désigne une ligne de la dimension.

La colonne `distance_m` accepte une mesure positive, zéro ou une valeur absente. La contrainte `CHECK` écarte une valeur négative.

---

## Exercice — Reconnaître la contrainte en cause

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/02_modeliser/03_contraintes/README.md)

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

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/02_modeliser/04_cout_multiplie/README.md)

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

[Énoncé de l’exercice](../../sandbox/pratique/exercices_cours/02_modeliser/05_modele_livraisons/README.md)

---

## QCM — Question 1

Quelle est la clé primaire du fait ?

- **A.** `tournee_id`
- **B.** `vehicule_sk`
- **C.** `livraison_id`

<details><summary>Réponse expliquée</summary>

**C.** L’identifiant est unique au grain d’une livraison.

</details>

---

## QCM — Question 2

Où stocker le type de véhicule ?

- **A.** `dim_vehicule`
- **B.** `dim_jour`
- **C.** `dim_zone`

<details><summary>Réponse expliquée</summary>

**A.** Le type décrit le véhicule et permet de regrouper les faits.

</details>

---

## QCM — Question 3

Quelle date groupe les indicateurs par jour dans le cas fil rouge ?

- **A.** Le jour livré
- **B.** Le jour promis
- **C.** Le jour de génération du rapport

<details><summary>Réponse expliquée</summary>

**B.** La règle métier est fixée sur la date promise locale.

</details>

---

## QCM — Question 4

Un trajet manque. Quelle valeur donner à `distance_m` ?

- **A.** `NULL`
- **B.** `0`
- **C.** La moyenne de la tournée

<details><summary>Réponse expliquée</summary>

**A.** Une absence de mesure est représentée explicitement.

</details>

---

## QCM — Question 5

Que garantit `REFERENCES entrepot.dim_vehicule` ?

- **A.** Le tri des faits
- **B.** L’unicité de la tournée
- **C.** L’existence du véhicule référencé

<details><summary>Réponse expliquée</summary>

**C.** La clé est recherchée dans la table référencée.

</details>

---
marp: true
html: true
---

## QCM — Ordre d’un ETL

Quel enchaînement correspond à un ETL ?

- **A.** Extraire, charger, puis transformer.
- **B.** Extraire, transformer, puis charger.
- **C.** Transformer, extraire, puis charger.

<details><summary>Réponse expliquée</summary>

**B.** Dans un ETL, les valeurs sont préparées avant que le résultat soit chargé dans la base cible.

</details>

---

## QCM — Ordre d’un ELT

Quel enchaînement correspond à un ELT ?

- **A.** Extraire, charger, puis transformer.
- **B.** Extraire, transformer, puis charger.
- **C.** Charger, transformer, puis extraire.

<details><summary>Réponse expliquée</summary>

**A.** Dans un ELT, le lot d’origine est chargé avant que le moteur transforme les données.

</details>

---

## QCM — Extraction par API

Un service renvoie les nouvelles factures via une API. Quelle opération correspond à l’extraction ?

- **A.** Lire la réponse de l’API pour récupérer les factures.
- **B.** Calculer le montant hors taxes de chaque facture.
- **C.** Insérer les factures dans une table analytique.

<details><summary>Réponse expliquée</summary>

**A.** L’extraction récupère les valeurs à la source. Le calcul et l’écriture relèvent des étapes suivantes.

</details>

---

## QCM — Transformation de formats

Un pipeline reçoit des poids en grammes et en kilogrammes. Quelle action est une transformation ?

- **A.** Télécharger les fichiers contenant les poids.
- **B.** Exprimer tous les poids en kilogrammes.
- **C.** Enregistrer les lignes dans une table.

<details><summary>Réponse expliquée</summary>

**B.** La transformation applique une règle qui rend les valeurs comparables.

</details>

---

## QCM — Chargement d’un résultat

Un script a déjà nettoyé un lot. Quelle opération correspond au chargement du résultat ?

- **A.** Relire les données reçues depuis leur source.
- **B.** Recalculer les valeurs absentes dans le lot.
- **C.** Écrire les lignes préparées dans une table de destination.

<details><summary>Réponse expliquée</summary>

**C.** Charger consiste à écrire les données dans la destination prévue par le pipeline.

</details>

---

## QCM — Classer un pipeline

Un script Python lit des événements, les insère tels quels dans une base, puis déclenche leur normalisation en SQL dans cette base. Quel flux suit-il ?

- **A.** Un ELT.
- **B.** Un ETL.
- **C.** Une consultation de la table des résultats.

<details><summary>Réponse expliquée</summary>

**A.** Le chargement précède la normalisation. L’ordre des opérations détermine le type de flux, quel que soit le langage du lanceur.

</details>

---

## QCM — Lieu du calcul

Que faut-il pour transformer des données en ELT après leur chargement ?

- **A.** Un export du tableau de bord vers la source.
- **B.** Une transformation préalable complète du lot dans le script d’extraction.
- **C.** Un moteur qui peut traiter le lot présent dans la destination.

<details><summary>Réponse expliquée</summary>

**C.** Le moteur cible travaille sur les données qui ont été chargées dans la base.

</details>

---

## QCM — Rôle de RAW

Quel est le rôle d’une zone RAW ?

- **A.** Garder uniquement les agrégats destinés au reporting.
- **B.** Conserver les données reçues en gardant leurs valeurs d’origine.
- **C.** Stocker les résultats après toutes les règles de qualité.

<details><summary>Réponse expliquée</summary>

**B.** RAW fournit une référence au format reçu, utile pour vérifier et rejouer les traitements.

</details>

---

## QCM — Rôle du staging

Où préparer les types et contrôler les anomalies avant d’alimenter les tables analytiques ?

- **A.** Dans le dashboard.
- **B.** Dans une zone de staging.
- **C.** Dans le référentiel d’indicateurs du data mart.

<details><summary>Réponse expliquée</summary>

**B.** Le staging accueille les données en préparation et les résultats des contrôles avant leur utilisation analytique.

</details>

---

## QCM — Identifier un lot

Quelle information rattache un résultat aux données exactes utilisées pour le produire ?

- **A.** L’identifiant du lot d’entrée.
- **B.** Le nom du graphique qui affiche le résultat.
- **C.** Le nombre de colonnes de la table de restitution.

<details><summary>Réponse expliquée</summary>

**A.** L’identifiant du lot permet de retrouver les données chargées lors d’une exécution donnée.

</details>

---

## QCM — Rejouer une règle

Une règle de calcul change. Quel point de départ permet de recalculer la même période en ELT ?

- **A.** Le tableau de bord de cette période et la nouvelle règle de calcul.
- **B.** Le lot brut le plus récent, quelle que soit sa période.
- **C.** Le lot brut de cette période et la nouvelle règle de calcul.

<details><summary>Réponse expliquée</summary>

**C.** Repartir du lot brut de la période applique la nouvelle règle aux mêmes observations.

</details>

---

## QCM — Garder le détail

Pourquoi conserver les événements qui ont produit un total quotidien ?

- **A.** Pour reconstruire le détail en divisant le total par le nombre d’événements.
- **B.** Pour traiter chaque total comme s’il décrivait un événement.
- **C.** Pour refaire l’agrégation avec une nouvelle règle ou un autre regroupement.

<details><summary>Réponse expliquée</summary>

**C.** Un total résume les observations. Le détail reste nécessaire pour changer la règle ou l’axe d’analyse.

</details>

---

## QCM — Choisir un flux

Une base analytique doit recevoir uniquement des lignes déjà normalisées. Les calculs sont faits dans le script avant l’écriture. Quel flux correspond à cette contrainte ?

- **A.** ETL, avec transformation avant le chargement.
- **B.** ELT, avec transformation après le chargement.
- **C.** Chargement brut suivi d’une lecture du dashboard.

<details><summary>Réponse expliquée</summary>

**A.** La base reçoit le résultat préparé. L’extraction et la transformation précèdent donc le chargement.

</details>

---

## QCM — Ordonner les étapes

Dans un ELT, quand lancer la requête qui normalise un nouveau lot ?

- **A.** Pendant la lecture de la source, avant que le lot soit présent dans la base.
- **B.** Après la publication des indicateurs de ce lot.
- **C.** Après la réussite du chargement de ce lot.

<details><summary>Réponse expliquée</summary>

**C.** La transformation dépend de la présence du lot dans la base. L’orchestration respecte cet ordre.

</details>

---

## QCM — Restitution métier

Quelle destination sert à exposer des indicateurs préparés pour une équipe en sortie du pipeline ?

- **A.** La zone RAW.
- **B.** Un data mart.
- **C.** L’API source qui fournit les événements.

<details><summary>Réponse expliquée</summary>

**B.** Le data mart présente les données utiles à une analyse métier. Le dashboard peut s’appuyer sur ces tables ou vues.

</details>

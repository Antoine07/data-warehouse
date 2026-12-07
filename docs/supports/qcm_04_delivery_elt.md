---
marp: true
html: true
---

## QCM — Transformation en amont

Une règle impose de masquer un champ sensible avant qu’il entre dans l’entrepôt. À quel moment appliquer cette transformation ?

- **A.** Après le chargement de toutes les valeurs brutes dans l’entrepôt.
- **B.** Avant le chargement dans l’entrepôt, dans le flux ETL.
- **C.** Au moment de l’affichage du dashboard.

<details><summary>Réponse expliquée</summary>

**B.** La contrainte porte sur les données qui entrent dans l’entrepôt. Le flux ETL permet de transformer en amont.

</details>

---

## QCM — Traçabilité du lot

Une équipe veut vérifier la valeur exacte reçue avant toute conversion. À quel niveau du pipeline peut-elle la retrouver ?

- **A.** Dans le data mart qui diffuse les moyennes.
- **B.** Dans la dimension qui décrit le type d’événement.
- **C.** Dans le lot RAW d’origine.

<details><summary>Réponse expliquée</summary>

**C.** RAW garde les valeurs reçues. On peut les comparer aux valeurs préparées quand un contrôle soulève une question.

</details>

---

## QCM — Fenêtre par identifiant

Que produit `MAX(date_export) OVER (PARTITION BY identifiant)` sur un historique de versions ?

- **A.** Une seule ligne par identifiant avec la date la plus récente.
- **B.** La date la plus récente de tout le lot, identique pour tous les identifiants.
- **C.** La date d’export la plus récente pour chaque identifiant, affichée à côté de toutes ses lignes.

<details><summary>Réponse expliquée</summary>

**C.** `PARTITION BY` limite le calcul au groupe de l’identifiant. La fenêtre conserve les lignes détaillées.

</details>

---

## QCM — Versions et audit

Pourquoi conserver les versions écartées dans le journal d’audit ?

- **A.** Pour les inclure dans les totaux du fait avec la version retenue.
- **B.** Pour prendre chaque version comme une nouvelle opération métier.
- **C.** Pour expliquer les décisions du pipeline à partir des enregistrements reçus.

<details><summary>Réponse expliquée</summary>

**C.** Un audit retrace la décision pour chaque version et permet de refaire le lien avec le lot brut.

</details>

---

## QCM — Grain de l’audit

Un fichier contient trois versions d’une même observation. Combien de lignes un audit au grain d’une ligne source doit-il conserver pour cette observation ?

- **A.** Une ligne, au grain de l’observation.
- **B.** Trois lignes, une par version reçue.
- **C.** Deux lignes, pour exclure la version retenue.

<details><summary>Réponse expliquée</summary>

**B.** L’audit couvre toutes les lignes de la source. Il indique la décision prise pour chacune.

</details>

---

## QCM — Jointure et contrôle

Après l’enrichissement du fait avec une dimension, le total des coûts augmente alors que la requête ajoute uniquement un libellé. Quel contrôle faire en premier ?

- **A.** Vérifier si des clés répétées dans la dimension ont multiplié les lignes du fait.
- **B.** Vérifier si les libellés sont classés par ordre alphabétique.
- **C.** Vérifier si la dimension contient des descriptions plus longues.

<details><summary>Réponse expliquée</summary>

**A.** Une correspondance multiple à la jointure répète des lignes de fait et peut gonfler les sommes.

</details>

---

## QCM — Du fait au data mart

Où placer une synthèse avec une ligne par site et les indicateurs destinés à son responsable ?

- **A.** Dans RAW, au grain des lignes d’entrée.
- **B.** Dans un data mart au grain d’une ligne par site.
- **C.** Dans la dimension site, qui porte la description du site.

<details><summary>Réponse expliquée</summary>

**B.** Le data mart résume les mesures pour un besoin de pilotage. La table de faits garde les observations détaillées.

</details>

---

## QCM — Cas sans observation

Dans le calcul d’un taux, que permet `NULLIF(effectif, 0)` au dénominateur ?

- **A.** Attribuer un taux de 0 % quand l’effectif vaut zéro.
- **B.** Compter au moins une observation quand l’effectif vaut zéro.
- **C.** Représenter un taux indéfini par `NULL` quand l’effectif vaut zéro.

<details><summary>Réponse expliquée</summary>

**C.** `NULLIF` transforme un effectif nul en `NULL`. Le rapport exprime alors une absence d’observation plutôt qu’un taux mesuré.

</details>

---

## QCM — Consolider des taux

Quel calcul donne un taux global quand chaque groupe stocke le nombre de succès et le nombre de cas évaluables ?

- **A.** Moyenne des taux affichés par groupe.
- **B.** Somme des succès divisée par la somme des cas évaluables.
- **C.** Somme des taux divisée par le nombre total de cas.

<details><summary>Réponse expliquée</summary>

**B.** Les compteurs permettent de donner le même poids à chaque observation, y compris quand les groupes ont des tailles différentes.

</details>

---

## QCM — Couverture d’une mesure

Une livraison a une distance observée de zéro et une autre a une distance à `NULL`. Laquelle contribue au nombre de distances connues ?

- **A.** Celle dont la distance observée vaut zéro.
- **B.** Celle dont la distance vaut `NULL`.
- **C.** Les deux.

<details><summary>Réponse expliquée</summary>

**A.** Zéro est une distance mesurée. `NULL` marque une distance inconnue.

</details>

---

## QCM — Périmètre d’un coût par km

On calcule un coût par kilomètre sur les trajets dont le coût est connu et la distance strictement positive. Quels coûts additionner ?

- **A.** Les coûts des trajets dont les kilomètres sont comptés au dénominateur.
- **B.** Les coûts de toutes les opérations de la période, même sans distance.
- **C.** Les coûts des trajets les plus longs seulement.

<details><summary>Réponse expliquée</summary>

**A.** Le numérateur et le dénominateur doivent porter sur les mêmes trajets pour que le ratio soit interprétable.

</details>

---

## QCM — Tests d’intégration

Quel contrôle vérifie l’accord entre les tables produites par un pipeline ?

- **A.** Comparer le nombre d’observations du fait aux effectifs qui alimentent le mart sur le même périmètre.
- **B.** Vérifier une formule sur une seule valeur sans lire les tables.
- **C.** Vérifier que le fichier source porte la bonne extension.

<details><summary>Réponse expliquée</summary>

**A.** Un test d’intégration contrôle ici la cohérence des résultats entre les tables construites.

</details>

---

## QCM — Contrôle indépendant du lot

Quel contrôle doit rester valable lorsque le pipeline reçoit des lots de tailles différentes ?

- **A.** Le lot préparé comporte le même nombre de lignes que le fichier témoin de référence.
- **B.** Le total des coûts est égal à celui observé la veille.
- **C.** Chaque identifiant du fait est unique au grain choisi.

<details><summary>Réponse expliquée</summary>

**C.** L’unicité dépend du modèle et du grain. Un effectif exact de référence dépend du lot qui a servi au test.

</details>

---

## QCM — Orchestration et contrôle

Le chargement et les calculs se sont terminés, mais un contrôle de cohérence échoue. Que doit faire le pipeline ?

- **A.** Annoncer le bilan comme valide avant d’envoyer le rapport de test.
- **B.** Signaler l’échec et empêcher la validation du bilan.
- **C.** Relancer uniquement l’affichage avec une nouvelle présentation.

<details><summary>Réponse expliquée</summary>

**B.** L’orchestration fait dépendre la restitution de contrôles réussis, pour éviter de diffuser des résultats non vérifiés.

</details>

---

## QCM — Relancer un lot

Pour construire l’historique de plusieurs exports, comment éviter de compter un lot deux fois après une relance ?

- **A.** Identifier chaque lot et contrôler s’il a déjà été chargé.
- **B.** Attribuer un nouvel identifiant à chaque relance du même lot.
- **C.** Ajouter de nouveau toutes les lignes de la source à chaque exécution.

<details><summary>Réponse expliquée</summary>

**A.** Un identifiant stable permet de reconnaître un lot déjà traité et de protéger l’historique contre les doublons.

</details>

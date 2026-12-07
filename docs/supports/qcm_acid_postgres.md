---
marp: true
html: true
---

## QCM — Transaction

Que représente une transaction dans une base relationnelle ?

- **A.** Une connexion réservée à l’exécution des lectures.
- **B.** Une copie des tables destinée à l’analyse.
- **C.** Un ensemble d’instructions traité comme une unité de travail.

<details><summary>Réponse expliquée</summary>

**C.** Une transaction regroupe les instructions qui doivent être validées ou annulées ensemble.

</details>

---

## QCM — Ouvrir une transaction

Quelle instruction ouvre explicitement une transaction dans PostgreSQL ?

- **A.** `BEGIN`
- **B.** `COMMIT`
- **C.** `ROLLBACK`

<details><summary>Réponse expliquée</summary>

**A.** `BEGIN` marque le début de l’unité de travail.

</details>

---

## QCM — Valider des écritures

Quelle instruction valide les modifications réussies d’une transaction en cours ?

- **A.** `BEGIN`
- **B.** `ROLLBACK`
- **C.** `COMMIT`

<details><summary>Réponse expliquée</summary>

**C.** `COMMIT` termine la transaction et rend ses modifications validées visibles aux autres sessions selon leur niveau d’isolation.

</details>

---

## QCM — Abandonner des écritures

Une application a modifié deux lignes et décide d’abandonner l’opération avant validation. Quelle commande employer ?

- **A.** `COMMIT`
- **B.** `SELECT`
- **C.** `ROLLBACK`

<details><summary>Réponse expliquée</summary>

**C.** `ROLLBACK` termine la transaction en annulant ses modifications en cours.

</details>

---

## QCM — Atomicité

Un paiement et son reçu doivent être enregistrés dans la même transaction. L’écriture du reçu échoue et la transaction est annulée. Que devient le paiement ?

- **A.** Son écriture est conservée puisqu’elle a été exécutée en premier.
- **B.** Son écriture est conservée jusqu’au redémarrage de la base.
- **C.** Son écriture est annulée aussi.

<details><summary>Réponse expliquée</summary>

**C.** L’atomicité garantit que les écritures de cette opération sont validées ensemble ou toutes annulées.

</details>

---

## QCM — Cohérence

À quelle propriété ACID correspond le respect des contraintes du modèle après validation ?

- **A.** La cohérence.
- **B.** L’isolation.
- **C.** La durabilité.

<details><summary>Réponse expliquée</summary>

**A.** La cohérence concerne les règles que les états validés doivent respecter, par exemple les contraintes sur les valeurs.

</details>

---

## QCM — Contrainte CHECK

Une colonne comporte `CHECK (places >= 0)`. Quelle valeur renseignée est refusée par cette règle ?

- **A.** `0`
- **B.** `-2`
- **C.** `2`

<details><summary>Réponse expliquée</summary>

**B.** La condition autorise zéro et les valeurs positives. Un nombre négatif rend la condition fausse.

</details>

---

## QCM — Contrainte d’unicité

Une transaction tente d’insérer une ligne dont la clé primaire existe déjà. Que fait PostgreSQL ?

- **A.** Il met automatiquement à jour la ligne déjà présente.
- **B.** Il conserve les deux lignes et les rend visibles au prochain redémarrage.
- **C.** Il refuse cette insertion à cause de la contrainte d’unicité.

<details><summary>Réponse expliquée</summary>

**C.** Une clé primaire impose une valeur unique. Une insertion ordinaire qui la duplique viole cette contrainte.

</details>

---

## QCM — Après une erreur SQL

Une contrainte a mis une transaction en échec. Quelle commande permet d’abandonner la transaction avant de relancer l’opération ?

- **A.** `BEGIN` dans la même transaction.
- **B.** `ROLLBACK`
- **C.** `SELECT` sur la ligne qui a provoqué l’erreur.

<details><summary>Réponse expliquée</summary>

**B.** `ROLLBACK` sort de la transaction en échec et annule les écritures qu’elle contenait.

</details>

---

## QCM — Lectures concurrentes

Dans PostgreSQL, une session vient de modifier une ligne sans valider. Que voit une autre session en `READ COMMITTED` qui relit cette ligne ?

- **A.** La dernière version validée de la ligne.
- **B.** La version modifiée dans la transaction encore ouverte.
- **C.** Une ligne dont les champs sont tous à `NULL`.

<details><summary>Réponse expliquée</summary>

**A.** L’isolation en `READ COMMITTED` masque les écritures non validées des autres sessions.

</details>

---

## QCM — État au début de la requête

En `READ COMMITTED`, un autre utilisateur valide une modification pendant qu’un `SELECT` est déjà en cours. Quel état ce `SELECT` utilise-t-il ?

- **A.** L’état validé au début de cette requête.
- **B.** L’état validé au moment où la dernière ligne est lue.
- **C.** L’état qui sera validé lors du prochain `COMMIT` de la session qui lit.

<details><summary>Réponse expliquée</summary>

**A.** Chaque `SELECT` s’appuie sur l’état validé visible à son démarrage.

</details>

---

## QCM — Deux lectures successives

Dans une même transaction en `READ COMMITTED`, deux `SELECT` identiques peuvent-ils observer des résultats différents ?

- **A.** Oui, dès qu’une autre session commence une transaction sans la valider.
- **B.** Oui, si une autre session valide une modification entre les deux requêtes.
- **C.** Les deux requêtes utilisent toujours l’état figé au `BEGIN`.

<details><summary>Réponse expliquée</summary>

**B.** Une nouvelle requête peut voir les nouvelles écritures validées depuis la lecture précédente.

</details>

---

## QCM — Durabilité

Quelle propriété permet de retrouver des écritures validées après une interruption suivie d’une reprise du serveur ?

- **A.** La durabilité.
- **B.** L’isolation.
- **C.** L’atomicité.

<details><summary>Réponse expliquée</summary>

**A.** La durabilité garantit la conservation des écritures validées dans les conditions prévues par la base.

</details>

---

## QCM — Journal WAL

À quoi sert le journal WAL lors de la reprise de PostgreSQL après une interruption ?

- **A.** À enregistrer les résultats d’analyse dans le data mart.
- **B.** À rejouer les écritures enregistrées pour remettre les données dans un état cohérent.
- **C.** À déterminer quels utilisateurs ont accès aux tables.

<details><summary>Réponse expliquée</summary>

**B.** Le journal conserve les informations nécessaires pour reconstruire les modifications qui doivent être présentes après la reprise.

</details>

---

## QCM — Volume PostgreSQL

Quel est le rôle du volume Docker associé au conteneur PostgreSQL ?

- **A.** Annuler les écritures non validées de la session en cours.
- **B.** Conserver les fichiers de la base quand le conteneur est recréé avec le même volume.
- **C.** Empêcher deux utilisateurs d’écrire dans la même base.

<details><summary>Réponse expliquée</summary>

**B.** Le volume stocke les fichiers en dehors du conteneur. PostgreSQL gère séparément les transactions.

</details>

---
marp: true
html: true
---

## QCM — Lire le résultat

À quelle étape vérifie-t-on que le résultat obtenu vaut `12` ?

- **A.** Arrange
- **B.** Act
- **C.** Assert

<details><summary>Réponse expliquée</summary>

**C.** L’assertion compare le résultat de la requête au résultat attendu.

</details>

---

## QCM — Tester le traitement du pipeline

Votre pipeline utilise une fonction Python pour nettoyer les ventes dans DuckDB. Comment tester l’intégration de cette fonction avec la base ?

- **A.** Appeler la fonction du pipeline sur une base de test et vérifier ses résultats
- **B.** Recopier la requête SQL dans le test et exécuter la copie
- **C.** Vérifier que le fichier Python contient le nom de la fonction

<details><summary>Réponse expliquée</summary>

**A.** Les exercices de ce support exécutent des requêtes dans DuckDB. En appelant la fonction du pipeline, le test vérifie le traitement utilisé par l’application avec la base.

</details>

---
marp: true
html: true
---

## QCM — Utilité d’un test

Qu’attend-on d’un test automatisé sur un traitement de données ?

- **A.** Qu’il affiche le résultat pour une lecture manuelle.
- **B.** Qu’il refasse le calcul en prenant le résultat obtenu comme référence.
- **C.** Qu’il compare un résultat observé à un résultat attendu.

<details><summary>Réponse expliquée</summary>

**C.** Le test indique si le comportement correspond à une attente définie à l’avance.

</details>

---

## QCM — Une fonction de conversion

Lequel de ces exemples est un test unitaire ?

- **A.** Appeler une fonction qui convertit des heures en minutes et vérifier la valeur renvoyée.
- **B.** Charger les données d’un fichier dans PostgreSQL et vérifier la table obtenue.
- **C.** Exécuter un pipeline complet, de l’API au tableau de bord.

<details><summary>Réponse expliquée</summary>

**A.** Le test vérifie le calcul de la fonction de conversion prise isolément.

</details>

---

## QCM — Une requête en mémoire

Un test appelle une fonction Python qui exécute une requête sur DuckDB avec `duckdb.connect(":memory:")`. Quel test réalise-t-on ?

- **A.** Un test unitaire de la fonction Python seule.
- **B.** Un test d’enregistrement des données sur disque.
- **C.** Un test d’intégration entre Python et DuckDB.

<details><summary>Réponse expliquée</summary>

**C.** DuckDB exécute la requête avec son moteur SQL dans une base temporaire. Le test vérifie que ce moteur et la fonction Python travaillent correctement ensemble.

</details>

---

## QCM — Découverte des tests

Quel couple fichier et fonction suit les conventions de découverte présentées pour Pytest ?

- **A.** `catalogue.py` et `test_cle_unique()`.
- **B.** `test_catalogue.py` et `verifier_cle_unique()`.
- **C.** `test_catalogue.py` et `test_cle_unique()`.

<details><summary>Réponse expliquée</summary>

**C.** Dans ce support, les fichiers de test commencent par `test_` et les fonctions de test suivent le même préfixe.

</details>

---

## QCM — Lancer un fichier

Quelle commande exécute les tests d’un fichier `test_catalogue.py` avec Pytest depuis son dossier ?

- **A.** `python -v test_catalogue.py`
- **B.** `python -m pytest -v test_catalogue.py`
- **C.** `python -m duckdb test_catalogue.py`

<details><summary>Réponse expliquée</summary>

**B.** `python -m pytest` lance le collecteur et l’exécuteur de tests. Le nom du fichier limite la sélection à ce fichier.

</details>

---

## QCM — Arrange

Dans un test structuré en Arrange, Act, Assert, où prépare-t-on les lignes à insérer et le résultat attendu ?

- **A.** Dans Act.
- **B.** Dans Arrange.
- **C.** Dans Assert.

<details><summary>Réponse expliquée</summary>

**B.** Arrange définit les données d’entrée et prépare les conditions du test.

</details>

---

## QCM — Act

À quelle étape appelle-t-on la fonction de traitement que l’on souhaite vérifier ?

- **A.** Dans Act.
- **B.** Dans Arrange.
- **C.** Dans Assert.

<details><summary>Réponse expliquée</summary>

**A.** Act exécute le traitement sur les données qui viennent d’être préparées.

</details>

---

## QCM — Assert

À quelle étape écrit-on `assert total_obtenu == total_attendu` ?

- **A.** Dans Act.
- **B.** Dans Arrange.
- **C.** Dans Assert.

<details><summary>Réponse expliquée</summary>

**C.** Assert vérifie que la valeur produite répond à l’attente posée pour ce cas.

</details>

---

## QCM — Résultat attendu

Pourquoi calculer le résultat attendu séparément sur quelques entrées simples ?

- **A.** Pour disposer d’une référence indépendante du traitement testé.
- **B.** Pour vérifier que deux copies du même traitement donnent la même valeur.
- **C.** Pour obtenir une valeur qui change lorsque le résultat du traitement change.

<details><summary>Réponse expliquée</summary>

**A.** Un résultat attendu facile à établir permet de détecter une erreur du traitement, même si ce traitement s’exécute jusqu’au bout.

</details>

---

## QCM — Base de test isolée

Pourquoi ouvrir une connexion DuckDB en mémoire dans chaque test ?

- **A.** Chaque test part d’une base indépendante qu’il peut préparer lui-même.
- **B.** Chaque test retrouve les tables créées par le test précédent.
- **C.** Chaque test vérifie l’enregistrement des tables sur disque.

<details><summary>Réponse expliquée</summary>

**A.** Des bases indépendantes évitent qu’un test soit affecté par les écritures ou l’ordre d’exécution des autres tests.

</details>

---

## QCM — Paramètre SQL

Que représente le `?` dans `db.execute("SELECT ?", [valeur])` ?

- **A.** Une valeur manquante que DuckDB remplace par `NULL`.
- **B.** Un emplacement auquel DuckDB associe `valeur`.
- **C.** Un nom de table que Pytest déduit du test.

<details><summary>Réponse expliquée</summary>

**B.** La liste fournit les valeurs des paramètres dans leur ordre d’apparition.

</details>

---

## QCM — Lire une valeur SQL

Une requête renvoie une ligne avec une seule colonne. À quoi sert `[0]` dans `fetchone()[0]` ?

- **A.** À demander au moteur de relire la première ligne.
- **B.** À extraire la première colonne de la ligne renvoyée.
- **C.** À comparer le résultat obtenu à zéro.

<details><summary>Réponse expliquée</summary>

**B.** `fetchone()` renvoie une ligne. L’indice zéro récupère la première valeur de cette ligne.

</details>

---

## QCM — Assertion en échec

Un test exécute `assert total == 10` alors que le traitement renvoie `8`. Que signale Pytest ?

- **A.** Un test réussi avec un résultat différent.
- **B.** Un test en échec à cause de l’assertion.
- **C.** Un test ignoré parce que les nombres diffèrent.

<details><summary>Réponse expliquée</summary>

**B.** L’égalité évaluée par `assert` est fausse. Pytest affiche un échec que l’on peut examiner.

</details>

---

## QCM — Test d’intégration

Comment vérifier qu’une fonction utilisée par le pipeline sait écrire une table et la relire dans DuckDB ?

- **A.** Relire une table de référence sans appeler la fonction.
- **B.** Comparer le nom de la fonction au nom de la table.
- **C.** Appeler cette fonction sur une base de test et vérifier la table obtenue.

<details><summary>Réponse expliquée</summary>

**C.** Le test d’intégration fait travailler ensemble le code du pipeline et le moteur de base de données.

</details>

---

## QCM — Donnée invalide

Une règle doit exclure les codes absents. Quel jeu de données permet de vérifier le filtrage ?

- **A.** Deux codes renseignés différents.
- **B.** Un jeu de données vide.
- **C.** Un code renseigné et un code absent.

<details><summary>Réponse expliquée</summary>

**C.** Les deux cas vérifient que le filtre conserve une ligne valide et retire une ligne qui enfreint la règle.

</details>

---

## QCM — Valeur de bord

Une mesure est valide si elle est supérieure ou égale à zéro. Quelle valeur permet de détecter une confusion entre `>= 0` et `> 0` ?

- **A.** `0`
- **B.** `1`
- **C.** `-1`

<details><summary>Réponse expliquée</summary>

**A.** Zéro est accepté par `>= 0` et écarté par `> 0`. Cette valeur départage les deux règles.

</details>

---

## QCM — Contrôle après agrégation

Un test doit vérifier un total par groupe. Quelle assertion contrôle le résultat métier ?

- **A.** Comparer les groupes et leurs totaux aux valeurs attendues.
- **B.** Vérifier que la requête produit au moins une ligne.
- **C.** Vérifier que la requête s’exécute rapidement.

<details><summary>Réponse expliquée</summary>

**A.** Un traitement peut s’exécuter et produire des lignes alors que les groupes ou les montants calculés sont incorrects.

</details>

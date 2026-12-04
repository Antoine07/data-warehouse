---
marp: true
html: true
---

# Préparer les tests dans JupyterLab

Ouvrez un terminal à la racine de l’atelier. Pytest et DuckDB sont disponibles dans l’image du cours.

```sh
cd /atelier
python -m pytest --version
```

Pytest découvre les fonctions `test_…` dans les fichiers `test_*.py`. Dans ces exercices, chaque test ouvre sa propre base DuckDB en mémoire.

- **Arrange** — Préparer les données et le résultat attendu.
- **Act** — Exécuter le traitement à tester.
- **Assert** — Comparer le résultat obtenu au résultat attendu.

Les fichiers à compléter contiennent un appel à `pytest.fail` comme repère. Retirez-le une fois la requête et l’assertion écrites.

---

## Lire un test simple en trois étapes

Copiez cet exemple dans un fichier `test_exemple.py` et lancez `python -m pytest -v test_exemple.py` depuis son dossier.

```python
import duckdb


def test_addition():
    """Vérifie une addition dans DuckDB."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        quantities = [2, 3]

        # Act
        result = db.execute("SELECT ? + ?", quantities).fetchone()[0]

        # Assert
        assert result == 5
```

Remplacez temporairement le résultat attendu par `6`. Lisez le message d’échec, puis rétablissez `5`.

---

## Exercice 01 — Convertir une quantité

[Énoncé de l’exercice](../../sandbox/exercices/pytest_duckdb/01_conversion/README.md)

---

## Exercice 02 — Remplacer une remise manquante

[Énoncé de l’exercice](../../sandbox/exercices/pytest_duckdb/02_remise_absente/README.md)

---

## Exercice 03 — Supprimer les doublons

[Énoncé de l’exercice](../../sandbox/exercices/pytest_duckdb/03_doublons/README.md)

---

## Exercice 04 — Garder les quantités positives

[Énoncé de l’exercice](../../sandbox/exercices/pytest_duckdb/04_quantites_positives/README.md)

---

## Exercice 05 — Vérifier un mini-ETL

[Énoncé de l’exercice](../../sandbox/exercices/pytest_duckdb/05_mini_etl/README.md)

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

---
marp: true
html: true
---

# Préparer les tests dans JupyterLab

Ouvrez un terminal à la racine de l’atelier. NumPy, Pytest et DuckDB sont disponibles dans l’image du cours.

```sh
cd /atelier
python -m pytest --version
```

Pytest découvre les fonctions `test_…` dans les fichiers `test_*.py`.

- **Arrange** — Préparer les données et le résultat attendu.
- **Act** — Exécuter le traitement à tester.
- **Assert** — Comparer le résultat obtenu au résultat attendu.

Les fichiers à compléter contiennent un appel à `pytest.fail` comme repère. Remplacez-le par vos assertions.

---

## Lire un test simple en trois étapes

Copiez cet exemple dans un fichier `test_exemple.py` et lancez `python -m pytest -v test_exemple.py` depuis son dossier.

```python
def metres_to_kilometres(metres):
    return metres / 1_000


def test_metres_to_kilometres():
    """Vérifie la conversion d’une distance."""

    # Arrange
    metres = 1250

    # Act
    result = metres_to_kilometres(metres)

    # Assert
    assert result == 1.25
```

Remplacez temporairement le résultat attendu par `1.5`. Lisez le message d’échec, puis rétablissez `1.25`.

Un **test unitaire** vérifie une fonction isolée. Un **test fonctionnel** vérifie le comportement attendu du point de vue du métier. Un **test d’intégration** vérifie que plusieurs composants fonctionnent ensemble, par exemple Python et DuckDB.

---

## Exercice 00 — Tester le nettoyage des températures

[Énoncé de l’exercice](../../sandbox/exercices/pytest_duckdb/00_temperatures/README.md)

---

## Tester avec une base DuckDB en mémoire

Avec `duckdb.connect(":memory:")`, le test utilise une base vide indépendante de la base de l’atelier. Créez les données d’exemple, puis passez cette connexion à la fonction testée.

```python
import duckdb


def count_sales(db):
    return db.execute("SELECT COUNT(*) FROM sales").fetchone()[0]


def test_count_sales():
    """Compte les deux ventes du jeu de test."""
    with duckdb.connect(":memory:") as db:
        # Arrange
        db.execute("CREATE TABLE sales (sale_id VARCHAR)")
        db.execute("INSERT INTO sales VALUES ('V01'), ('V02')")

        # Act
        result = count_sales(db)

    # Assert
    assert result == 2
```

À la sortie de `with`, la connexion se ferme et ses données disparaissent.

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

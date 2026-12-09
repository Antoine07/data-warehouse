---
marp: true
html: true
---

# Démarrer l’atelier et ouvrir JupyterLab

- **Test unitaire** — Vérifie une fonction prise isolément, comme une conversion de mètres en kilomètres.
- **Test d’intégration** — Vérifie que plusieurs composants fonctionnent ensemble. Par exemple, une fonction Python exécute une vraie requête SQL dans une base DuckDB en mémoire.

1. Dans le **terminal de votre ordinateur**, placez-vous à la racine du dépôt et démarrez la sandbox.

   ```sh
   docker compose -f docker/compose.yaml up --build --wait
   docker compose -f docker/compose.yaml port atelier 8888
   ```

2. Ouvrez **JupyterLab** dans votre navigateur avec le port affiché. [Adresse par défaut · 127.0.0.1:8885/lab](http://127.0.0.1:8885/lab)

---

## Exemples de test unitaire et d’intégration

Pytest découvre les fonctions `test_…` dans les fichiers `test_*.py`. **Arrange** prépare les données, **Act** exécute le traitement et **Assert** vérifie le résultat.

### Test unitaire · Convertir une distance

Enregistrez cet exemple dans `/atelier/test_exemple.py` avec JupyterLab.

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

<details><summary>Test d’intégration · Compter les ventes avec DuckDB</summary>

Enregistrez cet exemple dans `/atelier/test_integration.py`. Le test prépare deux ventes dans DuckDB, puis appelle la fonction sur cette base.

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

</details>

Un **test fonctionnel** vérifie le comportement attendu du point de vue du métier.

Dans les fichiers d’exercice à compléter, remplacez `pytest.fail` par vos assertions.

---

## Entrer dans le conteneur et lancer Pytest

Depuis la racine du dépôt, ouvrez un shell dans le conteneur `atelier` avec le **terminal de votre ordinateur**.

```sh
docker compose -f docker/compose.yaml exec atelier bash
```

Le **Terminal** du lanceur JupyterLab donne aussi accès au conteneur. Une fois dans `atelier`, lancez les deux tests d’exemple.

```sh
cd /atelier
python -m pytest -v test_exemple.py test_integration.py
```

Dans le test de conversion, remplacez temporairement le résultat attendu par `1.5` et relancez les tests pour lire le message d’échec. Rétablissez ensuite `1.25`.

---

## Exercice 00 — Tester le nettoyage des températures

[Énoncé de l’exercice](../../sandbox/exercices/pytest_duckdb/00_temperatures/README.md)

---

## Tester avec une base DuckDB en mémoire

Avec `duckdb.connect(":memory:")`, le test utilise une base vide indépendante de la base de l’atelier. Créez les données d’exemple, puis passez cette connexion à la fonction testée.

```python
import duckdb

with duckdb.connect(":memory:") as db:
    # Préparez les données du test dans cette base.
    pass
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

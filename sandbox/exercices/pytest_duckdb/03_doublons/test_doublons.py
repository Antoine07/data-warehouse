import duckdb
import pytest


def test_duplicates():
    """Vérifie que chaque identifiant de vente apparaît une seule fois."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        db.execute("""
            CREATE TABLE sales AS
            SELECT * FROM (VALUES ('V01'), ('V01'), ('V02')) AS t(sale_id)
        """)

        # Act
        # Récupérez les identifiants distincts dans un ordre défini.

        # Assert
        pytest.fail("Complétez la requête et l’assertion.")

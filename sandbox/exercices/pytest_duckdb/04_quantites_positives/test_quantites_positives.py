import duckdb
import pytest


def test_positive_quantity():
    """Vérifie que seules les quantités positives restent."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        db.execute("""
            CREATE TABLE sales AS
            SELECT * FROM (VALUES (2), (-3), (0)) AS t(quantity)
        """)

        # Act
        # Appliquez la règle métier et récupérez les lignes retenues.

        # Assert
        pytest.fail("Complétez la requête et l’assertion.")

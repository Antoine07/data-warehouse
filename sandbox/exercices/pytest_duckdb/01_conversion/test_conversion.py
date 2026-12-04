import duckdb
import pytest


def test_quantity_conversion():
    """Vérifie la conversion d’une quantité en entier."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        quantity = "12"

        # Act
        # Convertissez quantity et récupérez la valeur.

        # Assert
        pytest.fail("Complétez la requête et l’assertion.")

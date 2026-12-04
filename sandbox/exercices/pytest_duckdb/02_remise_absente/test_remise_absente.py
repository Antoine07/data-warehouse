import duckdb
import pytest


def test_missing_discount():
    """Vérifie la remise appliquée quand la valeur est absente."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        discount = None

        # Act
        # Appliquez la convention de remise, puis lisez la valeur.

        # Assert
        pytest.fail("Complétez la requête et l’assertion.")

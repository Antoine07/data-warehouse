import duckdb

from utils import convert_quantity


def test_quantity_conversion():
    """Vérifie la conversion d’une quantité en entier."""

    # Arrange
    quantity = "12"
    with duckdb.connect(":memory:") as db:
        # Act
        result = convert_quantity(db, quantity)

    # Assert
    assert isinstance(result, int)
    assert result == 12

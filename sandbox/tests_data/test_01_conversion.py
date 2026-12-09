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
    assert isinstance(result, int) # test le type réel de la valeur 
    assert result == 12

def test_invalid_quantity():
    """Vérifie qu'une quantité invalide retourne None."""

    # Arrange
    quantity = "abc"

    # Act
    with duckdb.connect(":memory:") as db:
        result = convert_quantity(db, quantity)

    # Assert
    assert result is None
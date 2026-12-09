import duckdb
import pytest # le module pytest 

from utils import fill_missing_discount


def test_missing_discount():
    """Vérifie qu’une remise absente vaut zéro après traitement."""
    # Arrange
    discount = None
    with duckdb.connect(":memory:") as db:
        # Act
        result = fill_missing_discount(db, discount)

    # Assert
    assert result == 0

@pytest.mark.parametrize("discount, expected", [
    ("", 0),
    (None, 0),
    (0, 0)
])
def test_missing_value_discount(discount, expected):
    """Vérifie le traitement des remises."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        # Act
        result = fill_missing_discount(db, discount)

    # Assert
    assert result == expected
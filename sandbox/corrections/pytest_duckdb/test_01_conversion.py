import duckdb


def test_quantity_conversion():
    """Vérifie la conversion d’une quantité en entier."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        quantity = "12"

        # Act
        result = db.execute("SELECT TRY_CAST(? AS INTEGER)", [quantity]).fetchone()[0]

        # Assert
        assert result == 12

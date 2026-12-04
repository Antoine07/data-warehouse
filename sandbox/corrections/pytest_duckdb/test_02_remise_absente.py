import duckdb


def test_missing_discount():
    """Vérifie la remise appliquée quand la valeur est absente."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        discount = None

        # Act
        result = db.execute("SELECT COALESCE(?, 0)", [discount]).fetchone()[0]

        # Assert
        assert result == 0

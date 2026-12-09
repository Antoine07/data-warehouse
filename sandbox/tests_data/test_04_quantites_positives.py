import duckdb

from utils import positive_quantities


def test_positive_quantity():
    """Vérifie que seule la quantité strictement positive est retenue."""
    # Arrange
    with duckdb.connect(":memory:") as db:
        db.execute("""
            CREATE TABLE sales AS 
            SELECT * FROM (VALUES (2), (-3), (0)) AS t(quantity)
        """)

        # Act
        result = positive_quantities(db)

    # Assert
    assert result == [(2,)] # le format en Python une liste de tuple (1,2) (3,)

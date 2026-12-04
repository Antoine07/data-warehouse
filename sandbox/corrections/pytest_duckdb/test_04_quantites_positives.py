import duckdb


def test_positive_quantity():
    """Vérifie que seules les quantités positives restent."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        db.execute("""
            CREATE TABLE sales AS
            SELECT * FROM (VALUES (2), (-3), (0)) AS t(quantity)
        """)

        # Act
        result = db.sql("""
            SELECT quantity
            FROM sales
            WHERE quantity > 0
        """).fetchall()

        # Assert
        assert result == [(2,)]

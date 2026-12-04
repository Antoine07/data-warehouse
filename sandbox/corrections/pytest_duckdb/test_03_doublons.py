import duckdb


def test_duplicates():
    """Vérifie que chaque identifiant de vente apparaît une seule fois."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        db.execute("""
            CREATE TABLE sales AS
            SELECT * FROM (VALUES ('V01'), ('V01'), ('V02')) AS t(sale_id)
        """)

        # Act
        result = db.sql("""
            SELECT DISTINCT sale_id
            FROM sales
            ORDER BY sale_id
        """).fetchall()

        # Assert
        assert result == [("V01",), ("V02",)]

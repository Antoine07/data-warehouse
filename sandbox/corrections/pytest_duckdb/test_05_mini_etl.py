from decimal import Decimal

import duckdb


def test_clean_sales():
    """Vérifie les ventes retenues et leur total après nettoyage."""

    # Arrange
    with duckdb.connect(":memory:") as db:
        db.execute("""
            CREATE TABLE sales_raw AS
            SELECT * FROM (VALUES ('2', '100'), ('abc', '50'), ('-1', '50'))
            AS t(quantity, price)
        """)

        # Act
        result = db.sql("""
            SELECT COUNT(*), SUM(
                TRY_CAST(quantity AS INTEGER)
                * TRY_CAST(price AS DECIMAL(9, 2))
            )
            FROM sales_raw
            WHERE TRY_CAST(quantity AS INTEGER) > 0
        """).fetchone()

        # Assert
        assert result == (1, Decimal("200.00"))

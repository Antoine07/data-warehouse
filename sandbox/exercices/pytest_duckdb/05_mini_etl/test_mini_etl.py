import duckdb
import pytest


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
        # Convertissez, filtrez et calculez le nombre de ventes et le total.

        # Assert
        pytest.fail("Complétez la requête et l’assertion.")

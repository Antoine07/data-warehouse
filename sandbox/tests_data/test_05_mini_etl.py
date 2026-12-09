import duckdb

from utils import summarize_clean_sales


def test_clean_sales():
    """Vérifie le nombre de ventes retenues et leur total."""
    # Arrange
    with duckdb.connect(":memory:") as db:
        db.execute("""
            CREATE TABLE sales_raw AS
            SELECT * FROM (VALUES ('2', '100'), ('abc', '50'), ('-1', '50'))
            AS t(quantity, price)
        """)

        # Act
        count, total = summarize_clean_sales(db)

    # Assert — seule la vente de 2 articles à 100 est retenue.
    assert count == 1
    assert isinstance(total, float)
    assert total == 200.0
    

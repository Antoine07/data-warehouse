import duckdb

from utils import distinct_sale_ids


def test_duplicates():
    
    # Arrange
    with duckdb.connect(':memory:') as db:
        db.execute("""
            CREATE TABLE sales AS 
            SELECT * FROM (VALUES ('V01'), ('V01'), ('V02')) AS t(sale_id)
        """)
        
        # Act
        result = len(distinct_sale_ids(db)) # compter le nombre d'élément unique
    
    # Assert — fetchall() renvoie un tuple par ligne.
    assert result == 2

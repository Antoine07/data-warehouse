from decimal import Decimal

import duckdb

from run_query import open_database

# Fermer puis rouvrir le fichier à chaque passage.
def test_12_duckdb_persistence(tmp_path):
    database = tmp_path / "registre.duckdb"
    for _ in range(2):
        open_database(database).close()
        with duckdb.connect(str(database), read_only=True) as saved:
            summary = saved.execute("""
                SELECT COUNT(*), COUNT(DISTINCT id), COUNT(*) - COUNT(reelle), SUM(cout)
                FROM registre
            """).fetchone()
            assert summary == (4, 4, 1, Decimal("37.00"))
            cost_type = saved.execute("SELECT typeof(cout) FROM registre LIMIT 1").fetchone()
            assert cost_type == ("DECIMAL(9,2)",)

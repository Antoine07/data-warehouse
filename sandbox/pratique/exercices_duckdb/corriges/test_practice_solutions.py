from decimal import Decimal

import duckdb
import pytest

from run_query import open_database


@pytest.mark.parametrize(("time_value", "expected"), [
    ("08:59", True), ("09:00", True), ("09:01", False), (None, None)
])
def test_10_boundary_cases(db, query, time_value, expected):
    db.execute("DELETE FROM registre")
    db.execute("INSERT INTO registre VALUES ('X', 'T', 'LIVREE', '09:00', ?, 1.00)", [time_value])
    assert db.execute(query("02_punctuality.sql")).fetchall() == [("X", expected)]


def test_11_no_observations(db, query):
    db.execute("DELETE FROM registre WHERE statut = 'LIVREE'")
    assert db.execute(query("04_overall_rate.sql")).fetchall() == [(None,)]


def test_11_weighting(db, query):
    # After adding two on-time deliveries to T-B, the overall rate is 4/5.
    db.execute("""
        INSERT INTO registre VALUES
            ('X1', 'T-B', 'LIVREE', '09:00', '09:00', 1.00),
            ('X2', 'T-B', 'LIVREE', '09:00', '08:59', 1.00)
    """)
    assert db.execute(query("04_overall_rate.sql")).fetchall() == [(80,)]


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

from decimal import Decimal

import pyarrow.parquet as pq
import pytest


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


def test_12_parquet_export(db, tmp_path):
    file = tmp_path / "register.parquet"
    for _ in range(2):
        db.table("registre").write_parquet(str(file))
        table = pq.read_table(file)
        assert table.num_rows == 4
        assert table.column("reelle").null_count == 1
        assert table.column("cout").type.scale == 2
        summary = db.execute("""
            SELECT count(DISTINCT id), sum(cout)
            FROM read_parquet(?)
        """, [str(file)]).fetchone()
        assert summary == (4, Decimal("37.00"))

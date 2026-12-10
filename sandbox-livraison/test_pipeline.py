from pathlib import Path

import duckdb

from pipeline import read_csv


def test_raw_csv_preserves_unreadable_cost(tmp_path: Path) -> None:
    """Vérifie que la lecture brute permet de retrouver une valeur à rejeter."""
    # Arrange
    path = tmp_path / "deliveries.csv"
    path.write_text("delivery_id,cost_chf\nL000001,unreadable\n", encoding="utf-8")

    # Act
    with duckdb.connect(":memory:") as db:
        read_csv(db, "deliveries_raw", path)
        result = db.sql("SELECT cost_chf FROM deliveries_raw").fetchall()

    # Assert
    assert result == [("unreadable",)]

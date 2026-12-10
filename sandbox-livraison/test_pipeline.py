from pathlib import Path

import duckdb

from pipeline import read_csv


def test_raw_csv_preserves_unreadable_cost(tmp_path: Path) -> None:
    """Vérifie que la lecture brute permet de retrouver une valeur à rejeter."""
    # Arrange
    path = tmp_path / "livraisons.csv"
    path.write_text("livraison_id,cout_chf\nL000001,illisible\n", encoding="utf-8")

    # Act
    with duckdb.connect(":memory:") as db:
        read_csv(db, "livraisons_raw", path)
        result = db.sql("SELECT cout_chf FROM livraisons_raw").fetchall()

    # Assert
    assert result == [("illisible",)]

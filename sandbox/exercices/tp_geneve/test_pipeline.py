from pathlib import Path

import duckdb

from pipeline import lire_csv


def test_lecture_brute_conserve_un_cout_illisible(tmp_path: Path) -> None:
    """Vérifie que la lecture brute permet de retrouver une valeur à rejeter."""
    # Arrange
    chemin = tmp_path / "livraisons.csv"
    chemin.write_text("livraison_id,cout_chf\nL000001,illisible\n", encoding="utf-8")

    # Act
    with duckdb.connect(":memory:") as db:
        lire_csv(db, "livraisons_raw", chemin)
        resultat = db.sql("SELECT cout_chf FROM livraisons_raw").fetchall()

    # Assert
    assert resultat == [("illisible",)]

"""Depuis etl_00, lancer python -m pytest -v test_compteur.py."""

import duckdb
import pandas as pd

from compteur import DEBIT_SQL, measure_intervals


# tester le type ... 


def test_global_flow() -> None:
    """Vérifie les deux calculs de débit à partir des intervalles chargés."""
    # Arrange
    readings = pd.read_csv("/atelier/data/water_readings.csv")
    intervals = measure_intervals(readings)

    with duckdb.connect(":memory:") as db:
        # db.execute("CREATE TABLE water_intervals AS SELECT * FROM intervals")
        db.register("water_intervals", intervals)
        # Act
        result = db.sql(DEBIT_SQL).fetchone()

    # Assert
    assert result == (3.75, 4.5)


def test_stationary_meter() -> None:
    """Vérifie qu’un compteur à l’arrêt donne un volume et un débit nuls."""
    # Arrange
    readings = pd.DataFrame({"minute": [0, 5], "meter_liters": [200, 200]})

    # Act
    intervals = measure_intervals(readings)

    # Assert
    assert intervals["liters"].tolist() == [0]
    assert intervals["liters_per_minute"].tolist() == [0]

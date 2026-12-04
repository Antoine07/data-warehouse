from pathlib import Path

import duckdb
import pandas as pd


def measure_intervals(readings):
    """Chaque ligne du résultat décrit la période entre deux relevés du compteur."""
    readings = readings.sort_values("minute")
    intervals = pd.DataFrame()
    intervals["end_minute"] = readings["minute"]
    intervals["minutes"] = readings["minute"].diff()
    intervals["liters"] = readings["meter_liters"].diff()

    # Le premier relevé sert de point de départ.
    intervals = intervals.iloc[1:].copy()
    intervals["liters_per_minute"] = intervals["liters"] / intervals["minutes"]
    return intervals


if __name__ == "__main__":
    readings = pd.read_csv(Path(__file__).resolve().parents[3] / "data" / "water_readings.csv")
    intervals = measure_intervals(readings)

    with duckdb.connect() as db:
        db.execute("CREATE TABLE water_intervals AS SELECT * FROM intervals")
        db.sql("SELECT * FROM water_intervals ORDER BY end_minute").show()
        # Ajoutez ici la requête qui calcule le débit sur toute la période.

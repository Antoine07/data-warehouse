"""Lance les tests et le pipeline du compteur d'eau depuis etl_00."""

import duckdb
import pandas as pd
import pytest

def measure_intervals(readings: pd.DataFrame) -> pd.DataFrame:
    """Calcule la durée, le volume et le débit entre deux relevés."""
    readings = readings.sort_values("minute")
    intervals = pd.DataFrame()
    intervals["end_minute"] = readings["minute"]

    # diff() soustrait le relevé précédent pour obtenir la durée et le volume.
    intervals["minutes"] = readings["minute"].diff()
    intervals["liters"] = readings["meter_liters"].diff()

    # Le premier relevé sert de point de départ.
    intervals = intervals.iloc[1:].copy()
    intervals["liters_per_minute"] = intervals["liters"] / intervals["minutes"]
    
    return intervals


# Le débit global tient compte des durées. AVG donne le même poids aux intervalles.
DEBIT_SQL = """
    SELECT SUM(liters) / SUM(minutes) AS debit_global,
           AVG(liters_per_minute) AS moyenne_des_debits
    FROM water_intervals
"""

if __name__ == "__main__":
    # Lancer les tests du dossier avant de traiter les relevés.
    status = pytest.main(["-q", "test_compteur.py"])
    if status != 0:
        raise SystemExit(status)

    # 1. Extraire les relevés.
    readings = pd.read_csv("/atelier/data/water_readings.csv")

    # 2. Transformer les relevés en intervalles avec pandas.
    intervals = measure_intervals(readings)

    # 3. Charger les intervalles dans DuckDB et comparer les débits.
    with duckdb.connect(":memory:") as db:
        # db.execute("CREATE TABLE water_intervals AS SELECT * FROM intervals")
        # On peut utiliser la syntaxe classique déjà vu en cours pour enregistrer les données d'une table
        db.register("water_intervals", intervals)
        db.sql("SELECT * FROM intervals").show()
        db.sql("SELECT * FROM water_intervals ORDER BY end_minute").show()
        db.sql(DEBIT_SQL).show()
       
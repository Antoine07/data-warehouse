from pathlib import Path

import duckdb
import pandas as pd


def price_scenarios(prices):
    """Construire une ligne par prix proposé, en euros."""
    scenarios = prices.copy()
    scenarios["demand"] = 100 - 2 * scenarios["price"]
    # Calculez revenue puis normalized_revenue pour les prix de ce lot.
    return scenarios


if __name__ == "__main__":
    prices = pd.read_csv(Path(__file__).resolve().parents[3] / "data" / "prices.csv")
    scenarios = price_scenarios(prices)

    with duckdb.connect() as db:
        db.execute("CREATE TABLE offers AS SELECT * FROM scenarios")
        db.sql("SELECT * FROM offers ORDER BY price").show()
        # Retrouvez tous les prix qui maximisent le chiffre d’affaires.

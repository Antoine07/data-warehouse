"""Load the exercise data into DuckDB and display the query result."""
import argparse
from pathlib import Path

import duckdb


def open_database(database=":memory:"):
    directory = Path(__file__).resolve().parent
    # Docker mounts data under /atelier; the checkout stores it under sandbox.
    csv = directory.parent / "data" / "deliveries.csv"
    if not csv.is_file():
        csv = directory.parents[1] / "data" / "deliveries.csv"
    db = duckdb.connect(str(database))
    try:
        db.begin()
        db.read_csv(str(csv), all_varchar=True).create_view("brut", replace=True)
        db.execute("""
            CREATE OR REPLACE TABLE registre (
                id VARCHAR PRIMARY KEY, tournee VARCHAR, statut VARCHAR,
                promise TIME, reelle TIME, cout DECIMAL(9,2)
            );
            INSERT INTO registre VALUES
                ('L001', 'T-A', 'LIVREE',  '09:00', '08:55', 12.40),
                ('L002', 'T-A', 'LIVREE',  '09:30', '09:40', 15.10),
                ('L003', 'T-B', 'LIVREE',  '10:00', '10:00',  9.50),
                ('L004', 'T-B', 'ANNULEE', '11:00', NULL,     0.00);
            CREATE OR REPLACE TABLE traces (id VARCHAR PRIMARY KEY, distance_m INTEGER);
            INSERT INTO traces VALUES ('L001', 3200), ('L002', 4700);
        """)
        db.commit()
    except duckdb.Error:
        db.close()
        raise
    return db


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", type=Path)
    file = parser.parse_args().query
    with open_database() as connection:
        result = connection.sql(file.read_text(encoding="utf-8"))
        if result is None:
            parser.exit(1, "Complétez le fichier avec une requête SELECT.\n")
        result.show()

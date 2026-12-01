"""Read both exports and load allocated costs into the exercise database."""
import csv
from pathlib import Path

import duckdb

from cost_allocation import allocate_cost


DATA_DIR = Path(__file__).resolve().parent


def read_csv(name):
    with (DATA_DIR / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def main():
    # The exercise contains one accounting entry for a single route.
    accounting_entry, = read_csv("accounting_entries.csv")
    route = accounting_entry["tournee_id"]
    parcels = {
        row["livraison_id"]: (int(row["poids"]), row["unite"])
        for row in read_csv("parcels.csv")
        if row["tournee_id"] == route
    }
    total = int(accounting_entry["total_centimes"])
    allocated_costs = allocate_cost(parcels, total, int(accounting_entry["fixe_centimes"]))
    if allocated_costs.keys() != parcels.keys() or sum(allocated_costs.values()) != total:
        raise ValueError("Vérifiez les identifiants de livraison et le total attribué.")

    with duckdb.connect(str(DATA_DIR / "costs.duckdb")) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS fait_livraison (
                tournee_id VARCHAR, livraison_id VARCHAR, cout_centimes INTEGER NOT NULL,
                PRIMARY KEY (tournee_id, livraison_id)
            )
        """)
        db.begin()
        try:
            db.execute("DELETE FROM fait_livraison WHERE tournee_id = ?", [route])
            db.executemany("INSERT INTO fait_livraison VALUES (?, ?, ?)", [
                (route, delivery_id, cost) for delivery_id, cost in allocated_costs.items()
            ])
            db.commit()
        except Exception:
            db.rollback()
            raise
        db.sql("SELECT * FROM fait_livraison ORDER BY tournee_id, livraison_id").show()


if __name__ == "__main__":
    main()

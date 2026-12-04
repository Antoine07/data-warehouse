"""Lire les CSV avec pandas et charger le DataFrame de répartition dans DuckDB."""
from pathlib import Path

import duckdb
import pandas as pd

from cost_allocation import allocate_cost


DATA_DIR = Path(__file__).resolve().parents[3] / "data"
DB_PATH = Path(__file__).with_name("costs.duckdb")


def read_batch(route_id=None):
    entries = pd.read_csv(DATA_DIR / "allocation_entries.csv")
    if route_id is not None:
        entries = entries.loc[entries["tournee_id"] == route_id]
    if len(entries) != 1:
        raise ValueError("Sélectionnez une tournée avec une seule écriture comptable.")

    entry = entries.iloc[0]
    parcels = pd.read_csv(DATA_DIR / "parcels.csv")
    route_parcels = parcels.loc[parcels["tournee_id"] == entry["tournee_id"]]
    return entry, route_parcels.copy()


def load_costs(allocation, entry, db_path=DB_PATH):
    """Replace this route in DuckDB using the DataFrame already checked in the notebook."""
    route = entry["tournee_id"]
    if allocation.empty or not allocation["tournee_id"].isin([route]).all():
        raise ValueError("Le tableau doit contenir uniquement les livraisons de la tournée.")
    costs = allocation["total_cents"]
    if costs.isna().any() or (costs % 1 != 0).any() or costs.sum() != entry["total_centimes"]:
        raise ValueError("Vérifiez les coûts en centimes et le total de la tournée.")

    with duckdb.connect(str(db_path)) as db:
        db.register("batch", allocation)
        db.begin()
        try:
            db.execute("""
                CREATE TABLE IF NOT EXISTS fait_livraison (
                    tournee_id VARCHAR, livraison_id VARCHAR, cout_centimes INTEGER NOT NULL,
                    PRIMARY KEY (tournee_id, livraison_id)
                )
            """)
            db.execute("DELETE FROM fait_livraison WHERE tournee_id = ?", [route])
            db.execute("""
                INSERT INTO fait_livraison (tournee_id, livraison_id, cout_centimes)
                SELECT tournee_id, livraison_id, total_cents FROM batch
            """)
            result = db.execute("""
                SELECT tournee_id, livraison_id, cout_centimes FROM fait_livraison
                WHERE tournee_id = ? ORDER BY livraison_id
            """, [route]).df()
            db.commit()
        except Exception:
            db.rollback()
            raise
    return result


def main():
    entry, parcels = read_batch()
    allocation = allocate_cost(parcels, entry["total_centimes"], entry["fixe_centimes"])
    print(load_costs(allocation, entry).to_string(index=False))


if __name__ == "__main__":
    main()

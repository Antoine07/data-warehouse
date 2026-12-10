from os import environ
from pathlib import Path

import duckdb
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


DATA_DIR = Path(__file__).parent / "data"
EXTRACTS_DIR = DATA_DIR / "extraits"
BATCH_ID = "geneva-2026-12-10"
OBSERVED_AT = "2026-12-10T12:00:00+01:00"


def read_csv(db: duckdb.DuckDBPyConnection, name: str, path: Path) -> None:
    """Expose un CSV brut sans convertir ses valeurs en nombres ou en dates."""
    db.read_csv(str(path), all_varchar=True).create_view(name)


def open_sources(db: duckdb.DuckDBPyConnection) -> None:
    read_csv(db, "deliveries_raw", DATA_DIR / "deliveries.csv")
    read_csv(db, "tracking_raw", DATA_DIR / "tracking_events.csv")
    db.read_json(str(EXTRACTS_DIR / "zones.json")).create_view("zones_raw")
    db.read_json(str(EXTRACTS_DIR / "routes.json")).create_view("routes_raw")


def connect_postgres() -> Engine:
    return create_engine(environ["DATABASE_URL"])


if __name__ == "__main__":
    with duckdb.connect(":memory:") as db:
        open_sources(db)
        db.sql("SELECT * FROM deliveries_raw LIMIT 5").show()
        db.sql("SELECT * FROM tracking_raw LIMIT 5").show()

        # Ajoutez ici les étapes de transformation, puis le chargement.

    with connect_postgres().connect() as connection:
        print("Base PostgreSQL", connection.execute(text("SELECT current_database()")).scalar_one())

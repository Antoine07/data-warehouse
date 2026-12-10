from os import environ
from pathlib import Path

import duckdb
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


DONNEES = Path("/atelier/data/tp_geneve")
LOT_ID = "geneve-2026-12-10"
OBSERVE_LE = "2026-12-10T12:00:00+01:00"


def lire_csv(db: duckdb.DuckDBPyConnection, nom: str, chemin: Path) -> None:
    """Expose un CSV brut sans convertir ses valeurs en nombres ou en dates."""
    db.read_csv(str(chemin), all_varchar=True).create_view(nom)


def ouvrir_sources(db: duckdb.DuckDBPyConnection) -> None:
    lire_csv(db, "livraisons_raw", DONNEES / "livraisons.csv")
    lire_csv(db, "suivi_raw", DONNEES / "suivi_colis.csv")
    db.read_json(str(DONNEES / "extraits" / "zones.json")).create_view("zones_raw")
    db.read_json(str(DONNEES / "extraits" / "tournees.json")).create_view("tournees_raw")


def connecter_postgres() -> Engine:
    return create_engine(environ["DATABASE_URL"])


if __name__ == "__main__":
    with duckdb.connect(":memory:") as db:
        ouvrir_sources(db)
        db.sql("SELECT * FROM livraisons_raw LIMIT 5").show()
        db.sql("SELECT * FROM suivi_raw LIMIT 5").show()

        # Ajoutez ici les étapes de transformation, puis le chargement.

    with connecter_postgres().connect() as connexion:
        print("Base PostgreSQL", connexion.execute(text("SELECT current_database()")).scalar_one())

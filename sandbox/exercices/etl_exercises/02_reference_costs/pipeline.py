"""Compare the sources, load the batch and display the two reports."""
import argparse
from pathlib import Path

import duckdb


EXERCISE = Path(__file__).resolve().parent
DATA_DIR = EXERCISE.parents[2] / "data"
DB_PATH = EXERCISE / "reference.duckdb"


def open_sources(db):
    db.read_csv(str(DATA_DIR / "delivery_manifest.csv")).create_view("exploitation")
    db.read_csv(str(DATA_DIR / "reference_entries.csv")).create_view("comptabilite")


def compare_sources(db):
    print("Exploitation · estimation de la journée (centimes)")
    db.sql("SELECT sum(estimation_ct) AS estimation_ct FROM exploitation").show()
    print("Comptabilité · somme des écritures validées, toutes révisions confondues (centimes)")
    db.sql("""
        SELECT sum(montant_ct) AS ecritures_ct
        FROM comptabilite WHERE statut = 'VALIDEE'
    """).show()


def load_reference_table(db):
    sql = (EXERCISE / "reconcile_costs.sql").read_text(encoding="utf-8")
    if not any(line.strip() and not line.lstrip().startswith("--") for line in sql.splitlines()):
        raise SystemExit("Complétez reconcile_costs.sql avant le chargement.")
    db.begin()
    try:
        db.execute("""
            CREATE OR REPLACE TABLE couts_reference (
                livraison_id VARCHAR PRIMARY KEY, tournee_id VARCHAR NOT NULL,
                cout_valide_ct INTEGER, piece_id VARCHAR,
                CHECK ((cout_valide_ct IS NULL) = (piece_id IS NULL))
            )
        """)
        db.execute("INSERT INTO couts_reference " + sql)
        missing = db.sql("""
            SELECT livraison_id, tournee_id FROM exploitation
            EXCEPT SELECT livraison_id, tournee_id FROM couts_reference
        """).fetchall()
        extra = db.sql("""
            SELECT livraison_id, tournee_id FROM couts_reference
            EXCEPT SELECT livraison_id, tournee_id FROM exploitation
        """).fetchall()
        if missing or extra:
            raise ValueError(f"Vérifiez les livraisons et les tournées : manquantes {missing}, en trop {extra}")
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.sql("SELECT * FROM couts_reference ORDER BY livraison_id").show()


def show_reports(db):
    print("Direction · journée")
    db.sql("""
        SELECT sum(cout_valide_ct) AS total_valide_ct,
               count(*) - count(cout_valide_ct) AS en_attente
        FROM couts_reference
    """).show()
    print("Exploitation · par tournée")
    db.sql("""
        SELECT tournee_id, sum(cout_valide_ct) AS total_valide_ct,
               count(*) - count(cout_valide_ct) AS en_attente
        FROM couts_reference GROUP BY tournee_id ORDER BY tournee_id
    """).show()


def run(action):
    if action == "sources":
        with duckdb.connect() as db:
            open_sources(db)
            compare_sources(db)
    elif action in ("load", "charger"):
        with duckdb.connect(str(DB_PATH)) as db:
            open_sources(db)
            load_reference_table(db)
    elif action in ("reports", "rapports"):
        if not DB_PATH.exists():
            raise SystemExit("Chargez la référence avant de consulter les rapports.")
        with duckdb.connect(str(DB_PATH), read_only=True) as db:
            show_reports(db)
    else:
        raise ValueError(f"Action inconnue : {action}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("sources", "load", "reports", "charger", "rapports"))
    run(parser.parse_args().action)

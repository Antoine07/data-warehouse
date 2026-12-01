"""Comparer les sources, charger le lot complet et consulter les deux rapports."""
import argparse
from pathlib import Path

import duckdb


DOSSIER = Path(__file__).resolve().parent
BASE = DOSSIER / "reference.duckdb"


def ouvrir_sources(db):
    for nom in ("exploitation", "comptabilite"):
        db.read_csv(str(DOSSIER / f"{nom}.csv")).create_view(nom)


def comparer_sources(db):
    print("Exploitation · estimation de la journée (centimes)")
    db.sql("SELECT sum(estimation_ct) AS estimation_ct FROM exploitation").show()
    print("Comptabilité · somme des écritures validées, toutes révisions confondues (centimes)")
    db.sql("""
        SELECT sum(montant_ct) AS ecritures_ct
        FROM comptabilite WHERE statut = 'VALIDEE'
    """).show()


def charger(db):
    sql = (DOSSIER / "transformer.sql").read_text(encoding="utf-8")
    if not any(l.strip() and not l.lstrip().startswith("--") for l in sql.splitlines()):
        raise SystemExit("Complétez transformer.sql avant le chargement.")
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
        ecarts = db.sql("""
            SELECT livraison_id, tournee_id FROM exploitation
            EXCEPT SELECT livraison_id, tournee_id FROM couts_reference
        """).fetchall()
        surplus = db.sql("""
            SELECT livraison_id, tournee_id FROM couts_reference
            EXCEPT SELECT livraison_id, tournee_id FROM exploitation
        """).fetchall()
        if ecarts or surplus:
            raise ValueError(f"Vérifiez les livraisons et les tournées : manquantes {ecarts}, en trop {surplus}")
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.sql("SELECT * FROM couts_reference ORDER BY livraison_id").show()


def rapports(db):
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("sources", "charger", "rapports"))
    action = parser.parse_args().action
    if action == "rapports" and not BASE.exists():
        parser.exit(1, "Exécutez d’abord python atelier.py charger.\n")
    with duckdb.connect(":memory:" if action == "sources" else str(BASE),
                        read_only=action == "rapports") as connexion:
        if action == "rapports":
            rapports(connexion)
        else:
            ouvrir_sources(connexion)
            if action == "sources":
                comparer_sources(connexion)
            else:
                charger(connexion)

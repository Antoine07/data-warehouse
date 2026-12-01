"""Lire les deux exports et charger les coûts calculés dans la base de l'exercice."""
import csv
from pathlib import Path

import duckdb

from repartition import repartir_cout


DOSSIER = Path(__file__).resolve().parent


def lire_csv(nom):
    with (DOSSIER / nom).open(encoding="utf-8", newline="") as fichier:
        return list(csv.DictReader(fichier))


def main():
    # L'extrait comptable de cet exercice porte sur une seule tournée.
    compta, = lire_csv("comptabilite.csv")
    tournee = compta["tournee_id"]
    colis = {
        ligne["livraison_id"]: (int(ligne["poids"]), ligne["unite"])
        for ligne in lire_csv("colis.csv")
        if ligne["tournee_id"] == tournee
    }
    total = int(compta["total_centimes"])
    couts = repartir_cout(colis, total, int(compta["fixe_centimes"]))
    if couts.keys() != colis.keys() or sum(couts.values()) != total:
        raise ValueError("Vérifiez les identifiants de livraison et le total attribué.")

    with duckdb.connect(str(DOSSIER / "couts.duckdb")) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS fait_livraison (
                tournee_id VARCHAR, livraison_id VARCHAR, cout_centimes INTEGER NOT NULL,
                PRIMARY KEY (tournee_id, livraison_id)
            )
        """)
        db.begin()
        try:
            db.execute("DELETE FROM fait_livraison WHERE tournee_id = ?", [tournee])
            db.executemany("INSERT INTO fait_livraison VALUES (?, ?, ?)", [
                (tournee, livraison, cout) for livraison, cout in couts.items()
            ])
            db.commit()
        except Exception:
            db.rollback()
            raise
        db.sql("SELECT * FROM fait_livraison ORDER BY tournee_id, livraison_id").show()


if __name__ == "__main__":
    main()

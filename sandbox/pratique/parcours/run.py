"""Lancer une étape depuis le terminal de JupyterLab."""
import os
import runpy
import sys
from pathlib import Path

import duckdb
import pandas as pd
import pytest
from sqlalchemy import create_engine

ROOT = Path(__file__).resolve().parent
WORK = ROOT
DB = WORK / "transport.duckdb"
CSV = ROOT.parent / "data" / "deliveries.csv"
if not CSV.exists():
    CSV = ROOT.parents[1] / "data" / "deliveries.csv"


def load_references(db):
    engine = create_engine(os.environ["DATABASE_URL"])
    try:
        with engine.connect() as connection:
            for source, target in [("trajets", "trips"), ("chauffeurs", "drivers"),
                                   ("vehicules", "vehicles"), ("zones", "zones")]:
                rows = pd.read_sql(f"SELECT * FROM sources.{source}", connection)
                db.register("source_rows", rows)
                db.execute(f"CREATE OR REPLACE TABLE raw.{target} AS FROM source_rows")
                db.unregister("source_rows")
    finally:
        engine.dispose()


def run_step(number):
    folder = next(WORK.glob(f"{number:02d}_*"))
    if number == 11:
        if pytest.main(["-q", str(folder / "test_pipeline.py")]) != 0:
            raise RuntimeError("Contrôles en échec, rapport suspendu.")
        return
    if number == 12:
        runpy.run_path(str(folder / "flow.py"))["run"](run_step)
        return

    with duckdb.connect(str(DB)) as db:
        for schema in ["raw", "staging", "warehouse", "mart"]:
            db.execute(f"CREATE SCHEMA IF NOT EXISTS {schema}")
        if number <= 2:
            runpy.run_path(str(folder / "task.py"))["build"](db)
            return
        if number == 4:
            load_references(db)
            db.read_csv(str(CSV), all_varchar=True).create_view("source_file")
        sql = (folder / "task.sql").read_text()
        result = db.sql(sql)
        if result is not None:
            result.show()


if __name__ == "__main__":
    run_step(int(sys.argv[1]))

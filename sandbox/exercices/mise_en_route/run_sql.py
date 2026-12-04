"""Lancer une requête sur les ventes et le catalogue du TP."""
from pathlib import Path
import sys

import duckdb


DATA_DIR = Path(__file__).resolve().parents[2] / "data"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Exemple : python run_sql.py 03_explore_sales/query.sql")
    query = Path(sys.argv[1]).read_text(encoding="utf-8")
    with duckdb.connect() as db:
        db.read_csv(str(DATA_DIR / "pipeline_sales.csv")).create_view("sales")
        db.read_csv(str(DATA_DIR / "pipeline_products.csv")).create_view("products")
        db.sql(query).show()

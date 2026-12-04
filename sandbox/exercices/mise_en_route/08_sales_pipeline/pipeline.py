from pathlib import Path

import duckdb
import pandas as pd


DATA_DIR = Path(__file__).resolve().parents[3] / "data"


def clean(sales):
    sales = sales.drop_duplicates().copy()
    sales["discount"] = sales["discount"].fillna(0)
    return sales


def validate(sales):
    valid = (
        (sales["quantity"] > 0)
        & (sales["price"] > 0)
        & sales["discount"].between(0, 1)
    )
    return sales.loc[valid].copy()


def enrich(sales, products):
    return sales.merge(products, on="product_id", how="inner", validate="many_to_one")


def transform(sales):
    sales = sales.copy()
    sales["revenue"] = sales["quantity"] * sales["price"] * (1 - sales["discount"])
    return sales


def aggregate(sales):
    return sales.groupby("category", as_index=False)["revenue"].sum()


def pipeline(sales, products):
    sales = clean(sales)
    sales = validate(sales)
    sales = enrich(sales, products)
    sales = transform(sales)
    return aggregate(sales)


def load(db, totals):
    db.execute("CREATE OR REPLACE TABLE category_revenue AS SELECT * FROM totals")


if __name__ == "__main__":
    sales = pd.read_csv(DATA_DIR / "pipeline_sales.csv")
    products = pd.read_csv(DATA_DIR / "pipeline_products.csv")
    totals = pipeline(sales, products)

    with duckdb.connect() as db:
        load(db, totals)
        db.sql("SELECT * FROM category_revenue ORDER BY category").show()
        db.sql("SELECT SUM(revenue) AS total_revenue FROM category_revenue").show()

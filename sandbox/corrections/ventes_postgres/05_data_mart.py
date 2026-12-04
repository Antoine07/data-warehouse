from os import environ

import pandas as pd
from sqlalchemy import Numeric, create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql(
    "SELECT sale_id, product, quantity, net_amount FROM atelier_ventes.fact_sales",
    engine,
)

# Chaque groupe produit une ligne dans le data mart.
mart = sales.groupby("product", as_index=False).agg(
    revenue=("net_amount", "sum"),
    sales_count=("sale_id", "count"),
    units=("quantity", "sum"),
)
mart["average_sale"] = (mart["revenue"] / mart["sales_count"]).round(2)

mart.to_sql(
    "mart_products",
    engine,
    schema="atelier_ventes",
    if_exists="replace",
    index=False,
    dtype={"revenue": Numeric(12, 2), "average_sale": Numeric(12, 2)},
)
print(mart.sort_values("revenue", ascending=False).to_string(index=False))

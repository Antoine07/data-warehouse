from os import environ

import pandas as pd
from sqlalchemy import Numeric, create_engine, text

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_csv("data/ventes_atelier_postgres.csv")

# Garder le masque avant de remplacer les remises absentes.
sales["discount_missing"] = sales["discount"].isna()
print("Remises absentes", sales.loc[sales["discount_missing"], "sale_id"].tolist())
sales["discount"] = sales["discount"].fillna(0)

# Une remise de 20 % laisse 80 % du montant brut.
sales["net_amount"] = (
    sales["quantity"] * sales["price"] * (1 - sales["discount"])
).round(2)

with engine.begin() as connection:
    connection.execute(text("CREATE SCHEMA IF NOT EXISTS atelier_ventes"))
    sales.to_sql(
        "fact_sales",
        connection,
        schema="atelier_ventes",
        if_exists="replace",
        index=False,
        dtype={"net_amount": Numeric(12, 2)},
    )

loaded = pd.read_sql("SELECT * FROM atelier_ventes.fact_sales ORDER BY sale_id", engine)
print(loaded.to_string(index=False))
print(f"Total net = {loaded['net_amount'].sum():.2f} €")

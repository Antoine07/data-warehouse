from os import environ

import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql("SELECT quantity, price FROM atelier_ventes.fact_sales", engine)

# Une voix par ligne, puis une voix par unité vendue.
mean_price = sales["price"].mean()
units = sales["quantity"].sum()
gross_sales = (sales["quantity"] * sales["price"]).sum()
weighted_price = gross_sales / units

print(f"Prix moyen par ligne = {mean_price:.2f} €")
print(f"Prix moyen par unité avant remise = {weighted_price:.2f} €")

from os import environ

import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql(
    "SELECT sale_id, product, quantity, net_amount FROM atelier_ventes.fact_sales",
    engine,
)

# Agrégez les faits et enregistrez le data mart par produit.
raise NotImplementedError("Complétez les agrégations et le chargement du data mart.")

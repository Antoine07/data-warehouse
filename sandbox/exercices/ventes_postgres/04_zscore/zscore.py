from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql(
    "SELECT sale_id, net_amount FROM atelier_ventes.fact_sales ORDER BY sale_id",
    engine,
)

# Calculez les scores, comparez les seuils et tracez le graphique.
raise NotImplementedError("Complétez la standardisation et le repérage des ventes.")

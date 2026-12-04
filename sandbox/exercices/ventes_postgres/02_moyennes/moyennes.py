from os import environ

import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql("SELECT quantity, price FROM atelier_ventes.fact_sales", engine)

# Comparez la moyenne par ligne et la moyenne par unité.
raise NotImplementedError("Complétez le calcul des deux prix moyens.")

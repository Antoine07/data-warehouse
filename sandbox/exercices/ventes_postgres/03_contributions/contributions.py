from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql("SELECT product, net_amount FROM atelier_ventes.fact_sales", engine)

# Calculez les contributions et tracez les barres avec Matplotlib.
raise NotImplementedError("Complétez le calcul et la visualisation des contributions.")

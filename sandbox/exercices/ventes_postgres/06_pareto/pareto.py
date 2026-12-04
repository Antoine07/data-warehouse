from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
mart = pd.read_sql("SELECT product, revenue FROM atelier_ventes.mart_products", engine)

# Classez les produits, calculez le cumul et tracez les deux séries.
raise NotImplementedError("Complétez le calcul cumulatif et le diagramme de Pareto.")

from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql("SELECT product, net_amount FROM atelier_ventes.fact_sales", engine)

# Calculez les statistiques par produit et enregistrez le data mart.
raise NotImplementedError("Complétez le coefficient de variation et sa visualisation.")

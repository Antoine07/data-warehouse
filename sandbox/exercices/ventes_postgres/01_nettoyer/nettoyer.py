from os import environ

import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_csv("/atelier/data/ventes_atelier_postgres.csv")

# Repérez les remises manquantes avant de les remplacer.
# Calculez le montant net de chaque ligne.

with engine.begin() as connection:
    connection.execute(text("CREATE SCHEMA IF NOT EXISTS atelier_ventes"))
    # Enregistrez les ventes dans atelier_ventes.fact_sales.
    raise NotImplementedError("Complétez le nettoyage et le chargement.")

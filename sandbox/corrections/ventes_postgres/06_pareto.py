from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
mart = pd.read_sql("SELECT product, revenue FROM atelier_ventes.mart_products", engine)

mart = mart.sort_values(["revenue", "product"], ascending=[False, True])
total = mart["revenue"].sum()
if total <= 0:
    raise ValueError("Le chiffre d’affaires total doit être positif.")

mart["cumulative"] = mart["revenue"].cumsum()
mart["percentage"] = mart["cumulative"] / total * 100

# Garder le produit qui fait atteindre ou dépasser le seuil.
before_product = mart["percentage"].shift(fill_value=0)
selected = mart.loc[before_product < 80, "product"].tolist()
print(mart.to_string(index=False))
print("Produits nécessaires pour 80 %", selected)

fig, ax = plt.subplots(figsize=(6.1, 3.5), layout="constrained")
ax.bar(mart["product"], mart["revenue"], color="#15598d", alpha=0.8)
ax.set(xlabel="Produit", ylabel="Chiffre d’affaires net (€)")

ax2 = ax.twinx()
ax2.plot(mart["product"], mart["percentage"], color="#a34a24", marker="o")
ax2.axhline(80, color="#a34a24", linestyle="--")
ax2.set(ylabel="Contribution cumulée (%)", ylim=(0, 108))
plt.show()

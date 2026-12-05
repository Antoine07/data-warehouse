from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])

mart = pd.read_sql(
    "SELECT product, revenue FROM atelier_ventes.mart_products",
    engine
)

# Trier les produits par chiffre d'affaires décroissant
mart = mart.sort_values("revenue", ascending=False)

# Calculer le chiffre d'affaires total
total = mart["revenue"].sum()

if total <= 0:
    raise ValueError("Le chiffre d'affaires total doit être positif.")

# Calculer les contributions cumulées
mart["cumulative"] = mart["revenue"].cumsum()
mart["percentage"] = mart["cumulative"] / total * 100

# Sélectionner les produits jusqu'à atteindre 80 %
selected = []

for _, row in mart.iterrows():
    selected.append(row["product"])

    if row["percentage"] >= 80:
        break

print(mart.to_string(index=False))
print("Produits nécessaires pour 80 %", selected)

# Graphique de Pareto
fig, ax = plt.subplots(figsize=(6.1, 3.5), layout="constrained")

ax.bar(mart["product"], mart["revenue"])
ax.set(xlabel="Produit", ylabel="Chiffre d'affaires (€)")

ax2 = ax.twinx()
ax2.plot(mart["product"], mart["percentage"], marker="o", color="red")
ax2.axhline(80, linestyle="--", color="red")
ax2.set(ylabel="Contribution cumulée (%)", ylim=(0, 108))

plt.show()
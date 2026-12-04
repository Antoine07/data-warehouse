from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql("SELECT product, net_amount FROM atelier_ventes.fact_sales", engine)

revenue = sales.groupby("product")["net_amount"].sum().sort_values(ascending=False)
share = revenue / revenue.sum()
print(share.mul(100).round(2).to_string())
print(f"Somme des contributions = {share.sum():.0%}")

# Les plus fortes contributions apparaissent en haut du graphique.
percentages = share.sort_values().mul(100)
fig, ax = plt.subplots(figsize=(6.1, 3.1), layout="constrained")
bars = ax.barh(percentages.index, percentages, color="#15598d")
labels = [f"{value:.2f}".replace(".", ",") + " %" for value in percentages]
ax.bar_label(bars, labels=labels, padding=5)
ax.set(xlabel="Part du chiffre d’affaires (%)", xlim=(0, 100))
ax.set_axisbelow(True)
ax.grid(axis="x", alpha=0.2)
plt.show()

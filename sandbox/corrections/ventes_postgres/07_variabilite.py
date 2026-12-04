from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql("SELECT product, net_amount FROM atelier_ventes.fact_sales", engine)

# std utilise l’écart-type échantillonnal. Une vente seule donne NaN.
stats = sales.groupby("product", as_index=False).agg(
    mean=("net_amount", "mean"),
    std=("net_amount", "std"),
    count=("net_amount", "count"),
)
stats["cv"] = stats["std"] / stats["mean"].where(stats["mean"] > 0)
print(stats.sort_values("cv", ascending=False).to_string(index=False, na_rep="indéfini"))

# pandas écrit les coefficients indéfinis comme NULL dans PostgreSQL.
stats.to_sql(
    "mart_variability", engine, schema="atelier_ventes", if_exists="replace", index=False,
)

defined = stats.dropna(subset=["cv"]).sort_values("cv")
labels = [f"{product} (n={count})" for product, count in zip(defined["product"], defined["count"])]
percentages = defined["cv"] * 100
fig, ax = plt.subplots(figsize=(6.1, 2.8), layout="constrained")
bars = ax.barh(labels, percentages, color="#15598d")
values = [f"{value:.2f}".replace(".", ",") + " %" for value in percentages]
ax.bar_label(bars, labels=values, padding=5)
ax.set(xlabel="Coefficient de variation (%)", xlim=(0, 100))
ax.set_axisbelow(True)
ax.grid(axis="x", alpha=0.2)
plt.show()

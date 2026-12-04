from os import environ

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(environ["DATABASE_URL"])
sales = pd.read_sql(
    "SELECT sale_id, net_amount FROM atelier_ventes.fact_sales ORDER BY sale_id",
    engine,
)

# Décrire les six ventes avec l’écart-type de population.
mean = sales["net_amount"].mean()
sigma = sales["net_amount"].std(ddof=0)
scores = (sales["net_amount"] - mean) / sigma if sigma > 0 else float("nan")
sales["z_score"] = scores

threshold = 2
sales["outlier"] = sales["z_score"].abs() > threshold
print(sales.to_string(index=False))
for limit in (threshold, 1.5):
    flagged = sales.loc[sales["z_score"].abs() > limit, "sale_id"].tolist()
    print(f"Seuil {limit}", flagged)

fig, ax = plt.subplots(figsize=(6.1, 3.4), layout="constrained")
ax.scatter(sales["sale_id"], sales["z_score"], color="#15598d", s=56, zorder=3)
ax.axhline(0, color="#82927b", linewidth=1)
for limit in (-threshold, threshold):
    ax.axhline(limit, color="#a34a24", linestyle="--")
ax.set(xlabel="Vente", ylabel="Z-score", ylim=(-2.35, 2.35))
ax.set_yticks([-2, -1, 0, 1, 2])
plt.show()

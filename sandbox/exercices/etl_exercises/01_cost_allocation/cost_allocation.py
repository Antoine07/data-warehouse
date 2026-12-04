"""Répartir le coût d’une tournée entre ses livraisons."""
import pandas as pd


def allocate_cost(parcels, total_cents, fixed_cents):
    """Répartir un seul budget entre les colis déjà sélectionnés."""
    allocation = parcels.copy()
    routes = allocation["tournee_id"].unique()
    if len(routes) != 1 or pd.isna(routes[0]):
        raise ValueError("Sélectionnez les colis de la tournée à traiter.")

    # Mettre tous les poids dans la même unité.
    kg_per_unit = {"kg": 1, "g": 0.001}
    allocation["weight_kg"] = pd.to_numeric(allocation["poids"]) * allocation["unite"].map(kg_per_unit)
    weights = allocation["weight_kg"]
    if weights.isna().any() or (weights <= 0).any():
        raise ValueError("Chaque colis doit avoir un poids positif en g ou en kg.")

    # Partager le fixe à parts égales et le reste en proportion du poids.
    allocation["fixed_cents"] = fixed_cents / len(allocation)
    variable_cents = total_cents - fixed_cents
    allocation["variable_cents"] = variable_cents * weights / weights.sum()

    # Dans l’exercice, chaque part tombe au centime exact.
    for column in ["fixed_cents", "variable_cents"]:
        allocation[column] = allocation[column].round(8).astype("Int64")
    allocation["total_cents"] = allocation["fixed_cents"] + allocation["variable_cents"]
    return allocation

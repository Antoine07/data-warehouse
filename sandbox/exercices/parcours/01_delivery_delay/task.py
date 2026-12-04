import pandas as pd


def build(db):
    deliveries = pd.DataFrame({
        "delivery_id": ["L001", "L002", "L003", "L004"],
        "route_id": ["T-A", "T-A", "T-B", "T-B"],
        "promised": [540, 570, 600, 660],
        "actual": [535, 580, 600, None],
    })
    # Calculez les deux colonnes avant le chargement.
    db.sql("CREATE OR REPLACE TABLE staging.sample AS FROM deliveries")
    print(deliveries)

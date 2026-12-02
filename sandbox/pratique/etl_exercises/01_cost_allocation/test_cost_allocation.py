import pandas as pd

from cost_allocation import allocate_cost


def test_route_cost_allocation():
    parcels = pd.DataFrame({
        "tournee_id": ["T-A", "T-A", "T-A"],
        "livraison_id": ["L001", "L002", "L003"],
        "poids": [2, 3000, 5],
        "unite": ["kg", "g", "kg"],
    })

    allocation = allocate_cost(parcels, total_cents=4800, fixed_cents=1200)
    costs = allocation.set_index("livraison_id")["total_cents"]

    assert costs.index.is_unique
    assert set(costs.index) == set(parcels["livraison_id"])
    assert costs.sum() == 4800
    # Compare each delivery's cost with the amount you calculated by hand.


def test_equal_weights_in_different_units():
    parcels = pd.DataFrame({
        "tournee_id": ["T-X", "T-X"],
        "livraison_id": ["X1", "X2"],
        "poids": [1, 1000],
        "unite": ["kg", "g"],
    })

    allocation = allocate_cost(parcels, total_cents=200, fixed_cents=40)
    assert allocation.set_index("livraison_id")["total_cents"].to_dict() == {"X1": 100, "X2": 100}

from cost_allocation import allocate_cost


def test_route_cost_allocation():
    parcels = {"L001": (2, "kg"), "L002": (3000, "g"), "L003": (5, "kg")}

    allocated_costs = allocate_cost(parcels, total_cents=4800, fixed_cents=1200)

    assert sum(allocated_costs.values()) == 4800
    assert allocated_costs["L001"] == 1120
    # Add the two amounts calculated by hand for L002 and L003.

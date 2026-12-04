import pandas as pd

from pipeline import price_scenarios


def test_demand():
    prices = pd.DataFrame({"price": [10, 20]})
    result = price_scenarios(prices)
    assert result["demand"].tolist() == [80, 60]


# Ajoutez vos tests du chiffre d’affaires et de la normalisation.

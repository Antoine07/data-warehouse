import pandas as pd
import pytest

from pipeline import clean, transform, validate


def test_duplicates():
    sales = pd.DataFrame({"sale_id": ["V01", "V01"], "discount": [0.1, 0.1]})
    assert len(clean(sales)) == 1


def test_missing_discount():
    sales = pd.DataFrame({"discount": [None, 0.2]})
    result = clean(sales)
    assert result["discount"].tolist() == [0, 0.2]


@pytest.mark.parametrize("quantity, price, discount, valid", [
    (2, 100, 0.1, True),
    (-1, 100, 0.1, False),
    (2, -100, 0.1, False),
    (2, 100, 1.5, False),
    (2, 100, -0.1, False),
])
def test_validation(quantity, price, discount, valid):
    sales = pd.DataFrame({"quantity": [quantity], "price": [price], "discount": [discount]})
    assert len(validate(sales)) == int(valid)


@pytest.mark.parametrize("quantity, price, discount, expected", [
    (2, 100, 0.10, 180),
    (3, 50, 0, 150),
    (4, 25, 0.20, 80),
    (1, 100, 1, 0),
])
def test_revenue(quantity, price, discount, expected):
    sales = pd.DataFrame({"quantity": [quantity], "price": [price], "discount": [discount]})
    result = transform(sales)
    assert result["revenue"].iloc[0] == pytest.approx(expected)


# Continuez ici avec les six tests demandés dans l’énoncé.

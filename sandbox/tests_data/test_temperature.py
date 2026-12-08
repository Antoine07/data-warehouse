import numpy as np
import pytest

from utils import positive_temperatures


january = np.loadtxt("../data/january_temperatures.csv", skiprows=1)


def test_positive_temperatures():
    # Arrange
    temperatures = np.array([-2, 0, 5, 8, np.nan])

    # Act
    resultat = positive_temperatures(temperatures)

    # Assert
    np.testing.assert_array_equal(resultat, [5, 8])


def average(temperatures):
    # aucune valeur => on lève une exception
    if temperatures.size == 0:
        raise ValueError("Empty") 
        
    return temperatures.mean()


def test_temperature_empty():
    """Test aucune température renseignée dans ce cas on attend une exception """
    # Arrange
    temperatures = np.array([])

    # Act
    error = pytest.raises(ValueError, average, temperatures)
    
    # Assert
    assert str(error.value) == "Empty"
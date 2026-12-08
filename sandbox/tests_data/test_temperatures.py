from pathlib import Path

import numpy as np
import pytest

from utils import clean_temperatures, positive_temperatures

# Retrouver data à partir du fichier de test, quel que soit le dossier courant.
data = Path(__file__).resolve().parent.parent / "data"
january = np.loadtxt(data / "january_temperatures.csv", skiprows=1)


def test_positive_temperatures():
    """Garde uniquement les températures strictement positives."""
    # Arrange
    temperatures = np.array([-2, 0, 5, 8])

    # Act
    result = positive_temperatures(temperatures)

    # Assert
    np.testing.assert_array_equal(result, [5, 8])


def test_positive_temperatures_all_negative():
    """Renvoie un tableau vide si toutes les températures sont négatives."""
    # Arrange
    temperatures = np.array([-8, -2])

    # Act
    result = positive_temperatures(temperatures)

    # Assert
    np.testing.assert_array_equal(result, [])


def test_positive_temperatures_with_nan():
    """Écarte les valeurs manquantes pendant le filtrage."""
    # Arrange
    temperatures = np.array([np.nan, -1, 4])

    # Act
    result = positive_temperatures(temperatures)

    # Assert
    np.testing.assert_array_equal(result, [4])


def test_clean_temperatures():
    """Remplace les deux anomalies par la moyenne de 2 et 8."""
    # Arrange
    temperatures = np.array([2, 8, np.nan, 65])

    # Act
    result = clean_temperatures(temperatures)

    # Assert
    np.testing.assert_array_equal(result, [2, 8, 5, 5])


def test_january_data_quality():
    """Vérifie les règles de qualité sur le lot de janvier."""
    # Arrange — mémoriser les valeurs valides et leurs positions.
    temperatures = january.copy()
    valid = ~np.isnan(temperatures) & (temperatures >= -20) & (temperatures <= 25)
    expected_valid = temperatures[valid]

    # Act
    result = clean_temperatures(temperatures)

    # Assert
    assert result.shape == (31,)
    assert not np.isnan(result).any()
    assert np.all((result >= -20) & (result <= 25))
    np.testing.assert_array_equal(result[valid], expected_valid)
    np.testing.assert_allclose(result[~valid], expected_valid.mean())


def test_clean_temperatures_all_invalid():
    """Vérifie que le nettoyage signale l’absence de valeur valide."""
    # Arrange
    temperatures = np.array([np.nan, -21, 26])

    # Act et Assert — Pytest appelle la fonction et vérifie l’exception.
    pytest.raises(ValueError, clean_temperatures, temperatures)

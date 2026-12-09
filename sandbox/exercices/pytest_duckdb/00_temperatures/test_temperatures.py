from pathlib import Path

import numpy as np
import pytest

from temperatures import clean_temperatures, positive_temperatures


sandbox = Path(__file__).resolve().parents[3]
january = np.loadtxt(sandbox / "data/january_temperatures.csv", skiprows=1)


def test_positive_temperatures():
    """Vérifie le filtrage des températures strictement positives."""
    # Arrange
    temperatures = np.array([-2, 0, 5, 8])
    # Déduisez le tableau attendu à partir de la règle de filtrage.

    # Act
    result = positive_temperatures(temperatures)

    # Assert
    pytest.fail("Comparez result au tableau attendu.")


def test_january_data_quality():
    """Vérifie les règles de qualité sur le lot de janvier."""
    # Arrange
    temperatures = january.copy()

    # Act
    result = clean_temperatures(temperatures)

    # Assert
    pytest.fail("Vérifiez les quatre règles métier de l’énoncé.")

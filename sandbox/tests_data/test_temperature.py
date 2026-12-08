import numpy as np

from utils import positive_temperatures


january = np.loadtxt("../data/january_temperatures.csv", skiprows=1)

#print(january)

def test_example():

    assert 1 == 1
import pandas as pd

from pipeline import measure_intervals


def test_volume_and_flow_between_two_readings():
    readings = pd.DataFrame({"minute": [0, 5], "meter_liters": [200, 220]})

    intervals = measure_intervals(readings)

    assert intervals["minutes"].tolist() == [5]
    assert intervals["liters"].tolist() == [20]
    assert intervals["liters_per_minute"].tolist() == [4]

"""Check the nine queries using the column order specified in each exercise."""
from datetime import datetime
from decimal import Decimal


def test_01_counts(db, query):
    assert db.execute(query("01_counts.sql")).fetchall() == [(4, 3)]


def test_02_punctuality(db, query):
    assert db.execute(query("02_punctuality.sql")).fetchall() == [
        ("L001", True), ("L002", False), ("L003", True), ("L004", None)
    ]


def test_03_routes(db, query):
    assert db.execute(query("03_routes.sql")).fetchall() == [
        ("T-A", 2, 1, Decimal("27.50")), ("T-B", 1, 1, Decimal("9.50"))
    ]


def test_04_overall_rate(db, query):
    rate, = db.execute(query("04_overall_rate.sql")).fetchone()
    assert Decimal(str(rate)) == Decimal("66.7")


def test_05_duplicates(db, query):
    assert db.execute(query("05_duplicates.sql")).fetchall() == [("L002", 2), ("L011", 2)]


def test_06_costs(db, query):
    assert db.execute(query("06_costs.sql")).fetchall() == [(14, 1, 1)]


def test_07_versions(db, query):
    assert db.execute(query("07_versions.sql")).fetchall() == [
        ("L002", 1, datetime(2026, 12, 1, 8, 40)), ("L011", 2, None)
    ]


def test_08_gps_readings(db, query):
    assert db.execute(query("08_gps_readings.sql")).fetchall() == [
        ("L001", 3200), ("L002", 4700), ("L003", None)
    ]


def test_09_coverage(db, query):
    assert db.execute(query("09_coverage.sql")).fetchall() == [
        ("T-A", 2, 2, 100, 3950), ("T-B", 1, 0, 0, None)
    ]

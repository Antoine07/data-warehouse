import pytest

# L’égalité avec l’heure promise doit compter comme ponctuelle.
@pytest.mark.parametrize(("time_value", "expected"), [
    ("08:59", True), ("09:00", True), ("09:01", False), (None, None)
])
def test_10_boundary_cases(db, query, time_value, expected):
    db.execute("DELETE FROM registre")
    db.execute("INSERT INTO registre VALUES ('X', 'T', 'LIVREE', '09:00', ?, 1.00)", [time_value])
    assert db.execute(query("02_punctuality.sql")).fetchall() == [("X", expected)]

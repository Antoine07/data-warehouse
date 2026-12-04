from pathlib import Path

import duckdb
import pytest


@pytest.fixture
def db():
    path = Path(__file__).resolve().parents[1] / "transport.duckdb"
    with duckdb.connect(str(path), read_only=True) as connection:
        yield connection


def test_raw_count(db):
    assert db.sql("SELECT count(*) FROM raw.deliveries").fetchone()[0] == 15


def test_audit(db):
    pytest.fail("Complétez les contrôles du bilan.")

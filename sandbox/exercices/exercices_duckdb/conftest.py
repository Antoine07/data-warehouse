from pathlib import Path

import pytest

from run_query import open_database


def pytest_addoption(parser):
    parser.addoption("--solutions", "--corriges", action="store_true", help="Exécuter les requêtes de référence")


@pytest.fixture
def db():
    with open_database() as connection:
        yield connection


@pytest.fixture
def query(request):
    exercises = Path(__file__).resolve().parent
    corrections = exercises.parents[1] / "corrections" / "exercices_duckdb"

    def read_query(name):
        if request.config.getoption("--solutions"):
            file = corrections / name
        else:
            file = exercises / Path(name).stem / "query.sql"
        sql = file.read_text(encoding="utf-8")
        if not any(row.strip() and not row.lstrip().startswith("--") for row in sql.splitlines()):
            pytest.fail(f"Écrivez votre requête dans {file.parent.name}/{file.name}", pytrace=False)
        return sql

    return read_query

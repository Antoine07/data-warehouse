from pathlib import Path

import pytest

from run_query import open_database


def pytest_addoption(parser):
    parser.addoption("--solutions", "--corriges", action="store_true", help="Exécuter le SQL du dossier corriges")


@pytest.fixture
def db():
    with open_database() as connection:
        yield connection


@pytest.fixture
def query(request):
    directory = "corriges" if request.config.getoption("--solutions") else "reponses"
    directory_path = Path(__file__).resolve().parent / directory

    def read_query(name):
        sql = (directory_path / name).read_text(encoding="utf-8")
        if not any(row.strip() and not row.lstrip().startswith("--") for row in sql.splitlines()):
            pytest.fail(f"Écrivez votre requête dans {directory}/{name}", pytrace=False)
        return sql

    return read_query

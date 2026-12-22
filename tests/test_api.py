"""HTTP-level tests with a simulated PostgreSQL connection."""
from unittest.mock import MagicMock

import pytest
from psycopg import OperationalError

from app import main


@pytest.fixture
def client():
    return main.app.test_client()


@pytest.fixture
def cursor(monkeypatch):
    connection = MagicMock()
    cursor = connection.__enter__.return_value.cursor.return_value.__enter__.return_value
    monkeypatch.setattr(main, "get_connection", lambda: connection)
    return cursor


def test_health(client, cursor):
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok", "database": "ok"}
    cursor.execute.assert_called_once_with("SELECT 1;")


def test_list_tasks(client, cursor):
    tasks = [{"id": 1, "title": "Learn Docker", "completed": False}]
    cursor.fetchall.return_value = tasks
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.get_json() == tasks


def test_create_task(client, cursor):
    task = {"id": 2, "title": "Learn Docker", "completed": False}
    cursor.fetchone.return_value = task
    response = client.post("/tasks", json={"title": "  Learn Docker  "})
    assert response.status_code == 201
    assert response.get_json() == task
    assert cursor.execute.call_args.args[1] == ("Learn Docker",)


@pytest.mark.parametrize("payload", [{}, {"title": " "}, {"title": 1}, []])
def test_invalid_title(client, monkeypatch, payload):
    connection = MagicMock()
    monkeypatch.setattr(main, "get_connection", connection)
    response = client.post("/tasks", json=payload)
    assert response.status_code == 400
    assert response.get_json() == {"error": "A task title is required"}
    connection.assert_not_called()


def test_invalid_json(client):
    response = client.post("/tasks", data="{", content_type="application/json")
    assert response.status_code == 400
    assert response.is_json


@pytest.mark.parametrize("method,path,kwargs,expected", [
    ("GET", "/healthz", {}, {"status": "error", "database": "unavailable"}),
    ("GET", "/tasks", {}, {"error": "Database unavailable"}),
    ("POST", "/tasks", {"json": {"title": "Learn Docker"}}, {"error": "Database unavailable"}),
])
def test_database_failure(client, monkeypatch, method, path, kwargs, expected):
    def unavailable():
        raise OperationalError("simulated connection failure")

    monkeypatch.setattr(main, "get_connection", unavailable)
    response = client.open(path, method=method, **kwargs)
    assert response.status_code == 503
    assert response.get_json() == expected

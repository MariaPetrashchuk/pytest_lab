
import json
import sqlite3

import pytest

from app import create_app, export_tasks


@pytest.fixture
def client(tmp_path):
    db_path = tmp_path / "tasks.db"
    json_path = tmp_path / "tasks.json"

    app = create_app(db_path, json_path)
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client, db_path, json_path


def test_create_task(client):
    web, db_path, json_path = client

    response = web.post(
        "/tasks",
        json={"title": "Вивчити pytest"}
    )

    assert response.status_code == 201
    assert response.json["title"] == "Вивчити pytest"

    with sqlite3.connect(db_path) as conn:
        result = conn.execute(
            "SELECT title FROM tasks"
        ).fetchone()

    assert result == ("Вивчити pytest",)

    tasks = json.loads(
        json_path.read_text(encoding="utf-8")
    )

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Вивчити pytest"


def test_get_tasks(client):
    web, db_path, json_path = client

    web.post("/tasks", json={"title": "Завдання 1"})

    response = web.get("/tasks")

    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]["title"] == "Завдання 1"


def test_invalid_task(client):
    web, db_path, json_path = client

    response = web.post("/tasks", json={"title": ""})

    assert response.status_code == 400
    assert "error" in response.json


def test_export_tasks(tmp_path):
    json_path = tmp_path / "tasks.json"

    tasks = [
        {"id": 1, "title": "Вивчити Flask"}
    ]

    export_tasks(tasks, json_path)

    assert json_path.exists()

    result = json.loads(
        json_path.read_text(encoding="utf-8")
    )

    assert result == tasks


# Перевірка порожнього списку

def test_export_empty_tasks(tmp_path):
    json_path = tmp_path / "tasks.json"

    export_tasks([], json_path)

    assert json_path.exists()

    result = json.loads(
        json_path.read_text(encoding="utf-8")
    )

    assert result == []


# Перевірка пошкодженого JSON-файла

def test_corrupted_json(tmp_path):
    json_path = tmp_path / "tasks.json"

    json_path.write_text(
        "{invalid json",
        encoding="utf-8"
    )

    with pytest.raises(json.JSONDecodeError):
        json.loads(
            json_path.read_text(encoding="utf-8")
        )


# Перевірка порядку завдань у базі даних

def test_tasks_order(client):
    web, db_path, json_path = client

    first = web.post(
        "/tasks",
        json={"title": "Перше завдання"}
    )

    second = web.post(
        "/tasks",
        json={"title": "Друге завдання"}
    )

    assert first.status_code == 201
    assert second.status_code == 201

    with sqlite3.connect(db_path) as conn:
        result = conn.execute(
            "SELECT title FROM tasks ORDER BY id"
        ).fetchall()

    assert result == [
        ("Перше завдання",),
        ("Друге завдання",)
    ]

    response = web.get("/tasks")

    assert response.status_code == 200
    assert response.json[0]["title"] == "Перше завдання"
    assert response.json[1]["title"] == "Друге завдання"


# Перевірка POST-запиту без поля title

def test_missing_title(client):
    web, db_path, json_path = client

    response = web.post("/tasks", json={})

    assert response.status_code == 400
    assert "error" in response.json

    with sqlite3.connect(db_path) as conn:
        result = conn.execute(
            "SELECT COUNT(*) FROM tasks"
        ).fetchone()

    assert result[0] == 0


# Перевірка видалення завдання

def test_delete_task(client):
    web, db_path, json_path = client

    response = web.post(
        "/tasks",
        json={"title": "Видалити завдання"}
    )

    assert response.status_code == 201

    task_id = response.json["id"]

    response = web.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json["message"] == "Завдання видалено"

    with sqlite3.connect(db_path) as conn:
        result = conn.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

    assert result is None

    tasks = json.loads(
        json_path.read_text(encoding="utf-8")
    )

    assert tasks == []

    response = web.get("/tasks")

    assert response.status_code == 200
    assert response.json == []


# Перевірка видалення неіснуючого завдання

def test_delete_nonexistent_task(client):
    web, db_path, json_path = client

    response = web.delete("/tasks/999")

    assert response.status_code == 404
    assert "error" in response.json

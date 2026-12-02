import json
import sqlite3
from pathlib import Path

from flask import Flask, jsonify, request


def init_db(db_path):
    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
        """)


def get_tasks(db_path):
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, title FROM tasks ORDER BY id"
        ).fetchall()

    return [dict(row) for row in rows]


def export_tasks(tasks, json_path):
    Path(json_path).write_text(
        json.dumps(tasks, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )


def create_app(db_path, json_path):
    app = Flask(__name__)

    init_db(db_path)
    export_tasks(get_tasks(db_path), json_path)

    @app.route("/tasks", methods=["GET"])
    def list_tasks():
        return jsonify(get_tasks(db_path)), 200

    @app.route("/tasks", methods=["POST"])
    def create_task():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Некоректні дані"}), 400

        title = data.get("title")

        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "Вкажіть назву завдання"}), 400

        title = title.strip()

        with sqlite3.connect(db_path) as conn:
            cursor = conn.execute(
                "INSERT INTO tasks (title) VALUES (?)",
                (title,)
            )
            task_id = cursor.lastrowid

        export_tasks(get_tasks(db_path), json_path)

        return jsonify({
            "id": task_id,
            "title": title
        }), 201

    @app.route("/tasks/<int:task_id>", methods=["DELETE"])
    def delete_task(task_id):
        with sqlite3.connect(db_path) as conn:
            cursor = conn.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,)
            )

            if cursor.rowcount == 0:
                return jsonify({"error": "Завдання не знайдено"}), 404

        export_tasks(get_tasks(db_path), json_path)

        return jsonify({"message": "Завдання видалено"}), 200

    return app


if __name__ == "__main__":
    app = create_app("tasks.db", "tasks.json")
    app.run(debug=True)
from flask import Flask, request, jsonify
from flask_cors import CORS
from flasgger import Swagger
import sqlite3

app = Flask(__name__)
CORS(app)
swagger = Swagger(app)

DB_NAME = "tasks.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            priority TEXT,
            status TEXT DEFAULT 'pendente'
        )
    """)

    conn.commit()
    conn.close()


@app.route("/tasks", methods=["POST"])
def create_task():
    """
    Criar uma nova tarefa
    ---
    tags:
      - Tasks
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - title
          properties:
            title:
              type: string
            description:
              type: string
            due_date:
              type: string
            priority:
              type: string
    responses:
      201:
        description: Tarefa criada com sucesso
      400:
        description: Dados inválidos
    """
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({"error": "O campo 'title' é obrigatório"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tasks (title, description, due_date, priority)
        VALUES (?, ?, ?, ?)
    """, (
        data.get("title"),
        data.get("description"),
        data.get("due_date"),
        data.get("priority")
    ))

    conn.commit()
    task_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Tarefa criada com sucesso",
        "id": task_id
    }), 201

@app.route("/tasks", methods=["GET"])
def get_tasks():
    """
    Listar todas as tarefas
    ---
    tags:
      - Tasks
    responses:
      200:
        description: Lista de tarefas
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return jsonify(tasks), 200

@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """
    Buscar tarefa por ID
    ---
    tags:
      - Tasks
    parameters:
      - in: path
        name: task_id
        required: true
        type: integer
    responses:
      200:
        description: Tarefa encontrada
      404:
        description: Tarefa não encontrada
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()

    conn.close()

    if task is None:
        return jsonify({"error": "Tarefa não encontrada"}), 404

    return jsonify(dict(task)), 200

@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    """
    Atualizar tarefa
    ---
    tags:
      - Tasks
    parameters:
      - in: path
        name: task_id
        required: true
        type: integer
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            title:
              type: string
            description:
              type: string
            due_date:
              type: string
            priority:
              type: string
            status:
              type: string
    responses:
      200:
        description: Tarefa atualizada
      404:
        description: Tarefa não encontrada
    """
    data = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()

    if task is None:
        conn.close()
        return jsonify({"error": "Tarefa não encontrada"}), 404

    cursor.execute("""
        UPDATE tasks
        SET title = ?, description = ?, due_date = ?, priority = ?, status = ?
        WHERE id = ?
    """, (
        data.get("title"),
        data.get("description"),
        data.get("due_date"),
        data.get("priority"),
        data.get("status", "pendente"),
        task_id
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Tarefa atualizada com sucesso"}), 200

@app.route("/tasks/<int:task_id>/complete", methods=["PATCH"])
def complete_task(task_id):
    """
    Marcar tarefa como concluída
    ---
    tags:
      - Tasks
    parameters:
      - in: path
        name: task_id
        required: true
        type: integer
    responses:
      200:
        description: Tarefa concluída
      404:
        description: Tarefa não encontrada
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()

    if task is None:
        conn.close()
        return jsonify({"error": "Tarefa não encontrada"}), 404

    cursor.execute("UPDATE tasks SET status = 'concluida' WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Tarefa marcada como concluída"}), 200

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """
    Deletar tarefa
    ---
    tags:
      - Tasks
    parameters:
      - in: path
        name: task_id
        required: true
        type: integer
    responses:
      200:
        description: Tarefa removida
      404:
        description: Tarefa não encontrada
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()

    if task is None:
        conn.close()
        return jsonify({"error": "Tarefa não encontrada"}), 404

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Tarefa deletada com sucesso"}), 200

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
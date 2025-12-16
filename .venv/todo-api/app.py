from flask import Flask, jsonify, request

app = Flask(__name__)
todos = [
    {"id": 1, "title": "Learn Flask", "completed": False},
    {"id": 2, "title": "Build a Todo API", "completed": False}
]

# Helper function to find a todo by id
def find_todo(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    return None

# GET /todos - Get all todos
@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos), 200


# GET /todos/<id> - Get one todo
@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    todo = find_todo(todo_id)

    if todo is None:
        return jsonify({"error": "Todo not found"}), 404

    return jsonify(todo), 200


# POST /todos - Create a new todo
@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()

    # Validate request body
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    # Create new todo
    new_todo = {
        "id": len(todos) + 1,
        "title": data["title"],
        "completed": False
    }

    todos.append(new_todo)
    return jsonify(new_todo), 201


# PUT /todos/<id> - Update a todo
@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    todo = find_todo(todo_id)

    if todo is None:
        return jsonify({"error": "Todo not found"}), 404

    data = request.get_json()

    # Update fields if provided
    todo["title"] = data.get("title", todo["title"])
    todo["completed"] = data.get("completed", todo["completed"])

    return jsonify(todo), 200


# DELETE /todos/<id> - Delete a todo
@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    todo = find_todo(todo_id)

    if todo is None:
        return jsonify({"error": "Todo not found"}), 404

    todos.remove(todo)
    return jsonify({"message": "Todo deleted successfully"}), 200


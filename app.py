from flask import Flask, jsonify, request
import os

app = Flask(__name__)

# in-memory storage — resets every time the app restarts
todos = []
next_id = 1

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

@app.route("/todos", methods= ["POST"])
def add_todo():
    return "TODO"

@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    global todos
    todos = [t for t in todos if t["id"] != todo_id]
    return "", 204

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/config", methods=["GET"])
def config():
    return jsonify({"app_name": os.environ.get("APP_NAME", "unnamed-app")})


if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=5000, debug=debug_mode)
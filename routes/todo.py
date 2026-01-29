from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import todo
from models.todo import Todo
from extensions import db

todos_bp = Blueprint("todos", __name__, url_prefix="/todos")

@todos_bp.route("/", methods=["POST"])
@jwt_required()
def create_todo():
    user_id = int(get_jwt_identity())
    data = request.json
    if not data or not data.get("title"):
        return jsonify({"error": "Title required"}), 400
    todo = Todo(title=data.get("title"), description=data.get("description"), user_id=user_id)
    db.session.add(todo)
    db.session.commit()
    return jsonify({"message": "Todo Created Successfully"}), 201

@todos_bp.route("/", methods=["GET"])
@jwt_required()
def get_todos():
    user_id = int(get_jwt_identity())
    todos = Todo.query.filter_by(user_id=user_id).all()
    return jsonify([{"id": t.id, "title": t.title, "description": t.description, "completed": t.completed, "created_at": t.created_at} for t in todos]), 200

@todos_bp.route("/<int:todo_id>", methods=["GET"])
@jwt_required()
def get_todo(todo_id):
    user_id = int(get_jwt_identity())
    todo = Todo.query.get(todo_id)
    if not todo:
        return jsonify({"error": "Todo not found"}), 404
    if todo.user_id != user_id:
        return jsonify({"error": "Forbidden"}), 403
    return jsonify({"id": todo.id, "title": todo.title, "description": todo.description, "completed": todo.completed, "created_at": todo.created_at}), 200

@todos_bp.route("/<int:todo_id>", methods=["PUT"])
@jwt_required()
def update_todo(todo_id):
    user_id = int(get_jwt_identity())
    todo = Todo.query.get(todo_id)
    if not todo:
        return jsonify({"error": "Todo not found"}), 404
    if todo.user_id != user_id:
        return jsonify({"error": "Forbidden"}), 403
    data = request.json
    todo.title = data.get("title", todo.title)
    todo.description = data.get("description", todo.description)
    todo.completed = data.get("completed", todo.completed)
    print("TOKEN user_id:", user_id)
    print("TODO user_id:", todo.user_id)

    db.session.commit()
    return jsonify({"message": "Todo updated"}), 200

@todos_bp.route("/<int:todo_id>", methods=["DELETE"])
@jwt_required()
def delete_todo(todo_id):
    user_id = int(get_jwt_identity())
    todo = Todo.query.get(todo_id)
    if not todo:
        return jsonify({"error": "Todo not found"}), 404
    if todo.user_id != user_id:
        return jsonify({"error": "Forbidden"}), 403
    db.session.delete(todo)
    db.session.commit()
    return jsonify({"message": "Todo deleted"}), 200

from flask import Blueprint, jsonify, request, abort

bp = Blueprint('api', __name__, url_prefix='/api')

# Simple in-memory store
todos = []
next_id = 1


def _find_index(todo_id: int):
    for i, t in enumerate(todos):
        if t['id'] == todo_id:
            return i
    return None


@bp.route('/todos', methods=['GET'])
def list_todos():
    return jsonify(todos)


@bp.route('/todos', methods=['POST'])
def create_todo():
    global next_id
    data = request.get_json() or {}
    title = data.get('title')
    if not title:
        return jsonify({'error': 'title required'}), 400
    todo = {'id': next_id, 'title': title, 'done': False}
    next_id += 1
    todos.append(todo)
    return jsonify(todo), 201


@bp.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    idx = _find_index(todo_id)
    if idx is None:
        abort(404)
    return jsonify(todos[idx])


@bp.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    idx = _find_index(todo_id)
    if idx is None:
        abort(404)
    data = request.get_json() or {}
    title = data.get('title')
    done = data.get('done')
    if title is not None:
        todos[idx]['title'] = title
    if done is not None:
        todos[idx]['done'] = bool(done)
    return jsonify(todos[idx])


@bp.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    idx = _find_index(todo_id)
    if idx is None:
        abort(404)
    todo = todos.pop(idx)
    return jsonify(todo)

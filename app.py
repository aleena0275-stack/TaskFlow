from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

tasks = [
    {"id": 1, "text": "Buy groceries", "done": False, "priority": "med"},
    {"id": 2, "text": "Review project", "done": False, "priority": "high"},
]
next_id = 3

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/api/tasks', methods=['POST'])
def add_task():
    global next_id
    data = request.get_json()
    task = {
        "id": next_id,
        "text": data['text'],
        "done": False,
        "priority": data.get('priority', 'med')
    }
    tasks.append(task)
    next_id += 1
    return jsonify(task), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = next((t for t in tasks if t['id'] == task_id), None)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    data = request.get_json()
    task['done'] = data.get('done', task['done'])
    return jsonify(task)

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t['id'] != task_id]
    return jsonify({"message": "Deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True)
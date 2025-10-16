from flask import Flask, request, jsonify
from multi_agent import Agent, AgentMemory

app = Flask(__name__)
memory = AgentMemory()
agents = [Agent("Coordinator", memory)]

@app.route('/assign_task', methods=['POST'])
def assign_task():
    data = request.json
    task = data.get('task')
    agents[0].memory.store(f"Assigned task: {task}")
    return jsonify({"status": "Task assigned", "task": task})

@app.route('/get_tasks', methods=['GET'])
def get_tasks():
    tasks = agents[0].memory.retrieve("Assigned task")
    return jsonify({"tasks": tasks})

# Demo run
if __name__ == "__main__":
    app.run(debug=True)

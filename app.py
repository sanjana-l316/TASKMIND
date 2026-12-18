from flask import Flask, render_template, request, redirect, url_for
from agent import TaskAgent
import json
import os

app = Flask(__name__)

agent = TaskAgent()

FILE = "tasks.json"


def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


@app.route("/")
def home():

    tasks = load_tasks()

    recommended_task = agent.recommend_task(tasks)

    recommendation = (
        recommended_task["title"]
        if recommended_task else None
    )

    explanation = agent.explain_recommendation(
        recommended_task
    )

    pending = sum(1 for t in tasks if not t["completed"])
    completed = sum(1 for t in tasks if t["completed"])

    return render_template(
        "index.html",
        tasks=tasks,
        recommendation=recommendation,
        explanation=explanation,
        pending=pending,
        completed=completed
    )


@app.route("/add", methods=["POST"])
def add_task():

    tasks = load_tasks()

    title = request.form.get("title")
    deadline = request.form.get("deadline")
    importance = request.form.get("importance")

    if title and deadline and importance:

        task = {
            "title": title,
            "deadline": deadline,
            "importance": importance,
            "completed": False
        }

        tasks.append(task)
        save_tasks(tasks)

    return redirect(url_for("home"))


@app.route("/complete/<int:index>")
def complete_task(index):

    tasks = load_tasks()

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True

    save_tasks(tasks)

    return redirect(url_for("home"))


@app.route("/delete/<int:index>")
def delete_task(index):

    tasks = load_tasks()

    if 0 <= index < len(tasks):
        tasks.pop(index)

    save_tasks(tasks)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)

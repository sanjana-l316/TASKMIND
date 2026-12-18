# 🧠 TaskMind – Intelligent AI Task Management Agent

TaskMind is a Python-based intelligent task management agent designed to help users organize their daily tasks and manage deadlines efficiently.

The system analyzes task deadlines and importance levels to calculate priorities and recommend which task should be completed next.

## 🚀 Features

- Add and manage daily tasks.
- Set deadlines for individual tasks.
- Assign importance levels (High, Medium, Low).
- Automatically calculate task priorities.
- Recommend the next task to complete.
- Provide explanations for AI recommendations.
- Mark tasks as completed.
- Delete unwanted tasks.
- Store task information using JSON.

## 🤖 Intelligent Agent

TaskMind uses a priority-based decision-making approach.

The agent considers:
- Task deadlines.
- Importance levels.
- Remaining days before deadlines.
- Task completion status.

Based on these factors, it calculates priority scores and recommends the most important pending task.

## 🛠️ Technologies Used

- Python
- Flask
- HTML
- CSS
- JSON
- Visual Studio Code

## 📂 Project Structure

```text
TaskMind/
│
├── app.py
├── agent.py
├── tasks.json
├── requirements.txt
├── architecture.md
├── TaskMind_Project_Report.docx
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── screenshots/
```

## ⚙️ How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 📸 Screenshots

Application screenshots are available in the `screenshots` folder.

## 🎯 Objective

The main objective of TaskMind is to demonstrate how an intelligent software agent can make task management easier through priority calculation, decision-making and automated recommendations.

## 👩‍💻 Developed By

**Sanjana L**

B.Tech – Computer Science and Engineering

S-VYASA Deemed to be University

## 📌 Project Type

Academic Project – Intelligent AI Agent using Python.

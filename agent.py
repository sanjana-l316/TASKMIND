from datetime import date


class TaskAgent:

    def calculate_priority(self, task):

        today = date.today()
        deadline = date.fromisoformat(task["deadline"])

        days_left = (deadline - today).days
        importance = task["importance"]

        if days_left < 0:
            return "Overdue", 100

        if days_left == 0 and importance == "High":
            return "Critical", 100

        if days_left <= 1:
            return "High", 90

        if days_left <= 3 and importance == "High":
            return "High", 80

        if importance == "High":
            return "Medium", 60

        if importance == "Medium":
            return "Medium", 40

        return "Low", 20

    def recommend_task(self, tasks):

        pending = [
            task for task in tasks
            if not task["completed"]
        ]

        if not pending:
            return None

        for task in pending:
            task["priority"], task["score"] = self.calculate_priority(task)

        pending.sort(
            key=lambda task: task["score"],
            reverse=True
        )

        return pending[0]

    def explain_recommendation(self, task):

        if task is None:
            return "All tasks are completed. Great job!"

        today = date.today()
        deadline = date.fromisoformat(task["deadline"])
        days_left = (deadline - today).days

        if days_left < 0:
            return "This task is overdue and needs immediate attention."

        if days_left == 0:
            return "This task is due today and requires immediate attention."

        if days_left == 1:
            return "This task is due tomorrow, so completing it early is recommended."

        if task["importance"] == "High":
            return "This task has high importance and should be prioritised."

        return "This task was selected based on its priority score."
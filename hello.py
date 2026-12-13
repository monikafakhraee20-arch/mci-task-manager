def create_task(title, status):
    task = {"title": title, "status": status}
    return task

tasks = []
tasks.append(create_task("Write report", "todo"))
tasks.append(create_task("Fix bug", "done"))

for task in tasks:
    print(task["title"], "-", task["status"])
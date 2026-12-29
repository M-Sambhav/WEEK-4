def add_task(tasks, title):
    # FIX: Newly added tasks should start as done=False
    tasks.append({"title": title, "done": False})
    return tasks

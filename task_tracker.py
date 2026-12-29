import json
import os
from ctypes.wintypes import tagSIZE
from datetime import datetime

TASK_FILE = "task.json"

def load_tasks():
    if not os.path.exists(TASK_FILE):
        with open(TASK_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

    with open(TASK_FILE, "r", encoding="utf-8") as file:
        task = json.load(file)

    return task

def save_tasks(tasks):
    with open(TASK_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def add_task(description):
    tasks = load_tasks()

    new_id = max([task["id"] for task in tasks], default=0) + 1

    current_time = datetime.now().isoformat(timespec="seconds")

    new_task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": current_time,
        "updatedAt": current_time
    }

    tasks.append(new_task)
    save_tasks(tasks)

    print(f"Task added succesfully (ID: {new_id})")

def mark_in_progress(id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == id:
            task["status"] = "in-progress"
            task["updatedAt"] = datetime.now().isoformat(timespec="seconds")
    save_tasks(tasks)

def mark_done(id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == id:
            task["status"] = "done"
            task["updatedAt"] = datetime.now().isoformat(timespec="seconds")
    save_tasks(tasks)

def update(id, description):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == id:
            task["description"] = description
            task["updatedAt"] = datetime.now().isoformat(timespec="seconds")

    save_tasks(tasks)

def delete(id):
    tasks = load_tasks()
    tasks = [task for task in tasks if task["id"] != id]
    save_tasks(tasks)

def list_tasks(status):
    tasks = load_tasks()
    listed_tasks = [task for task in tasks if task["status"] == status]
    print(listed_tasks)
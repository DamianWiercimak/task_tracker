import json
import os
import sys
from asyncio import current_task
from datetime import datetime

TASK_FILE = "task.json"


def load_tasks():
    if not os.path.exists(TASK_FILE):
        with open(TASK_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

    with open(TASK_FILE, "r", encoding="utf-8") as file:
        task = json.load(file)

    return task

def seve_tasks(tasks):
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
    seve_tasks(tasks)

    print(f"Task added succesfully (ID: {new_id})")

add_task("Upiec ciasteczka")
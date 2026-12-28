import json
import os
import sys
from asyncio import current_task
from datetime import datetime

TASK_FILE = "task.json"

def main():
    if len(sys.argv) < 2:
        print("Usage: python task_tracker <command>")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Add command description")
            return
        description = sys.argv[2]
        add_task(description)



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


if __name__ == "__main__":
    main()

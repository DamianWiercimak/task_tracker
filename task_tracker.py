import json
import os
import sys
from datetime import datetime

TASK_FILE = "task.json"


def load():
    if not os.path.exists(TASK_FILE):
        with open(TASK_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

    with open(TASK_FILE, "r", encoding="utf-8") as file:
        task = json.load(file)

    return task


import os
import sys
from task_tracker import add_task, mark_in_progress, mark_done, update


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


    if command == "mark_in_progress":
        if len(sys.argv) < 3:
            print("Add ID to mark")
            return
        id = int(sys.argv[2])
        mark_in_progress(id)


    if command == "mark_done":
        if len(sys.argv) < 3:
            print("Add ID to mark")
            return
        id = int(sys.argv[2])
        mark_done(id)


    if command == "update":
        if len(sys.argv) < 4:
            print("Usage: python task_tracker update <id> <description>")
            return

        id = int(sys.argv[2])
        description = sys.argv[3]
        update(id, description)

if __name__ == "__main__":
    main()
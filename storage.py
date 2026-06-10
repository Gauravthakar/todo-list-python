import json
import os

FILE_PATH = os.path.join(
    os.path.dirname(__file__),
    "tasks.json"
)
def save_tasks(tasks):
    """Save tasks to a JSON file next to this script."""
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)

def load_tasks():
    try:
        with open(FILE_PATH, "r") as file:
            tasks = json.load(file)
            return tasks
    except FileNotFoundError:
        return []
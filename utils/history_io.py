import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(BASE_DIR, "..", "history.json")


def append_generation(data):
    if not os.path.exists(HISTORY_FILE):
        history = {"generations": []}
    else:
        with open(HISTORY_FILE, "r") as f:
            history = json.load(f)

    history["generations"].append(data)

    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_FILE = os.path.join(BASE_DIR, "..", "population.json")


def write_population(gen, population):
    data = {
        "generation": gen,
        "population": []
    }

    for params in population:
        data["population"].append({
            "params": params,
            "power": None,
            "frequency": None
        })

    with open(JSON_FILE, "w") as f:
        json.dump(data, f, indent=4)


def read_population():
    if not os.path.exists(JSON_FILE):
        return None

    with open(JSON_FILE, "r") as f:
        return json.load(f)


def outputs_ready(data):
    for ind in data["population"]:
        if ind["power"] is None or ind["frequency"] is None:
            return False
    return True
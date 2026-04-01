import json
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE_DIR, "..", "population.json")
OUTPUT_FILE = os.path.join(BASE_DIR, "..", "population.xlsx")

PARAM_NAMES = [
    "AC_distance",
    "R_b",
    "R_1",
    "R_drift",
    "R_cavity",
    "L_cavity",
    "L_drift",
    "d"
]

def convert_json_to_excel():
    if not os.path.exists(INPUT_FILE):
        print("population.json not found.")
        return

    with open(INPUT_FILE, "r") as f:
        data = json.load(f)

    rows = []

    for ind in data.get("population", []):
        row = {}

        for i, val in enumerate(ind["params"]):
            row[PARAM_NAMES[i]] = round(val, 2)

        power = ind.get("power")
        freq = ind.get("frequency")

        row["Power"] = round(power, 2) if power is not None else None
        row["Frequency"] = round(freq, 2) if freq is not None else None

        rows.append(row)

    df = pd.DataFrame(rows)

    df.to_excel(OUTPUT_FILE, index=False)

    print(f"✅ Excel file created: {OUTPUT_FILE}")


if __name__ == "__main__":
    convert_json_to_excel()
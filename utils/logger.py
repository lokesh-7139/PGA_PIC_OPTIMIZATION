import matplotlib.pyplot as plt
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(BASE_DIR, "..", "history.json")


def log_generation(gen, best_individual, best_fitness):
    print(f"\nGeneration {gen}")
    print(f"Best Individual: {best_individual}")
    print(f"Best Fitness: {best_fitness}")


def plot_from_history():
    if not os.path.exists(HISTORY_FILE):
        print("No history file found. Run some generations first.")
        return

    try:
        with open(HISTORY_FILE, "r") as f:
            history = json.load(f)
    except Exception as e:
        print("Error reading history file:", e)
        return

    best_fitness = []

    for gen_data in history.get("generations", []):
        population = gen_data.get("population", [])

        if not population:
            continue

        powers = [ind.get("power", 0) for ind in population]

        if powers:
            best_fitness.append(max(powers))

    if not best_fitness:
        print("No valid fitness data to plot.")
        return

    plt.figure()
    plt.plot(best_fitness, marker='o')
    plt.xlabel("Generation")
    plt.ylabel("Best Fitness (Power)")
    plt.title("GA Convergence")
    plt.grid()

    plt.show()
import random
from config import TOURNAMENT_SIZE

def tournament_selection(population, fitness):
    selected = []
    size = len(population)

    for _ in range(size):
        participants = random.sample(range(size), TOURNAMENT_SIZE)
        best = max(participants, key=lambda i: fitness[i])
        selected.append(population[best])

    return selected
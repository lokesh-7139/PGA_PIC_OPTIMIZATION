import random
from config import CROSSOVER_PROB, ALPHA, PARAM_RANGES

# def single_point_crossover(p1, p2):
#     if random.random() < CROSSOVER_PROB:
#         point = random.randint(1, len(p1)-1)
#         c1 = p1[:point] + p2[point:]
#         c2 = p2[:point] + p1[point:]
#         return c1, c2
#     return p1, p2

def arithmetic_crossover(p1, p2):
    if random.random() < CROSSOVER_PROB:
        alpha = random.random()
        c1, c2 = [], []

        for x, y in zip(p1, p2):
            if random.random() < 0.5:
                c1.append(alpha * x + (1 - alpha) * y)
                c2.append((1 - alpha) * x + alpha * y)
            else:
                c1.append(x)
                c2.append(y)

        return c1, c2
    return p1, p2

def blx_crossover(p1, p2, alpha=ALPHA):
    if random.random() < CROSSOVER_PROB:
        c1, c2 = [], []

        for x, y in zip(p1, p2):
            if random.random() < 0.5:  
                low = min(x, y) - alpha * abs(x - y)
                high = max(x, y) + alpha * abs(x - y)
                c1.append(random.uniform(low, high))
                c2.append(random.uniform(low, high))
            else:
                c1.append(x)
                c2.append(y)

        return c1, c2
    return p1, p2

def clamp(individual):
    for i in range(len(individual)):
        low, high = PARAM_RANGES[i]
        individual[i] = max(low, min(high, individual[i]))
    return individual
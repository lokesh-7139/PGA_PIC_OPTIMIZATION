import random
from config import MUTATION_PROB, PARAM_RANGES

def mutate(individual):
    for i in range(len(individual)):
        if random.random() < MUTATION_PROB:
            low, high = PARAM_RANGES[i]
            range_size = high - low

            individual[i] += random.uniform(-MUTATION_PROB*range_size, MUTATION_PROB*range_size)
            individual[i] = max(low, min(high, individual[i]))
    
    return individual
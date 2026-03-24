import random
from config import PARAM_RANGES

def create_individual():
    return [random.uniform(low, high) for low, high in PARAM_RANGES]

def create_population(size):
    return [create_individual() for _ in range(size)]
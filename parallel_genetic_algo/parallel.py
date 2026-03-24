from multiprocessing import Pool

def evaluate_population(population, fitness_function):
    with Pool() as pool:
        fitness_values = pool.map(fitness_function, population)
    return fitness_values
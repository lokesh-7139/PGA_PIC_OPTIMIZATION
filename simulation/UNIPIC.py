# Currently we dont need to use simulation folder since we do simulation manually.

def run_unipic(individual):
    V, I, L = individual

    if L <= 0:
        return 0
    
    output_power = (V * I) / (L + 0.1)
    
    return output_power


def fitness_function(individual):
    return run_unipic(individual)
import copy
from config import POPULATION_SIZE, GENERATIONS, ELITE_SIZE
from genetic_algo.population import create_population
from genetic_algo.selection import tournament_selection
from genetic_algo.crossover import blx_crossover, clamp
from genetic_algo.mutation import mutate
from utils.json_io import write_population, read_population, outputs_ready
from utils.history_io import append_generation
from utils.logger import log_generation, plot_from_history
from utils.json_to_excel import convert_json_to_excel


def genetic_algorithm():

    data = read_population()

    if data is None:
        population = create_population(POPULATION_SIZE)
        write_population(0, population)
        convert_json_to_excel()
        print("Gen 0 created. Run Simulation (UNIPIC) and update JSON.")
        return

    gen = data["generation"]

    if not outputs_ready(data):
        print(f"Gen {gen} outputs not filled. Run simulation first.")
        return

    population = [ind["params"] for ind in data["population"]]
    fitness = [ind["power"] for ind in data["population"]]

    best_idx = fitness.index(max(fitness))
    log_generation(gen, population[best_idx], fitness[best_idx])

    append_generation(data)

    if gen >= GENERATIONS:
        print("Optimization complete.")
        return

    sorted_population = [x for _, x in sorted(zip(fitness, population), reverse=True)]
    elites = [copy.deepcopy(x) for x in sorted_population[:ELITE_SIZE]]

    selected = tournament_selection(population, fitness)

    next_population = elites[:]

    i = 0
    while len(next_population) < POPULATION_SIZE:
        p1 = selected[i % len(selected)]
        p2 = selected[(i + 1) % len(selected)]

        c1, c2 = blx_crossover(p1, p2)
        clamp(c1)
        clamp(c2)

        next_population.append(mutate(c1))

        if len(next_population) < POPULATION_SIZE:
            next_population.append(mutate(c2))

        i += 2

    write_population(gen + 1, next_population)
    convert_json_to_excel()

    print(f"Gen {gen+1} created. Run Simulation (UNIPIC) and update JSON.")
    
    plot_from_history()


if __name__ == "__main__":
    genetic_algorithm()


# from config import POPULATION_SIZE, GENERATIONS, ELITE_SIZE
# from genetic_algo.population import create_population
# from genetic_algo.selection import tournament_selection
# from genetic_algo.crossover import blx_crossover, arithmetic_crossover, clamp  
# from genetic_algo.mutation import mutate
# from parallel_genetic_algo.parallel import evaluate_population
# from simulation.UNIPIC import fitness_function
# from utils.json_io import write_population, read_population, outputs_ready
# from utils.history_io import append_generation
# from utils.logger import log_generation


# def genetic_algorithm():
#     # Step 1: Initialize
#     population = create_population(POPULATION_SIZE)

#     for gen in range(GENERATIONS):

#         # Step 2: Parallel fitness (PGA)
#         fitness = evaluate_population(population, fitness_function)

#         # Step 3: Find best individual
#         best_idx = fitness.index(max(fitness))
#         best_individual = population[best_idx]
#         best_fitness = fitness[best_idx]

#         log_generation(gen, best_individual, best_fitness)

#         #  Step 4: Elitism (keep best individuals)
#         sorted_population = [x for _, x in sorted(zip(fitness, population), reverse=True)]
#         elites = sorted_population[:ELITE_SIZE]

#         # Step 5: Selection
#         selected = tournament_selection(population, fitness)

#         # Step 6: Crossover + Mutation
#         next_population = elites[:]  # start with elites

#         i = 0
#         while len(next_population) < POPULATION_SIZE:
#             p1 = selected[i % len(selected)]
#             p2 = selected[(i + 1) % len(selected)]

#             c1, c2 = blx_crossover(p1, p2)
#             clamp(c1)
#             clamp(c2)


#             next_population.append(mutate(c1))

#             if len(next_population) < POPULATION_SIZE:
#                 next_population.append(mutate(c2))

#             i += 2

#         # Trim just in case
#         population = next_population[:POPULATION_SIZE]

#     return population


# if __name__ == "__main__":
#     genetic_algorithm()


# from config import POPULATION_SIZE, GENERATIONS, ELITE_SIZE
# from genetic_algo.population import create_population
# from genetic_algo.selection import tournament_selection
# from genetic_algo.crossover import single_point_crossover
# from genetic_algo.mutation import mutate
# from parallel_genetic_algo.parallel import evaluate_population
# from simulation.UNIPIC import fitness_function
# from utils.logger import log_generation
# import copy


# def genetic_algorithm():
#     # Step 1: Initialize
#     population = create_population(POPULATION_SIZE)

#     for gen in range(GENERATIONS):

#         # Step 2: Parallel fitness (PGA)
#         fitness = evaluate_population(population, fitness_function)

#         # Step 3: Find best individual
#         best_idx = fitness.index(max(fitness))
#         best_individual = population[best_idx]
#         best_fitness = fitness[best_idx]

#         log_generation(gen, best_individual, best_fitness)

#         # Step 4: Elitism (SAFE - deep copy)
#         sorted_population = [x for _, x in sorted(zip(fitness, population), reverse=True)]
#         elites = [copy.deepcopy(ind) for ind in sorted_population[:ELITE_SIZE]]

#         # Step 5: Selection
#         selected = tournament_selection(population, fitness)

#         # Step 6: Crossover + Mutation
#         next_population = elites[:]  # start with safe elites

#         i = 0
#         while len(next_population) < POPULATION_SIZE:
#             # Copy parents to avoid modifying originals
#             p1 = copy.deepcopy(selected[i % len(selected)])
#             p2 = copy.deepcopy(selected[(i + 1) % len(selected)])

#             # Crossover
#             c1, c2 = single_point_crossover(p1, p2)

#             # Mutation (safe on copies)
#             next_population.append(mutate(c1))

#             if len(next_population) < POPULATION_SIZE:
#                 next_population.append(mutate(c2))

#             i += 2

#         # Ensure correct population size
#         population = next_population[:POPULATION_SIZE]

#     return population


# if __name__ == "__main__":
#     genetic_algorithm()
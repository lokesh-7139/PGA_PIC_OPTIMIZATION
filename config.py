POPULATION_SIZE = 10
GENERATIONS = 20

TOURNAMENT_SIZE = 2 # or 3 , 3 for faster convergence.
ELITE_SIZE = 1 # or 2 , 2 for faster convergence.

# use (2,1) for slower exploration and (3,2) for faster convergence. 

CROSSOVER_PROB = 0.8
MUTATION_PROB = 0.15
ALPHA = 0.4

PARAM_RANGES = [
    (12.5, 30),   # AC_distance
    (55, 65),     # R_b
    (0.56, 0.70), # R_1   
    (65, 79),     # R_drift
    (87, 93),     # R_cavity
    (30, 37),     # L_cavity
    (70, 80),     # L_drift
    (34, 42)      # d
]
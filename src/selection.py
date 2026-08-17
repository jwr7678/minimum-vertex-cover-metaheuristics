import numpy as np
import random

# Implement at least two selection techniques
def roulette_selection(population,fitness_scores):

    total = np.sum(fitness_scores)
    weights = [total/score for score in fitness_scores]
    weights_total = np.sum(weights)
    ##NOTE: REVIEW how random.choices calculates probabilities
    normalize_weights = [w/weights_total for w in weights]
    new_population = random.choices(population,weights=normalize_weights,k=len(population))
    return new_population

def tournament_selection(population, fitness_score, fitter_threshold=0.75):
    parent_pool = []
    for i in range(len(population)):
        c1_i, c2_i = random.sample(range(len(population)),k=2)
        c1, c2 = population[c1_i], population[c2_i]
        c1_f, c2_f = fitness_score[c1_i], fitness_score[c2_i]
        if random.random() < fitter_threshold:
            if c1_f < c2_f:
                parent_pool.append(c1)
            else:
                parent_pool.append(c2)
        else:
            if c1_f < c2_f:
                parent_pool.append(c2)
            else:
                parent_pool.append(c1)
    return parent_pool

import numpy as np
import random
from chromosome import VertexCoverChromosome



# Implement at least two different crossover techniques and use in your SGA.
def uniform_crossover(parent1, parent2):
    uniform_bs = np.random.randint(2,size=len(parent1))
    child1_s = []
    child2_s = []
    for i,bit in enumerate(uniform_bs):
        if bit == 0:
            child1_s.append(parent1[i])
            child2_s.append(parent2[i])
        else:
            child1_s.append(parent2[i])
            child2_s.append(parent1[i])

    return VertexCoverChromosome(child1_s), VertexCoverChromosome(child2_s)

def single_point_crossover(parent1, parent2):
    crossover_point = random.randrange(0,len(parent1))
    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]
    return child1, child2

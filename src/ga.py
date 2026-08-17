import networkx as nx
import numpy as np
import random
from chromosome import VertexCoverChromosome
from tqdm import tqdm
from selection import *
from utils import *

class GA_Solver:
    def __init__(self,
        # init_population,
        graph,
        init_population_size,
        fitness_function,
        crossover_function,
        mutation_function,
        selection_operator='roulette',
        tournament_threshold = 0.75,
        stop_after=600,
        crossover_rate=1.0,
        mutation_rate=0.05,
        elitism=True,
        verbose=False,
        verbose_rate=200,
        solution_size=None,
        ):
        self.graph = graph
        self.population_size = init_population_size
        self.stop_after = stop_after
        self.fitness_func = fitness_function
        self.selection_op = 0
        self.tournament_threshold = tournament_threshold
        if selection_operator == 'roulette':
            self.selection_op = 0
        elif selection_operator == 'tournament':
            self.selection_op = 1
        else:
            raise ValueError('The selection operator is invalid')
        self.crossover_func = crossover_function
        self.mutation_func = mutation_function
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.hasElitism = elitism
        self.verbose = verbose
        self.verbose_rate = verbose_rate
        self.solution_size = solution_size


    def mutate(self, population):
        mutated_population = []
        for child in population:
                if random.random() < self.mutation_rate:
                    mutated_population.append(self.mutation_func(child))
                else:
                    mutated_population.append(child)
        return mutated_population

    def selection(self, population, fitness):
        if self.selection_op == 0:
            return roulette_selection(population,fitness)
        elif self.selection_op == 1:
            return tournament_selection(population, fitness, self.tournament_threshold)
        return roulette_selection(population,fitness)

    def init_population(self, init_size=50):
        population = []
        chromosome_length = len(self.graph.nodes())
        V_indices = np.arange(chromosome_length)
        for i in range(init_size):
            sampled_count = float(np.random.normal(0.5, 0.15)) * chromosome_length
            num_of_active_vertices = int(max(min(sampled_count, chromosome_length), 0))
            sampled_indices = np.random.choice(V_indices,num_of_active_vertices,replace=False)
            vertex_array = ['1' if j in sampled_indices else '0' for j in V_indices]
            population.append(VertexCoverChromosome(vertex_array))

        return population

    def get_sorted_population_fitness(self, population):
        """Returns population sorted based on ascending fitness and ascending fitness

        Args:
            population (_type_): _description_

        Returns:
            _type_: _description_
        """
        population_fitness = [self.fitness_func(self.graph, p) for p in population]
        sorted_indx = np.argsort(population_fitness)
        sorted_population = [population[i] for i in sorted_indx]
        sorted_fitness = [population_fitness[i] for i in sorted_indx]
        return sorted_population, sorted_fitness


    def run(self):
        population = self.init_population(self.population_size)
        best_chromosome = None
        best_chromosome_score = np.inf
        best_chromosome_first_appearance = None
        pbar = tqdm(range(self.stop_after))
        # V = list(self.graph.nodes())
        running_results = []

        for gen in pbar:
            mutated_children_pool = []

            # Evaluate fitness function for each chromosome in the population
            population, population_fitness = self.get_sorted_population_fitness(population)
            # Be sure to keep track of the best chromosome ever found in any generation
            if best_chromosome_score > population_fitness[0]:

                best_chromosome = population[0]
                best_chromosome_score = population_fitness[0]
                best_chromosome_first_appearance = gen+1
                best_feasible = is_feasible(self.graph,best_chromosome)
                running_results.append({
                    'Chromosome': best_chromosome,
                    'Score': best_chromosome_score,
                    'Feasible': best_feasible,
                    'Generation': best_chromosome_first_appearance
                })
                if self.verbose:
                    print('New Best Chromosome At',best_chromosome_first_appearance, 'Score:',best_chromosome_score,'Feasible?',best_feasible)
                if self.solution_size == best_chromosome_score:
                    return running_results

            # Send the top two parents directly to the mutated-children pool
            mutated_children_pool.append(population[0])
            mutated_children_pool.append(population[1])
            #Use Selection to build the parent pool
            # -2 because there are two bests in mutate pool
            # parent_pool = self.selection(population[:-2], population_fitness[:-2])
            parent_pool = self.selection(population[2:], population_fitness[2:])
            #Use Crossover to build the children pool
            children_pool = []
            for i in range(int(len(parent_pool)/2)):
                p1, p2 = random.sample(parent_pool,2) # sample without replacement
                if random.random() < self.crossover_rate:
                    c1, c2 = self.crossover_func(p1,p2)
                else:
                    c1, c2 = p1, p2
                children_pool.append(c1)
                children_pool.append(c2)
            # Use Mutation to build the mutation-children pool

            mutated_children_pool.extend(self.mutate(children_pool))

            # Make the mutation-children pool the next generation’s population
            population = mutated_children_pool
            # if self.verbose and (gen+1) % self.verbose_rate == 0:
            #     print('Gen:', gen, 'Best Chromosome Score:',best_chromosome_score)
            # VC = [[i] for i in np.arange(len(best_chromosome)) if best_chromosome[i] == '1'] # Gets V'
            pbar.set_description("Best Score:%i" %(best_chromosome_score))
        pbar.clear()
        pbar.close()

        # Be sure to keep track of the best chromosome ever found in any generation
        # Do one time extra on final generation
        population, population_fitness = self.get_sorted_population_fitness(population)
        if best_chromosome_score > population_fitness[0]:
            best_chromosome = population[0]
            best_chromosome_score = population_fitness[0]
            best_chromosome_first_appearance = self.stop_after
            best_feasible = is_feasible(self.graph,best_chromosome)
            running_results.append({
                'Chromosome': best_chromosome,
                'Score': best_chromosome_score,
                'Feasible': best_feasible,
                'Generation': best_chromosome_first_appearance
            })
        # print('Hi')

        return running_results

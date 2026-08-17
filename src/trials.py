from numpy import full
from tqdm import tqdm
import math
from ga import *
from chromosome import VertexCoverChromosome
from annealing import *
from selection import *
from crossover import *
from mutations import *
from utils import *

# import multiprocessing as mp


def run_ga_trial(G,mvc_length,crossover_function, mutation_function,selection_operator,k=5):
    # pool = mp.Pool(mp.cpu_count())

    full_results = []
    ga_solver = GA_Solver(
        graph=G,
        init_population_size=100,
        fitness_function=vertex_cover_fitness_1,
        crossover_function=crossover_function,
        mutation_function=mutation_function,
        selection_operator=selection_operator,
        tournament_threshold = 0.80,
        stop_after=1000,
        crossover_rate=0.8,
        mutation_rate=0.25,
        elitism=True,
        verbose=False,
        verbose_rate=10,
        solution_size=mvc_length,
    )
    # return ga_solver
        # results = ga_solver.run()
    for i in range(k):
        results = ga_solver.run()
        full_results.append(results)
    # full_results = pool.map(temp,range(5))
    # print(full_results)
    return full_results


def run_sa_trial(G, mvc_length, mutation_function, alpha, beta, initial_temp, initial_i, k=5):
    full_results = []
    for i in range(k):
        inital_solution = init_population(G, init_size=1)[0]
        results = simulated_annealing(
                graph=G,
                inital_solution=inital_solution,
                inital_temperature=initial_temp,
                # inner_iterations=1000,
                inital_iterations=initial_i,
                perturb_function=mutation_function,
                heuristic=vertex_cover_fitness_1, #fitness
                alpha=alpha,
                beta=beta,
                stopping_T=1,
                solution_size=mvc_length,
                verbose=False,
                max_iteration=100000,
                )
        full_results.append(results)
    return full_results

def run_hc_trial(G, mvc_length, mutation_function, k=5):
    full_results = []
    for i in range(k):
        inital_solution = init_population(G, init_size=1)[0]
        results = hill_climbing(
            graph=G,
            inital_solution=inital_solution,
            inital_iterations=10000,
            perturb_function=mutation_function,
            heuristic=vertex_cover_fitness_1, #fitness
            solution_size=mvc_length
            )
        full_results.append(results)
    return full_results


def get_best_results(dict_of_results):
    results_summaries = []
    for key, results in dict_of_results.items():
        end_results = [r[-1] for r in results]
        best_lengths = [i['Score'] for i in end_results]
        best_length = min(best_lengths)
        average_best_gen = sum([i['Generation'] for i in end_results])/len(end_results)
        average_best_length = sum(best_lengths)/len(best_lengths)
        results_summaries.append({
            'Trial':key,
            'Best Solution': best_length,
            'Average # of Generations': average_best_gen,
            'Average Best Solution': average_best_length
        })
    return results_summaries

def get_best_results_list(dict_of_results):
    result_list = []
    for key,value in dict_of_results.items():
        for i,run in enumerate(value):
            entry = {'Trial':key+'-%i'%i}
            entry.update(run[-1])
            result_list.append(entry)
    return result_list

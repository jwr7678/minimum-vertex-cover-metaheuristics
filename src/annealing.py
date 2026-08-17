import numpy as np
import random
from tqdm import tqdm
import math
from ga import *
from chromosome import VertexCoverChromosome
from utils import *

def simulated_annealing_2(
    graph,
    inital_solution,
    inital_temperature,
    inital_iterations,
    perturb_function,
    heuristic, #fitness
    alpha=0.98,
    beta=1.02,
    stopping_T=1,
    solution_size=None,
    verbose=False,
    max_iteration = 10000,
    ):

    solution = inital_solution
    solution_score = heuristic(graph, solution)
    temperature = inital_temperature
    iterations = inital_iterations
    total_iterations = 0

    best_chromosome = solution
    best_chromosome_score = solution_score
    best_chromosome_first_appearance = 0
    best_feasible = is_feasible(graph,best_chromosome)
    running_results = []

    running_results.append({
                        'Chromosome': best_chromosome,
                        'Score': best_chromosome_score,
                        'Feasible': best_feasible,
                        'Generation': best_chromosome_first_appearance
                    })

    while(True):
        # inner_iterations = iterations
        pbar = tqdm(range(iterations))
        for j in pbar:
            # # idx = random.randrange(0,len(solution))
            curr_new_solution = solution.copy()
            # for i in range(len(solution)):
            random_idx = list(random.sample(range(len(solution)), min(100, len(solution))))
            for i in random_idx:
                next_new_solution = solution.copy()
                next_new_solution = flip_bit(next_new_solution,i)
                if heuristic(graph, next_new_solution) < heuristic(graph, curr_new_solution):
                    curr_new_solution = next_new_solution

            new_solution = curr_new_solution

            # new_solution = solution.copy()
            # new_solution = flip_bit(new_solution,idx)
            new_solution = perturb_function(new_solution)
            # solution_score = heuristic(graph, solution)
            new_solution_score = heuristic(graph,new_solution)
            eval_diff = solution_score - new_solution_score
            if new_solution_score < solution_score or random.random() < math.exp((eval_diff/temperature)):
                solution = new_solution
                solution_score = new_solution_score
                if best_chromosome_score > new_solution_score:

                    best_chromosome = solution
                    best_chromosome_score = new_solution_score
                    best_chromosome_first_appearance = total_iterations + j + 1
                    best_feasible = is_feasible(graph,best_chromosome)
                    running_results.append({
                        'Chromosome': best_chromosome,
                        'Score': best_chromosome_score,
                        'Feasible': best_feasible,
                        'Generation': best_chromosome_first_appearance
                    })
                    if verbose:
                        print('New Best Chromosome At',best_chromosome_first_appearance, 'Score:',best_chromosome_score,'Feasible?',best_feasible)
                    if solution_size == best_chromosome_score:
                        return running_results

                # if h_new_s < best_fitness:
                #     best_solution = new_solution
                #     best_fitness = h_new_s
                # if random.random() < np.exp((eval_diff/temperature)):
                    # solution = new_solution

                # print(solution)
            # pbar.set_description('Temperature: %d' % (temperature))
            pbar.set_description("Best Score:%i" %(best_chromosome_score))
        pbar.clear()

        total_iterations += iterations
        temperature = alpha*temperature
        iterations = int(beta*iterations)
        if temperature <= stopping_T:
            print(temperature)
            break
        if total_iterations >= max_iteration:
            break

    return running_results


def hill_climbing(
    graph,
    inital_solution,
    inital_iterations,
    perturb_function,
    heuristic, #fitness
    solution_size= None,

    ):

    solution = inital_solution
    solution_score = heuristic(graph, solution)
    iterations = inital_iterations
    # best_solution = None
    # best_fitness = np.inf
        # inner_iterations = iterations
    # best_chromosome = None
    # best_chromosome_score = np.inf
    # best_chromosome_first_appearance = None
    best_feasible = is_feasible(graph,solution)
    running_results = []
    running_results.append({
            'Chromosome': solution,
            'Score': solution_score,
            'Feasible': best_feasible,
            'Generation': 0
        })

    pbar = tqdm(range(iterations))
    for j in pbar:

        curr_new_solution = solution.copy()
        # curr_solution_score = solution_score
        # for i in range(len(solution)):
        #     next_new_solution = solution.copy()
        #     next_new_solution = flip_bit(next_new_solution,i)
        #     next_new_solution_score = heuristic(graph, next_new_solution)
        #     if next_new_solution_score < curr_solution_score:
        #         curr_new_solution = next_new_solution
        #         curr_solution_score = next_new_solution_score

        new_solution = curr_new_solution
        new_solution = perturb_function(new_solution)

        new_solution_score = heuristic(graph,new_solution)
        # new_solution_score = curr_solution_score

        if new_solution_score < solution_score:
            solution = new_solution
            solution_score = new_solution_score
            best_feasible = is_feasible(graph,solution)
            running_results.append({
                    'Chromosome': solution,
                    'Score': solution_score,
                    'Feasible': best_feasible,
                    'Generation': j+1
                })
            # print('New Best Chromosome At',best_chromosome_first_appearance, 'Score:',best_chromosome_score,'Feasible?',best_feasible)
            if solution_size == solution_score:
                return running_results

        # else:
        #     break
            # print(solution)
    # temperature = alpha*temperature
        pbar.set_description("Best Score:%i" %(solution_score))
    pbar.clear()


    return running_results

def simulated_annealing(
    graph,
    inital_solution,
    inital_temperature,
    inital_iterations,
    perturb_function,
    heuristic, #fitness
    alpha=0.98,
    beta=1.02,
    stopping_T=1,
    solution_size=None,
    verbose=False,
    max_iteration = 100000,
    ):

    solution = inital_solution
    solution_score = heuristic(graph, solution)
    temperature = inital_temperature
    iterations = inital_iterations
    total_iterations = 0

    best_chromosome = solution
    best_chromosome_score = solution_score
    best_chromosome_first_appearance = 0
    best_feasible = is_feasible(graph,best_chromosome)
    running_results = []

    running_results.append({
                        'Chromosome': best_chromosome,
                        'Score': best_chromosome_score,
                        'Feasible': best_feasible,
                        'Generation': best_chromosome_first_appearance
                    })

    while(True):
        # inner_iterations = iterations
        pbar = tqdm(range(iterations))
        for j in pbar:
            new_solution = solution.copy()
            # new_solution = flip_bit(new_solution,idx)
            new_solution = perturb_function(new_solution)
            # solution_score = heuristic(graph, solution)
            new_solution_score = heuristic(graph,new_solution)
            eval_diff = solution_score - new_solution_score
            if new_solution_score < solution_score or random.random() < math.exp((eval_diff/temperature)):
                solution = new_solution
                solution_score = new_solution_score
                if best_chromosome_score > new_solution_score:

                    best_chromosome = solution
                    best_chromosome_score = new_solution_score
                    best_chromosome_first_appearance = total_iterations + j + 1
                    best_feasible = is_feasible(graph,best_chromosome)
                    running_results.append({
                        'Chromosome': best_chromosome,
                        'Score': best_chromosome_score,
                        'Feasible': best_feasible,
                        'Generation': best_chromosome_first_appearance
                    })
                    if verbose:
                        print('New Best Chromosome At',best_chromosome_first_appearance, 'Score:',best_chromosome_score,'Feasible?',best_feasible)
                    if solution_size == best_chromosome_score:
                        return running_results

            pbar.set_description("Best Score:%i" %(best_chromosome_score))
        pbar.clear()

        total_iterations += iterations
        temperature = alpha*temperature
        iterations = int(beta*iterations)
        if temperature <= stopping_T:
            # print(temperature)
            break
        if total_iterations >= max_iteration:
            break

    return running_results

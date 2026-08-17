import numpy as np
import random
import math
# from ga import *
from chromosome import VertexCoverChromosome
import networkx as nx

def vertex_cover_fitness_1(graph, chromosome):
    """Weighs infeasible so that they are always worst than feasible

    Args:
        graph (_type_): _description_
        chromosome (_type_): _description_
        infeasible_penalty (float, optional): _description_. Defaults to 1.0.
    """
    V = list(graph.nodes()) #Gets V
    E = list(graph.edges()) #Gets E
    VC = [V[i] for i in np.arange(len(chromosome)) if chromosome[i] == '1'] # Gets V'
    EC = [] #E'
    for e_i in E:
        for v_i in VC:
            if v_i in e_i:
                EC.append(e_i)
                # if e_i not in EC:
                #     EC.append(e_i)
                break
    return len(V)*(len(E)-len(EC)) + len(VC)

def is_feasible(graph, chromosome):

    V = list(graph.nodes()) #Gets V
    E = list(graph.edges()) #Gets E
    VC = [V[i] for i in np.arange(len(chromosome)) if chromosome[i] == '1'] # Gets V'
    EC = [] #E'
    for e_i in E:
        for v_i in VC:
            if v_i in e_i:
                EC.append(e_i)
                # if e_i not in EC:
                #     EC.append(e_i)
                break
    return len(EC) == len(E)

def flip_bit(chromosome, idx):
    if chromosome[idx] == '1':
        chromosome[idx] = '0'
    else:
        chromosome[idx] = '1'
    return chromosome

def init_population(graph, init_size=50):
    population = []
    chromosome_length = len(graph.nodes())
    V_indices = np.arange(chromosome_length)
    for i in range(init_size):
        sampled_count = float(np.random.normal(0.5, 0.15)) * chromosome_length
        num_of_active_vertices = int(max(min(sampled_count, chromosome_length), 0))
        sampled_indices = np.random.choice(V_indices,num_of_active_vertices,replace=False)
        vertex_array = ['1' if j in sampled_indices else '0' for j in V_indices]
        population.append(VertexCoverChromosome(vertex_array))

    return population

def create_central_graph(num_subgraphs, min_subgraph_v=1, max_subgraph_v=5):
    assert min_subgraph_v >= 1

    max_subgraph_v += 1
    master_graph = nx.Graph()
    master_graph.add_node(0)
    available_nodes = [0]
    root_nodes = []
    node_counter = 1
    for i in range(num_subgraphs):
        random.shuffle(available_nodes)
        sub_root = available_nodes.pop(0)
        root_nodes.append(sub_root)

        num_sub_v = random.randrange(min_subgraph_v, max_subgraph_v)
        new_nodes = list(range(node_counter,node_counter+num_sub_v))
        node_counter += len(new_nodes)
        available_nodes.extend(new_nodes)
        for node in new_nodes:
            master_graph.add_edge(sub_root,node)

    return master_graph, root_nodes #root nodes is the minimum vertex cover

def get_color_map(G, min_vertex_cover):
    color_map = []
    for node in G:
        if node in min_vertex_cover:
            color_map.append('red')
        else:
            color_map.append('lightblue')
    return color_map

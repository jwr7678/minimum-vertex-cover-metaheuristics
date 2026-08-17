"""Run a short genetic-algorithm smoke test on the small synthetic graph."""

from pathlib import Path
import random
import sys

import networkx as nx
import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from crossover import uniform_crossover  # noqa: E402
from ga import GA_Solver  # noqa: E402
from mutations import single_move  # noqa: E402
from utils import vertex_cover_fitness_1  # noqa: E402


def main() -> None:
    random.seed(7)
    np.random.seed(7)

    graph = nx.read_adjlist(PROJECT_ROOT / "data" / "small_graph.adjlist")
    known_cover_size = len(np.load(PROJECT_ROOT / "data" / "small_graph_mvc.npy"))

    solver = GA_Solver(
        graph=graph,
        init_population_size=40,
        fitness_function=vertex_cover_fitness_1,
        crossover_function=uniform_crossover,
        mutation_function=single_move,
        selection_operator="tournament",
        stop_after=40,
        crossover_rate=0.8,
        mutation_rate=0.25,
        solution_size=known_cover_size,
    )
    best = solver.run()[-1]
    print(
        f"Best score: {best['Score']} | feasible: {best['Feasible']} | "
        f"known optimum: {known_cover_size}"
    )


if __name__ == "__main__":
    main()

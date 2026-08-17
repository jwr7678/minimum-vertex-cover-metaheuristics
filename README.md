# Minimum Vertex Cover with Metaheuristics

> Archived project: this repository preserves a 2022 evolutionary-computation project for portfolio and historical reference. The implementation reflects an academic experiment, not a production optimization library.

This project compares three stochastic approaches to the minimum vertex cover (MVC) problem:

- A simple genetic algorithm (GA)
- Simulated annealing (SA)
- A deliberately basic hill-climbing baseline, called "foolish hill climbing" in the original report

Candidate covers are represented as bitstrings. The fitness function penalizes every uncovered edge by the number of vertices in the graph, ensuring that any feasible cover outranks any infeasible cover before cover size is minimized.

![Small synthetic graph with its known minimum vertex cover highlighted](docs/images/small-network.png)

## Experiment design

The project explores:

- Roulette and tournament selection
- Uniform and single-point crossover
- Single-move and pairwise-exchange perturbations
- Elitism and early stopping when a known optimum is reached
- Synthetic graphs with known covers and the Cornell Reality Mining text-message graph

The included synthetic datasets are:

| Dataset | Vertices | Edges | Known MVC |
| --- | ---: | ---: | ---: |
| Small | 64 | 63 | 10 |
| Medium | 254 | 253 | 25 |

The original large experiment used a graph with 1,178 vertices, 1,952 edges, and a published MVC of 80. The raw third-party dataset is not redistributed here; see `data/README.md` for its source.

## Repository layout

- `src` - GA, SA, hill-climbing, chromosome, selection, crossover, mutation, and utility modules
- `examples/demo.py` - small deterministic smoke run
- `notebooks/analysis.ipynb` - cleaned experiment notebook with outputs and machine-specific metadata removed
- `data` - generated small/medium graphs and their known-cover arrays
- `results` - preserved experiment summaries and per-run outputs
- `docs/final-report.pdf` - original final report; the author's name is intentionally retained
- `docs/images` - graph illustrations used by the project

## Setup

```text
python -m venv .venv
python -m pip install -r requirements.txt
python examples/demo.py
```

To explore the original analysis:

```text
jupyter notebook notebooks/analysis.ipynb
```

Run Jupyter from either the repository root or the `notebooks` directory. The notebook adds `src` to its import path and reads data/results relative to the repository root.

## Reproducibility notes

These algorithms are stochastic, so exact run histories vary unless both Python's and NumPy's random generators are seeded. The preserved CSVs are historical outputs, not regenerated fixtures. Some large-dataset trials were computationally expensive and incomplete, as discussed in the report.

## Archive cleanup

The public version consolidates duplicate source trees, removes compiled caches, scratch notebooks, a redundant presentation, submission ZIP/TAR files, raw third-party data, local Jupyter connection details, and absolute user paths. The final report is the only retained artifact that identifies the author, as intended for this archive. No credentials or environment files are included.

No license is granted for reuse; this repository is published as a read-only portfolio archive. The external dataset remains subject to its source terms.

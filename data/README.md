# Data

`small_graph.adjlist` and `medium_graph.adjlist` are synthetic graphs generated for the project. Their known minimum vertex covers are stored in the corresponding NumPy `.npy` files.

The larger experiment used the Reality Mining text-message graph published by Cornell's Network Data repository:

`https://www.cs.cornell.edu/~arb/data/pvc-text-Reality/`

The original file has three whitespace-separated columns: sender, receiver, and timestamp. It is intentionally not copied into this public repository because the surviving archive did not contain an explicit redistribution license. To reproduce the notebook's large experiment, obtain the dataset from its source and save the extracted edge data as `data/text-Reality.txt`.

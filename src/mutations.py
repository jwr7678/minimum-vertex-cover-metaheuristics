import random



#  Implement at least two different mutation operations and use in your SGA
def single_move(chromosome):
    new_chromosome = chromosome.copy()
    remove_pt = random.randrange(0,len(new_chromosome))
    # remove_pt, insert_pt = random.sample(range(len(chromosome)),k=2)
    removed_value = new_chromosome.pop(remove_pt)
    insert_pt = random.randrange(0,len(new_chromosome))
    new_chromosome.insert(insert_pt, removed_value)
    return new_chromosome

def pairwise_exchange(chromosome):
    new_chromosome = chromosome.copy()
    # remove_pt = random.randrange(0,len(new_chromosome))
    pt1, pt2 = random.sample(range(len(new_chromosome)),k=2)
    # remove_pt, insert_pt = random.sample(range(len(chromosome)),k=2)
    pt1_value = new_chromosome[pt1]
    pt2_value = new_chromosome[pt2]
    new_chromosome[pt1] = pt2_value
    new_chromosome[pt2] = pt1_value
    return new_chromosome

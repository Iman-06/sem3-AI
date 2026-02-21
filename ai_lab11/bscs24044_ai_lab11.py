import random
def generate_chromosome(num_cities):
    tour = list(range(num_cities))  
    random.shuffle(tour)            
    return tour
def ox1_crossover(parent1,parent2):
    n = len(parent1)
    a = random.randint(0, n-2)
    b = random.randint(a+1, n-1)
    child = [None]*n
    child[a:b+1] = parent1[a:b+1]
    pos = (b + 1) % n
    for gene in parent2:
        if gene not in child: 
            while child[pos] is not None:
                pos = (pos + 1) % n
            child[pos] = gene
            pos = (pos + 1) % n
    return child
def swap_mutation(tour, mutation_rate):
    if random.random() < mutation_rate:
        n = len(tour)
        i = random.randint(0, n-1)
        j = random.randint(0, n-1)
        tour[i], tour[j] = tour[j], tour[i]
    return tour
num_cities = 8

parent1 = generate_chromosome(num_cities)
parent2 = generate_chromosome(num_cities)

print("Parent 1:", parent1)
print("Parent 2:", parent2)

child = ox1_crossover(parent1, parent2)
print("\nChild from OX1:", child)

mutated_child = swap_mutation(child[:], 0.5)  
print("\nMutated Child:", mutated_child)
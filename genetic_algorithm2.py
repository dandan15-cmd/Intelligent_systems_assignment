"""
Description:
A Genetic Algorithm is a metaheuristic optimization framework inspired by the biological 
principles of natural selection and genetics. It operates by initializing a population of 
candidate solutions to a given problem. Through iterative cycles, the algorithm evaluates 
each solution's fitness and applies genetic operators, specifically crossover (recombination) 
and mutation, to breed successive generations. This process systematically explores complex 
search spaces to approximate global optima.

Example Application: Supply Chain Logistics
In operational research, GAs address the Traveling Salesperson Problem to optimize 
multi-stop routing. The sequence of geographic destinations serves as the genetic 
representation. Over successive generations, the algorithm evolves the sequences to 
minimize aggregate transit distance and logistical costs.
"""

import random
import math

# Coordinates for 5 supply chain nodes
nodes = {0: (10, 20), 1: (50, 60), 2: (10, 80), 3: (70, 30), 4: (90, 90)}

def calculate_logistics_cost(route):
    # Calculates total distance traveled
    dist = 0
    for i in range(len(route) - 1):
        x1, y1 = nodes[route[i]]
        x2, y2 = nodes[route[i+1]]
        dist += math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return dist

def route_crossover(parent1, parent2):
    # Order crossover to ensure all nodes are visited exactly once
    start, end = sorted([random.randint(0, len(parent1)-1) for _ in range(2)])
    child = [-1] * len(parent1)
    child[start:end] = parent1[start:end]
    
    ptr = 0
    for node in parent2:
        if node not in child:
            while child[ptr] != -1:
                ptr += 1
            child[ptr] = node
    return child

if __name__ == "__main__":
    base_sequence = [0, 1, 2, 3, 4]
    population = [random.sample(base_sequence, len(base_sequence)) for _ in range(15)]
    
    for gen in range(40):
        population = sorted(population, key=calculate_logistics_cost)
        next_gen = population[:3] 
        
        while len(next_gen) < 15:
            p1, p2 = random.choice(population[:6]), random.choice(population[:6])
            child = route_crossover(p1, p2)
            if random.random() < 0.2:
                idx1, idx2 = random.sample(range(len(child)), 2)
                child[idx1], child[idx2] = child[idx2], child[idx1]
            next_gen.append(child)
            
        population = next_gen

    best_sequence = sorted(population, key=calculate_logistics_cost)[0]
    print(f"Optimized Supply Chain Sequence: {best_sequence}")
    print(f"Total Transit Distance: {calculate_logistics_cost(best_sequence):.2f} units")
"""
Description:
A Genetic Algorithm is a metaheuristic optimization framework inspired by the biological 
principles of natural selection and genetics. It operates by initializing a population of 
candidate solutions to a given problem. Through iterative cycles, the algorithm evaluates 
each solution's fitness and applies genetic operators, specifically crossover (recombination) 
and mutation, to breed successive generations. This process systematically explores complex 
search spaces to approximate global optima.

Example Application: Academic Timetable Scheduling
GAs are deployed to resolve high-dimensionality constraints in university course scheduling. 
A candidate schedule represents a genetic chromosome, and its fitness is quantified by the 
minimization of resource conflicts. Through the iterative recombination and mutation of class 
assignments, the algorithm converges upon an optimal, conflict-free timetable.
"""

import random

# 5 classes that need to be scheduled
classes = ['Math', 'Physics', 'Biology', 'History', 'Art']
# 3 available time slots
time_slots = [1, 2, 3]

def evaluate_conflicts(schedule):
    # A schedule is a list of time slots corresponding to the classes.
    # Fitness is negatively impacted by classes sharing the same time slot.
    conflicts = 0
    for time in time_slots:
        count = schedule.count(time)
        if count > 1:
            conflicts += (count - 1)
    return conflicts

def crossover(parent1, parent2):
    midpoint = len(parent1) // 2
    child1 = parent1[:midpoint] + parent2[midpoint:]
    child2 = parent2[:midpoint] + parent1[midpoint:]
    return child1, child2

def mutate(schedule, mutation_rate=0.1):
    for i in range(len(schedule)):
        if random.random() < mutation_rate:
            schedule[i] = random.choice(time_slots)
    return schedule

if __name__ == "__main__":
    population_size = 20
    # Initialize random schedules
    population = [[random.choice(time_slots) for _ in classes] for _ in range(population_size)]

    for generation in range(50):
        # Sort by fewest conflicts
        population = sorted(population, key=evaluate_conflicts)
        
        if evaluate_conflicts(population[0]) == 0:
            break # Perfect schedule found

        next_gen = population[:4] # Keep top performers
        
        while len(next_gen) < population_size:
            p1, p2 = random.choice(population[:10]), random.choice(population[:10])
            c1, c2 = crossover(p1, p2)
            next_gen.extend([mutate(c1), mutate(c2)])
            
        population = next_gen[:population_size]

    best_schedule = sorted(population, key=evaluate_conflicts)[0]
    print("Optimal Timetable Found:")
    for i in range(len(classes)):
        print(f"{classes[i]}: Time Slot {best_schedule[i]}")
    print(f"Total Conflicts: {evaluate_conflicts(best_schedule)}")
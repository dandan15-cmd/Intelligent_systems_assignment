"""
Description:
Particle Swarm Optimization is a stochastic, population-based computational methodology 
modeled after the collective social behavior of biological swarms. The algorithm utilizes 
a population of candidate solutions, termed particles, which traverse a multidimensional 
search space. Each particle dynamically adjusts its velocity and trajectory based on both 
its personal historical best position and the global best position discovered by the entire 
swarm, facilitating rapid convergence on optimal solutions.

Example Application: Mathematical Function Optimization
In computational mathematics, PSO is utilized to ascertain the global minima or maxima of 
complex, non-convex continuous functions. Particles iteratively evaluate their spatial 
coordinates against a defined cost function, systematically descending the gradient 
landscape toward the most optimal mathematical solution.
"""

import random

def evaluate_cost_function(position):
    # A simple parabolic function where the global minimum is exactly at (0, 0)
    x, y = position
    return x**2 + y**2

class MathParticle:
    def __init__(self):
        self.position = [random.uniform(-50, 50), random.uniform(-50, 50)]
        self.velocity = [random.uniform(-2, 2), random.uniform(-2, 2)]
        self.best_pos = list(self.position)
        self.best_cost = evaluate_cost_function(self.position)

if __name__ == "__main__":
    swarm = [MathParticle() for _ in range(20)]
    global_best_pos = [0, 0]
    global_best_cost = float('inf')

    for _ in range(50):
        for p in swarm:
            cost = evaluate_cost_function(p.position)
            if cost < p.best_cost:
                p.best_cost = cost
                p.best_pos = list(p.position)
            if cost < global_best_cost:
                global_best_cost = cost
                global_best_pos = list(p.position)
                
        for p in swarm:
            for i in range(2):
                r1, r2 = random.random(), random.random()
                vel_update = (0.7 * p.velocity[i]) + (1.2 * r1 * (p.best_pos[i] - p.position[i])) + (1.2 * r2 * (global_best_pos[i] - p.position[i]))
                p.velocity[i] = vel_update
                p.position[i] += p.velocity[i]

    print(f"Optimal Mathematical Minimum Found: X={global_best_pos[0]:.6f}, Y={global_best_pos[1]:.6f}")
    print(f"Function Cost at Convergence: {global_best_cost:.6f}")
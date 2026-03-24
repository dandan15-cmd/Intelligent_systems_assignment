"""
Description:
Particle Swarm Optimization is a stochastic, population-based computational methodology 
modeled after the collective social behavior of biological swarms. The algorithm utilizes 
a population of candidate solutions, termed particles, which traverse a multidimensional 
search space. Each particle dynamically adjusts its velocity and trajectory based on both 
its personal historical best position and the global best position discovered by the entire 
swarm, facilitating rapid convergence on optimal solutions.

Example Application: Unmanned Aerial Vehicle (UAV) Coordination
PSO facilitates decentralized path planning for autonomous drone fleets engaged in search 
and rescue operations. As individual drones evaluate sensory data for target signatures, 
the swarm dynamically updates its collective flight path to converge upon the highest 
concentration of the target signal.
"""

import random
import math

# Target thermal signature is located at (75.0, 75.0)
def read_thermal_sensor(position):
    x, y = position
    # The sensor reads higher values closer to the target coordinate
    distance = math.sqrt((x - 75.0)**2 + (y - 75.0)**2)
    return 100.0 / (distance + 1.0) # Avoid division by zero

class Drone:
    def __init__(self):
        # Drones start randomized in a 100x100 grid
        self.position = [random.uniform(0, 100), random.uniform(0, 100)]
        self.velocity = [0.0, 0.0]
        self.best_pos = list(self.position)
        self.best_signal = read_thermal_sensor(self.position)

if __name__ == "__main__":
    swarm = [Drone() for _ in range(10)]
    global_best_pos = list(swarm[0].position)
    global_best_signal = -float('inf')

    print("Deploying UAV Swarm...")
    for iteration in range(30):
        for drone in swarm:
            signal = read_thermal_sensor(drone.position)
            
            if signal > drone.best_signal:
                drone.best_signal = signal
                drone.best_pos = list(drone.position)
                
            if signal > global_best_signal:
                global_best_signal = signal
                global_best_pos = list(drone.position)
                
        for drone in swarm:
            for i in range(2):
                r1, r2 = random.random(), random.random()
                cognitive = 1.2 * r1 * (drone.best_pos[i] - drone.position[i])
                social = 1.5 * r2 * (global_best_pos[i] - drone.position[i])
                drone.velocity[i] = (0.5 * drone.velocity[i]) + cognitive + social
                drone.position[i] += drone.velocity[i]

    print(f"Swarm converged on coordinates: X={global_best_pos[0]:.2f}, Y={global_best_pos[1]:.2f}")
    print(f"Maximum Thermal Signature Detected: {global_best_signal:.2f}")
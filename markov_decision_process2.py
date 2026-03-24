"""
Description:
A Markov Decision Process provides a rigorous mathematical framework for modeling 
sequential decision-making in environments where outcomes are influenced by both 
probabilistic dynamics and deliberate agent actions. The framework relies upon the 
Markov property, which posits that subsequent state transitions depend exclusively upon 
the current state and action. An MDP computes an optimal policy that dictates the best 
action to take in any given state to maximize cumulative future rewards.

Example Application: Autonomous Agent Navigation
In robotics, MDPs dictate optimal traversal policies through unpredictable terrains. 
The state space comprises spatial coordinates, and the action space dictates directional 
movement. By assigning negative mathematical rewards to hazardous zones and positive 
rewards to the target destination, the agent learns a robust mathematical policy that 
maximizes the probability of safe arrival.
"""

# A simple 3x3 grid. Target is at (2,2). Hazard is at (1,1).
states = [(x, y) for x in range(3) for y in range(3)]
actions = [(0, 1), (0, -1), (1, 0), (-1, 0)] # Right, Left, Down, Up
gamma = 0.9

def get_navigation_reward(state):
    if state == (2, 2): return 100  # Target coordinates
    if state == (1, 1): return -50  # Hazard zone
    return -1 # Standard movement penalty to encourage speed

def transition_state(state, action):
    if state == (2, 2): return state # Agent stops upon reaching the target
    
    # Calculate new coordinates, constrained by the 3x3 grid boundaries
    new_x = max(0, min(2, state[0] + action[0]))
    new_y = max(0, min(2, state[1] + action[1]))
    return (new_x, new_y)

if __name__ == "__main__":
    values = {s: 0 for s in states}
    policy = {s: actions[0] for s in states}

    # Run value iteration to calculate the optimal path
    for _ in range(20):
        new_values = values.copy()
        for s in states:
            if s == (2, 2): 
                new_values[s] = get_navigation_reward(s)
                continue
                
            action_vals = []
            for a in actions:
                next_s = transition_state(s, a)
                # MDP formula: Reward + (Discount * Value of Next State)
                val = get_navigation_reward(s) + gamma * values[next_s]
                action_vals.append((val, a))
                
            best_val, best_action = max(action_vals)
            new_values[s] = best_val
            policy[s] = best_action
        values = new_values

    action_names = {(0,1): 'RIGHT', (0,-1): 'LEFT', (1,0): 'DOWN', (-1,0): 'UP'}
    print("Optimal Navigation Policy (Avoiding Hazard at 1,1):")
    for s in states:
        if s == (2, 2):
            print(f"Coordinate {s}: TARGET REACHED")
        else:
            print(f"Coordinate {s}: Move {action_names[policy[s]]}")
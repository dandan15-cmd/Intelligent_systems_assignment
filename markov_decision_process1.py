"""
Description:
A Markov Decision Process provides a rigorous mathematical framework for modeling 
sequential decision-making in environments where outcomes are influenced by both 
probabilistic dynamics and deliberate agent actions. The framework relies upon the 
Markov property, which posits that subsequent state transitions depend exclusively upon 
the current state and action. An MDP computes an optimal policy that dictates the best 
action to take in any given state to maximize cumulative future rewards.

Example Application: Dynamic Pricing Algorithms
MDPs govern algorithmic pricing strategies in e-commerce markets where consumer demand 
fluctuates probabilistically. The current market environment constitutes the state, while 
the price adjustment represents the action. The algorithm calculates a policy that 
maximizes expected long-term revenue by dynamically responding to stochastic conditions.
"""

# States: 0 (Low Demand), 1 (Medium Demand), 2 (High Demand)
states = [0, 1, 2]
# Actions: 0 (Keep Price), 1 (Increase Price)
actions = [0, 1]
gamma = 0.9 # Discount factor

def get_market_transition(current_state, action):
    # Returns expected reward and a list of (probability, next_state)
    if current_state == 2 and action == 1:
        # High demand, price increased: Good reward, but demand might drop to medium
        return 100, [(0.4, 2), (0.6, 1)]
    elif current_state == 2 and action == 0:
        # High demand, keep price: Moderate reward, demand stays high
        return 60, [(0.9, 2), (0.1, 1)]
    elif current_state == 0 and action == 1:
        # Low demand, price increased: Terrible reward, demand stays low
        return 10, [(1.0, 0)]
    elif current_state == 0 and action == 0:
        # Low demand, keep price: Low reward, but demand might improve to medium
        return 30, [(0.5, 0), (0.5, 1)]
    else:
        # Medium demand logic
        if action == 1:
            return 80, [(0.3, 2), (0.4, 1), (0.3, 0)]
        return 50, [(0.2, 2), (0.7, 1), (0.1, 0)]

if __name__ == "__main__":
    values = {s: 0 for s in states}
    policy = {s: 0 for s in states}
    
    for _ in range(15): # Value iteration loop
        new_values = values.copy()
        for s in states:
            action_values = []
            for a in actions:
                reward, transitions = get_market_transition(s, a)
                future_value = sum([prob * values[next_s] for prob, next_s in transitions])
                action_values.append((reward + (gamma * future_value), a))
            
            best_val, best_action = max(action_values)
            new_values[s] = best_val
            policy[s] = best_action
        values = new_values

    state_names = {0: "Low", 1: "Medium", 2: "High"}
    action_names = {0: "Maintain Price", 1: "Increase Price"}
    
    print("Optimal Dynamic Pricing Policy computed via MDP:")
    for s in states:
        print(f"If Market Demand is '{state_names[s]}': {action_names[policy[s]]}")
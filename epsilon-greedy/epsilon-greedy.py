import numpy as np

def epsilon_greedy(q_values: list, epsilon: float, seed: int = 0) -> int:
    # Step 1: Create the random generator
    rng = np.random.default_rng(seed)
    
    # Step 1b: Draw the random value u
    u = rng.random()
    
    # Step 2: Conditional logic
    if u < epsilon:
        # Step 3: Explore
        # Pick a random integer from 0 up to (but not including) the number of actions
        action = rng.integers(low= 0,high=len(q_values))
    else:
        # Step 4: Exploit
        # Find the index of the maximum Q-value
        action = np.argmax(q_values)
        
    # Step 5: Return as a standard Python integer
    return int(action)
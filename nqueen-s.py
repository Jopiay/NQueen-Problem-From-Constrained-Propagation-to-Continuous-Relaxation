import numpy as np
import matplotlib.pyplot as plt
from benchmarking import MemoryProfile, TimeProfile

"""
DISCLAIMER!!!
everything works properly.
as for the shaded parts, i have done so becuase in the testing phase i wanted to track the memory 
with as much efficiency as i could that is why i discluded any unnecassary code that would affect the concumption
of the algorithms' usage of memory

"""


def generate_queens(num_queens, init_row, init_col):
    init_chess_board = np.zeros((init_row, init_col))
    chess_board = init_chess_board.copy() 
    queens_pos = []
    for col in range(num_queens):
        randpos = np.random.randint(0, chess_board.shape[0])
        if chess_board[randpos, col] == 1:
            continue
        chess_board[randpos, col] = 1
        

    chess_board_flipped = chess_board.T
    for i, _ in enumerate(chess_board_flipped):
        for j, _ in enumerate(chess_board_flipped):
            if chess_board_flipped[i, j] == 1:
                queens_pos.append(j)

    print(f"BELOW IS THE RANDOM BOARD:\n {chess_board}")

    return queens_pos


def h(states):
    conflict = 0  
    N = len(states)        
    for i in range(N - 1):
        for j in range(i+1, N):
    
            row_i = states[i]
            row_j = states[j]
            
            if row_i == row_j:
                conflict += 1
            
            col_diff = np.abs(i - j)
            row_diff = np.abs(row_i - row_j)

            if col_diff == row_diff:
                conflict += 1 

    return conflict


@TimeProfile
@MemoryProfile
def SimulatedAnnealing(ittr, initial_state, cool_rate, T_initial, max_fittness = 0):
    state = initial_state.copy()
    i = 0
    cooling_rate = cool_rate
    T_zero = T_initial


    """
    below is the code for tracking the fitness curve 
    and the temperature change
    
    """
    # fitness_history = []
    # temperature_history = []
    
    
    while i < ittr:
        T = T_zero * (cooling_rate**i)
        neighbor = state.copy()
        current_fitness = h(state)

        if T < 1e-7:
            break
        # temperature_history.append(T)

        random_col = np.random.randint(0,len(state))
        random_row = np.random.randint(0,len(state))
        while random_row == state[random_col]:
            random_row = np.random.randint(0,len(state))
               
        neighbor[random_col] = random_row

        
        delta_E = h(neighbor) - current_fitness
        if delta_E <= 0:
                state = neighbor
                current_fitness = h(neighbor)
        elif delta_E > 0:
            prob = np.exp(-(delta_E) / T)
            r = np.random.random()
            if r < prob:
                state = neighbor
                current_fitness = h(neighbor)

        # fitness_history.append(current_fitness)
            
        if current_fitness == max_fittness:
            # return (state, current_fitness, i, fitness_history, temperature_history, True)
            return (state, current_fitness, i,  True)

        i +=1
  
        
    # return (state, current_fitness, i,fitness_history, temperature_history, False)
    return (state, current_fitness, i,  False)





n = 4
num_itt = 20





##testing for documentation
times = []
memories = []
successes = []

for _ in range(num_itt):
    result_one = generate_queens(n, n, n)
    final_state, final_fitness, itt, _, mem_stats = SimulatedAnnealing(10000, result_one, .99, 10000)
    
    times.append(mem_stats['time_sec'])
    memories.append(mem_stats['peak_kb'])
    successes.append(final_fitness == 0)


#statistics
print(f"Success Rate: {np.mean(successes):.2%} (± {1.96*np.std(successes)/np.sqrt(num_itt):.2%})")
print(f"Median Time: {np.median(times):.4f}s ± {np.std(times):.4f}s")
print(f"Median Memory: {np.median(memories):.2f} KB")
print(f"95th Percentile Time: {np.percentile(times, 95):.4f}s")





def print_board(board):
    """Print the board nicely."""
    n = len(board)
    for row in range(n):
        line = ""
        for col in range(n):
            if board[col] == row:
                line += "Q "
            else:
                line += ". "
        print(line)



# fig, (fitness, temp) = plt.subplots(1, 2, figsize=(6,6))
# fitness.plot(f_his)
# fitness.set_xlabel("Iterations")
# fitness.set_ylabel("Fitness Function")
# fitness.set_title("Simulated Annealing")


# temp.plot(t_his)
# temp.set_xlabel("Itterations")
# temp.set_ylabel("Temperature Function")
# temp.set_title("Temperature Variation")


# plt.tight_layout()
# plt.show()


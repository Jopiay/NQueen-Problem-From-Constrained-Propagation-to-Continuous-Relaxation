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
    init_chess_board = np.zeros((init_row, init_col), dtype=int)
    chess_board = init_chess_board.copy()
    queens_pos = []
   
    for col in range(num_queens):
        random_pos = np.random.randint(0, len(chess_board[0]))
        if chess_board[random_pos, col] == 1:
            continue
            
        chess_board[random_pos, col] += 1
    print("\n=== BOARD STATE ===")
    print(chess_board)
    
    column_chess = chess_board.T
    
    for i in range(column_chess.shape[0]):
        for j in range(column_chess.shape[1]):
            if column_chess[i, j] == 1:
                queens_pos.append(j + 1)
                break
        else:
            print(f"  NO QUEEN FOUND in column {i}!")
    
    return queens_pos


def h(states):
    N = len(states)
    conflicts = 0
    for i in range(N - 1): #that is the first queen
        for j in range(i +1, N):# that is the second queen
            row_i = states[i]
            row_j = states[j]

            if row_i == row_j:
                conflicts += 1


            row_diff = np.abs(row_i - row_j)
            col_diff = np.abs(i - j)
            if row_diff == col_diff:
                conflicts += 1

    return conflicts


@TimeProfile
@MemoryProfile
def hillclimbing(states, max_itt, row_num, max_fittness= 0 ):
    state = states.copy()
    itt = 0
    best_neighbor = None
    ##tracking the objective function using a fitness_history list
    fitness_history = []

    while itt < max_itt:
        neighbors = []
        current_fitness = h(state)
        for c, _ in enumerate(state) : #0
            for row in range(row_num)  : #0 
                if row != state[c]:
                    neighbor = state.copy()
                    neighbor[c] = row
                    neighbors.append(neighbor)
        best_fitness = current_fitness
        fitness_history.append(best_fitness)
        for s in neighbors:
            if h(s) < best_fitness:
                best_fitness = h(s)
                best_neighbor = s
                fitness_history.append(best_fitness)
            
        
        del neighbors
        if best_neighbor == max_fittness:
            return (best_neighbor, best_fitness, itt, fitness_history, True)
        
        if best_fitness == max_fittness:
            return (best_neighbor, best_fitness, itt, fitness_history, True)
        
        
        state = best_neighbor      
        current_fitness = best_fitness
        itt += 1

    if best_neighbor is None:
              return (state, current_fitness, itt, fitness_history, False)

    return (best_neighbor, best_fitness, itt, fitness_history, False)
        


            
            


n = 20
num_itt = 20

##i kept the below variables just to keep a degree of freedom for the tests
num_rows = n
num_columns = n
num_queens = n
iterations = 50




##testing for documentation
times = []
memories = []
successes = []

for _ in range(num_itt):
    result_one = generate_queens(n, n, n)
    state, fitness, itt, f_his, b, mem_stats = hillclimbing(result_one, iterations, n)
    
    times.append(mem_stats['time_sec'])
    memories.append(mem_stats['peak_kb'])
    successes.append(fitness == 0)

#statistics
print(f"Success Rate: {np.mean(successes):.2%} (± {1.96*np.std(successes)/np.sqrt(num_itt):.2%})")
print(f"Median Time: {np.median(times):.4f}s ± {np.std(times):.4f}s")
print(f"Median Memory: {np.median(memories):.2f} KB")
print(f"95th Percentile Time: {np.percentile(times, 95):.4f}s")






# def print_board(board):
#     """Print the board nicely."""
#     n = len(board)
#     for row in range(n):
#         line = ""
#         for col in range(n):
#             if board[col] == row:
#                 line += "Q "
#             else:
#                 line += ". "
#         print(line)

# plt.figure(figsize=(6,6))


# plt.plot(f_his, color='black')
# plt.xlabel("Iterations ")
# plt.ylabel("fitness function ")
# plt.title("Hill Climbing Curveture")
# plt.show()

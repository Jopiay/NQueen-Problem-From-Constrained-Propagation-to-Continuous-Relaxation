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


def generate_queens(num_queens, num_row, num_col):
    init_chess = np.zeros((num_row, num_col))
    new_chess = init_chess.copy()
    for i in range(num_queens):
        random_row = np.random.randint(0, num_row)    
        new_chess[random_row, i] = 1
    
    print(f"""CHESS BOARD""")
    print(f"{new_chess}\n")

    tran_chess = new_chess.T
    flatten_chess = []
    for col, _ in enumerate(tran_chess):
        for row, _ in enumerate(tran_chess):
            if tran_chess[col, row] == 1:
                flatten_chess.append(row)

    return flatten_chess
    

def continuous_gradient(state, alpha):
    """some fixes gradient for conflict minimization."""
    n = len(state)
    gradient = np.zeros(n)
    
    for i in range(n):
        for j in range(i + 1, n):
            v = state[i] - state[j]  # Difference in row positions
            
            # Row conflict gradient: pushes queens apart
            r_grad = 2.0 * alpha * v * np.exp(-alpha * v**2)  # 
            
            # Diagonal conflict gradient
            d = np.abs(v) - np.abs(i - j)
            sign = 1.0 if v > 0 else -1.0 if v < 0 else 0.0
            d_grad = 2.0 * alpha * d * sign * np.exp(-alpha * d**2)  #
            
            # Apply opposite signs to i and j
            gradient[i] += (r_grad + d_grad)
            gradient[j] -= (r_grad + d_grad)
    
    return gradient



# def continuous_gradient(state, alpha):
#     eps = 1e-8
#     n = len(state)
#     gradient = np.zeros(n)
#     for i in range(n):
#         for j in range(n):
#             if i != j: 
#                 v = state[i] - state[j]
#                 d = np.abs(v) - np.abs(i - j)
#                 r_grad = -2.0 * alpha * v * np.exp(- alpha * v**2)



#                 if np.abs(v) < eps:
#                     sign = 0.0
#                 else:
#                     sign = 1.0 if v > 0 else - 1.0

#                 d_grad = -2.0 * alpha * d * sign * np.exp(-alpha * d**2)

#                 # gradient[i] += (r_grad + d_grad)
#                 gradient[i] += (r_grad + d_grad)
#                 gradient[j] -= (r_grad + d_grad)

#     return gradient

def discrete_function(state):
    n= len(state)
    conflict = 0
    for i in range(n):
        for j in range(i + 1, n):
            
            row_diff = state[i] - state[j]
            col_diff = i - j

            row_conf = np.abs(row_diff)
            if state[i] == state[j]:
                conflict += 1
            if row_conf == abs(col_diff):
                conflict += 1
            

    return conflict

def continuous_function(state, alpha):
    n = len(state)
    conflict = 0
    for i in range(n):
        for j in range(i + 1, n):

            row_dif = state[i] - state[j]
            col_diff = i - j

            row_conf = np.exp(-alpha * (row_dif)**2)
            diag_conf = np.exp(-alpha * (np.abs(row_dif) - np.abs(col_diff))**2)
            conflict += diag_conf + row_conf

    return conflict

@TimeProfile
@MemoryProfile
def Projection(ittr, state, step_size, alpha= 1.0, max_fitness= 0.0):
    """
    I want first to create the gradient function
    and after that i will think of the projection



    gradient = d-conflict / d-X

    partial_gradient_diagonal = d-conflict / d-row 
    partial_gradient_row = d-conflict / d-diag

    now the above is just a simplification of the actual derivation, which i have implemented on a scratch paper

    after we compute the partial derivative, all we have to do is subtract it from the input which is the queen's position 
    we multiply the partial derivative with a learning rate to get a step in the direction of the local minima

    x_new = x_old - (step_size * partial gradient)


    """
    init_state = state.copy()
    lr = step_size
    it = 0
    current_fitness = continuous_function(state=init_state, alpha=alpha)
    n = len(init_state)
    continuous_state = np.array(init_state, dtype=float)
    # contin_history = []
    # disc_history = []

   

    
    small_offset = .1
    ##eval for discrete state
    discrete_state = []
    discrete_fitness = 0
    while it < ittr:
        
        
        gradient = continuous_gradient(continuous_state, alpha)
        if np.linalg.norm(gradient) > 0:
            gradient = gradient / np.linalg.norm(gradient)

        

        continuous_state = continuous_state - (lr * gradient)
        
        #instead of hard clipping i am gonna use a small push to the boundaries
        for _ in range(n):
            if continuous_state[_] < 0:
                continuous_state[_] = 0 + small_offset
            if continuous_state[_] > n: 
                continuous_state[_] = (n - 1) - small_offset


        continuous_state = np.clip(continuous_state, 0, len(gradient) - 1)
        ##eval for discrete state
        discrete_state= np.round(continuous_state).astype(int)
        discrete_fitness = discrete_function(discrete_state)

        current_fitness = continuous_function(continuous_state, alpha=alpha)
        
        # contin_history.append(current_fitness)
        # disc_history.append(discrete_fitness)

        MAX_TOLIRENCE = 0.5
        if current_fitness <= MAX_TOLIRENCE:
            return{
                "continuous_state": {
                    "state": continuous_state,
                    "fitness": current_fitness,
                    # "history": contin_history,
                    "iterations": it,
                    "convergence": True,
                    
                },
                "discrete_state": {
                    "state": discrete_state,
                    "fitness": discrete_fitness,
                    # "history": disc_history,
                    "iterations": it,
                    "convergence": True,
                    
                }
            }
          
        if discrete_fitness == max_fitness:
           return{
                "continuous_state": {
                    "state": continuous_state,
                    "fitness": current_fitness,
                    # "history": contin_history,
                    "iterations": it,
                    "convergence": True,
                    
                },
                "discrete_state": {
                    "state": discrete_state,
                    "fitness": discrete_fitness,
                    # "history": disc_history,
                    "iterations": it,
                    "convergence": True,
                   
                }
            }
        # if it % 200 == 0:
        #     print(f"gradient: {gradient}")
        #     print(f"continuous function: {continuous_state}")
        #     print(f"discrete state {discrete_state}")
        lr *= 0.995
        it +=1


    return{
                "continuous_state": {
                    "state": continuous_state,
                    "fitness": current_fitness,
                    # "history": contin_history,
                    "iterations": it,
                    "convergence": False,
                    
                },
                "discrete_state": {
                    "state": discrete_state,
                    "fitness": discrete_fitness,
                    # "history": disc_history,
                    "iterations": it,
                    "convergence": False,
                    
                }
            }
    

# def multirun(epoch, num_queens, num_itt):
#     board = generate_queens(num_queens, num_queens, num_queens)
#     candidates = []

#     for _ in range(epoch):
#         dic = Projection(num_itt, board.copy(), 0.1)
#         if dic:
#             candidates.append(dic)

#     # if no candidates
#     if not candidates:
#         return None

#     # choose the best by lowest continuous fitness (or discrete fitness if you prefer)
#     best = min(candidates, key=lambda c: c["continuous_state"]["fitness"])
#     return best










# print(best_state)
# ##Continuous State
# con_state = best_state["continuous_state"]["state"]
# con_fitness = best_state["continuous_state"]["fitness"]
# con_his = best_state["continuous_state"]["history"]

# ## Discrete State
# dis_state = best_state["discrete_state"]["state"]
# dis_fitness = best_state["discrete_state"]["fitness"]
# disc_his = best_state["discrete_state"]["history"]



# print("Discrete Description:\n")
# print(f"the final conflict is {dis_fitness}")
# print(f"the final board is {dis_state}")

# print("Continous Descripton:\n")
# print(f"the final conflict is: {con_fitness}")
# print(f"the final board is : {con_state} ")


# print(f"Time usage: {mem_stats['time_sec']:.4f}\n Memory Usage: {mem_stats['raw_peak_mb']}")



n = 8
num_itt = 20




##testing for documentation
times = []
memories = []
successes = []

for _ in range(num_itt):
    result_one = generate_queens(n, n, n)
    best_state, mem_stats = Projection(2000, result_one, .1)
    dis_fitness = best_state["discrete_state"]["fitness"]
    times.append(mem_stats['time_sec'])
    memories.append(mem_stats['peak_kb'])
    successes.append(dis_fitness == 0)
    gradient_mag = best_state["discrete_state"]["gradient_magnitude"]

    print(gradient_mag)



#statistics
print(f"Success Rate: {np.mean(successes):.2%} (± {1.96*np.std(successes)/np.sqrt(num_itt):.2%})")
print(f"Median Time: {np.median(times):.4f}s ± {np.std(times):.4f}s")
print(f"Median Memory: {np.median(memories):.2f} KB")
print(f"95th Percentile Time: {np.percentile(times, 95):.4f}s")



## Discrete State
# dis_state = best_state["discrete_state"]["state"]
# dis_fitness = best_state["discrete_state"]["fitness"]
# disc_his = best_state["discrete_state"]["history"]






# fig, (cont, disc) = plt.subplots(1,2, figsize=(6,6))
# cont.plot(con_his, color='black')
# cont.set_xlabel("iterations")
# cont.set_ylabel("continuous functio")

# disc.plot(disc_his, color= 'red')
# disc.set_xlabel("iterations")
# disc.set_ylabel("Discrete Function")


# plt.tight_layout()
# plt.show()


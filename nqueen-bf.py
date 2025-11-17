import numpy as np
import matplotlib.pyplot as plt
import sys
import time
import tracemalloc
import gc

sys.setrecursionlimit(10000)


def generate_random_board(n):
    return [np.random.randint(0, n) for _ in range(n)]


def print_board(board, title=""):
    if title:
        print(f"\n{title}")
    n = len(board)
    for row in range(n):
        line = ""
        for col in range(n):
            line += "Q " if board[col] == row else ". "
        print(line)



nodes_explored_fc = 0


def solve_nqueens_forward_checking(n):
 
    global nodes_explored_fc
    nodes_explored_fc = 0
    
    domains = [set(range(n)) for _ in range(n)]
    board = [None] * n
    
    # Manual profiling at entry point
    gc.collect()
    tracemalloc.start()
    start_time = time.perf_counter()
    
    # Call the recursive backtracking
    result = backtrack_forward_checking(0, board, domains, n)
    
    # Measure after completion
    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    stats = {
        'time_sec': end_time - start_time,
        'peak_kb': peak / (1024),
        'current_kb': current / (1024),
        'nodes_explored': nodes_explored_fc
    }
    
    if result:
        return board, stats
    else:
        return None, stats


def backtrack_forward_checking(col, board, domains, n):
    """
    Recursive backtracking with forward checking.
    NO DECORATORS - returns pure boolean.
    """
    global nodes_explored_fc
    nodes_explored_fc += 1
    
    if col == n:
        return True
    
    if not domains[col]:
        return False
    
    for row in list(domains[col]):
        
        if not is_valid_placement(board, col, row):
            continue
        
        # Place queen
        board[col] = row
        new_domains = [d.copy() for d in domains]
        
        if forward_check(board, new_domains, col, row, n):
            if backtrack_forward_checking(col + 1, board, new_domains, n):
                return True  # Solution found!
        
        board[col] = None
    
    # No valid row found in this column
    return False


def is_valid_placement(board, col, row):

    for prev_col in range(col):
        prev_row = board[prev_col]
        
        if prev_row is None:
            continue
        
        if prev_row == row:
            return False
        
        if abs(prev_row - row) == abs(prev_col - col):
            return False
    
    return True


def forward_check(board, domains, assigned_col, assigned_row, n):
    """
    Prune domains for future columns based on the queen just placed.
    Returns False if any domain becomes empty (early failure detection).
    """
    for col in range(assigned_col + 1, n):
        # Skip if queen already placed (shouldn't happen, but defensive)
        if board[col] is not None:
            continue
        
        rows_to_remove = set()
        for row in domains[col]:
            if row == assigned_row:
                rows_to_remove.add(row)
            elif abs(row - assigned_row) == abs(col - assigned_col):
                rows_to_remove.add(row)
        
        domains[col] -= rows_to_remove
        
        if not domains[col]:
            return False
    
    return True







def main():
    
    
    
   
    n = 20
    num_itt = 20




    ##testing for documentation
    times = []
    memories = []
    successes = []

    for _ in range(num_itt):
        best_state, mem_stats = solve_nqueens_forward_checking(n)
        times.append(mem_stats['time_sec'])
        memories.append(mem_stats['peak_kb'])
        successes.append(best_state is not None and None not in best_state )


    #statistics
    print(f"Success Rate: {np.mean(successes):.2%} (± {1.96*np.std(successes)/np.sqrt(num_itt):.2%})")
    print(f"Median Time: {np.median(times):.6f}s ± {np.std(times):.6f}s")
    print(f"Median Memory: {np.median(memories):.2f} KB")
    print(f"95th Percentile Time: {np.percentile(times, 95):.4f}s")
    
    
    
   
    


if __name__ == "__main__":
    # Run single comparison
    main()
    
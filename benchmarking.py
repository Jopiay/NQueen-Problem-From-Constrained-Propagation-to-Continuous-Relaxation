import numpy as np
import matplotlib.pyplot as plt
import time
import tracemalloc
import gc 


"""
DISCLAIMER!!!
everything works properly.
as for the shaded parts, i have done so becuase in the testing phase i wanted to track the memory 
with as much efficiency as i could that is why i discluded any unnecassary code that would affect the concumption
of the algorithms' usage of memory

"""

    
    

class TimeProfile():
    def __init__(self, func: callable):
        self.func = func
        self.stats_history = []

    def __call__(self, *args, **kwds):
        start = time.perf_counter()

        try: 

            result = self.func(*args, **kwds)
            end = time.perf_counter()
            total_time = end - start
        except Exception as e:
            return e
        if isinstance(result, tuple) and len(result) >= 2 and isinstance(result[-1], dict):
            *original_data, stats_dict = result
            stats_dict['time_sec'] = total_time
            self.stats_history.append(stats_dict)

            return (*original_data, stats_dict)
        else:
            stats_dict = {'time_sec': total_time}
            self.stats_history.append(stats_dict)
            if isinstance(result, tuple):
                return(*result, stats_dict)
            else:
                return result, stats_dict
        
        


class MemoryProfile():
    def __init__(self, func: callable):
        self.func = func
        self.stats_history = []


    def __call__(self, *args, **kwds):
        gc.collect()
        tracemalloc.start()

        baseline = tracemalloc.get_traced_memory()[0]

        try:
            result = self.func(*args, **kwds)
       
        except Exception as e:
            tracemalloc.stop()
            raise e
        finally:
            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            run_stats = {
                'peak_kb': (peak - baseline) / 1024,
                'current_kb': (current - baseline) / 1024,
                'raw_peak_kb': peak / 1024,  # Total process memory
                # Keep MB for large problems if needed:
                'peak_mb': (peak - baseline) / (1024**2),
                'current_mb': (current - baseline) / (1024**2),
            }
        
            self.stats_history.append(run_stats)
        
        if isinstance(result, tuple):
            return (*result, run_stats)
        else:
            return result, run_stats
        
    



# n_values = [4, 8, 12, 15, 20]
# hc_success = [0.60, 0.30, 0.25, 0.05, 0.05]
# sa_success = [1.00, 0.90, 0.50, 0.30, 0.15]
# btfc_success = [1.00, 1.00, 1.00, 1.00, 1.00]
# gp_success = [0.45, 0.00, 0.00, 0.00, 0.00]

# plt.figure(figsize=(10, 6))
# plt.plot(n_values, hc_success, 'o-', label='Hill Climbing', linewidth=2)
# plt.plot(n_values, sa_success, 's-', label='Simulated Annealing', linewidth=2)
# plt.plot(n_values, btfc_success, '^-', label='BT-FC', linewidth=2)
# plt.plot(n_values, gp_success, 'x-', label='Gradient Projection', linewidth=2)

# plt.xlabel('Problem Size (n)')
# plt.ylabel('Success Rate')
# plt.title('Algorithm Success Rate vs Problem Size')
# plt.legend()
# plt.grid(True, alpha=0.3)
# plt.axvline(x=8, color='red', linestyle='--', alpha=0.7, label='Phase Transition 1')
# plt.axvline(x=13, color='orange', linestyle='--', alpha=0.7, label='Phase Transition 2')
# plt.show()



# # Median runtimes from Table 1
# hc_times = [0.0157, 0.4557, 2.4691, 13.0497, 37.5712]
# sa_times = [0.0335, 0.6080, 2.2994, 3.8715, 13.5556]
# btfc_times = [0.000099, 0.001295, 0.004417, 0.030515, 7.914077]
# gp_times = [0.5081, 2.6095, 13.5378, 19.5625, 28.8833]

# plt.figure(figsize=(10, 6))
# plt.loglog(n_values, hc_times, 'o-', label='Hill Climbing')
# plt.loglog(n_values, sa_times, 's-', label='Simulated Annealing') 
# plt.loglog(n_values, btfc_times, '^-', label='BT-FC')
# plt.loglog(n_values, gp_times, 'x-', label='Gradient Projection')

# plt.xlabel('Problem Size (n)')
# plt.ylabel('Median Runtime (seconds)')
# plt.title('Algorithm Runtime Scaling (Log-Log Scale)')
# plt.legend()
# plt.grid(True, alpha=0.3)
# plt.show()


# hc_memory = [2.13, 8.43, 22.12, 39.47, 84.92]
# sa_memory = [0.80, 0.95, 1.01, 1.07, 1.13]
# btfc_memory = [4.61, 29.67, 78.53, 122.48, 287.53]
# gp_memory = [11.32, 11.48, 11.63, 11.75, 11.95]

# plt.figure(figsize=(10, 6))
# plt.plot(n_values, hc_memory, 'o-', label='Hill Climbing')
# plt.plot(n_values, sa_memory, 's-', label='Simulated Annealing')
# plt.plot(n_values, btfc_memory, '^-', label='BT-FC') 
# plt.plot(n_values, gp_memory, 'x-', label='Gradient Projection')

# plt.xlabel('Problem Size (n)')
# plt.ylabel('Memory Usage (KB)')
# plt.title('Algorithm Memory Usage vs Problem Size')
# plt.legend()
# plt.grid(True, alpha=0.3)
# plt.show()


# # For n=12 example
# categories = ['Success Rate', 'Speed', 'Memory', 'Reliability', 'Scalability']
# hc_scores = [0.25, 0.3, 0.8, 0.2, 0.2]  # Normalized scores
# sa_scores = [0.50, 0.6, 1.0, 0.5, 0.5]
# btfc_scores = [1.00, 1.0, 0.6, 1.0, 1.0]
# gp_scores = [0.00, 0.1, 0.9, 0.0, 0.1]

# angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
# hc_scores += hc_scores[:1]
# sa_scores += sa_scores[:1]
# btfc_scores += btfc_scores[:1]
# gp_scores += gp_scores[:1]
# angles += angles[:1]

# fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection='polar'))
# ax.plot(angles, hc_scores, 'o-', label='HC')
# ax.plot(angles, sa_scores, 's-', label='SA')
# ax.plot(angles, btfc_scores, '^-', label='BT-FC')
# ax.plot(angles, gp_scores, 'x-', label='GP')
# ax.fill(angles, btfc_scores, alpha=0.1)
# ax.set_xticks(angles[:-1])
# ax.set_xticklabels(categories)
# plt.title('Algorithm Performance Profile (n=12)')
# plt.legend(loc='upper right')
# plt.show()
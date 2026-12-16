from intermediate_value_theorem import bisection, func_4#, ivt, split_function
from newton_method import newton#, derivative
from false_position import false_position
from time import perf_counter
import numpy as np
import pandas as pd

def race(func, interval=[0,1], epsilon=0.01):
    
    print(func)
    
    ########## Bisection
    start = perf_counter()
    bi_guess = bisection(func, interval, epsilon)
    end = perf_counter()
    
    if type(bi_guess)==str:
        return 'IVT cannot guarantee zeroes on this interval'
    
    bi_time = end - start
    
    ########## False Position
    start = perf_counter()
    fp_guess = false_position(func, interval, epsilon)
    end = perf_counter()
    
    fp_time = end - start
    
    ########## Newton
    start = perf_counter()
    newton_guess = newton(func, interval, epsilon)
    end = perf_counter()
    
    newton_time = end - start
    """
    print('\n===================================',
          f'\nBisection\nTime ran: {bi_time} sec\nIterations: {bi_guess[1]}\nGuess: {bi_guess[0]}',
          '\n===================================', 
          f'\nFalse Position\nTime ran: {fp_time} sec\nIterations: {fp_guess[1]}\nGuess: {fp_guess[0]}',
          '\n===================================', 
          f'\nNewton\nTime ran: {newton_time} sec\nIterations: {newton_guess[1]}\nGuess: {newton_guess[0]}')
    """
    
    results = {'bisection': [bi_time, bi_guess[1], bi_guess[0]],
               'false_position': [fp_time, fp_guess[1], fp_guess[0]],
               'newton': [newton_time, newton_guess[1], newton_guess[0]]}
    
    return results

"""
Edge case: f(x) = -4x**3 - 2x**2 + 8x on [-3,4]
All methods get a different answer...
but they're ALL correct.

For this project, I will count this as a sucessess. However, it should be noted
that if there are methods that want to trend towards non-trivial solutions
(i.e. non-zero), that the system I've set up doesn't specify that.
"""



def random_polyn():
    degree = np.random.randint(1,10,1)
    
    rands = np.random.randint(-10, high=10, size=degree)
    #print(np.poly1d(rands))
    return np.poly1d(rands)


def random_interval():
    a = np.random.randint(-10,0)
    b = np.random.randint(1,10)
    interval = [a,b]
    #print(interval)
    return interval



test_dict  = {'First': 1, 'Second': 2, 'Third': 3}
test_dict2 = {'Uno': [1.0, 1.1], 'Dos': [2.0, 2.2], 'Tres': [3.0, 3.3]}

test_dict['Third'] += 1

def competition(n_results=100, epsilon=0.01):
    
    i = 0
    
    scores = pd.DataFrame(np.zeros((n_results,6), dtype=np.int_), 
                          columns=['bisection_time', 'bisection_iters',
                                   'false_position_time', 'false_position_iters',
                                   'newton_time', 'newton_iters'])#, 'time_rank', 'iter_rank'])
    
    while i < n_results:
        results = race(random_polyn(), random_interval(), epsilon)
        #print('i is',i)
        #print("Race done! Results:")
        #print(results)
        
        if type(results)==str:
            pass
        
        else:
            for key in results.keys():
                method_result = results[key]
                
                scores.loc[i, f'{key}_time']  = method_result[0]
                scores.loc[i, f'{key}_iters'] = method_result[1]
            
            i += 1
        #
    #
    
    return scores

np.random.seed(42)
pd.set_option('display.max_columns', None)

test1 = competition(10)
print(test1)

for col in test1:
    print(f'Sum of {col}: {np.sum(test1[col])}')

test2 = competition(100)
print(test2)

for col in test2:
    print(f'Sum of {col}: {np.sum(test2[col])}')


test3 = competition(epsilon=0.0001)
print(test3)

for col in test3:
    print(f'Sum of {col}: {np.sum(test3[col])}')
    
    
test4 = competition(1000, epsilon=0.0001)
print(test4)

for col in test4:
    print(f'Sum of {col}: {np.sum(test4[col])}')


"""
        if type(results)!=str:
            score(func, results, scores)
            
        
        
        
    pass
"""









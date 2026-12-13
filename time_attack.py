from intermediate_value_theorem import bisection, func_4#, ivt, split_function
from newton_method import newton#, derivative
from false_position import false_position
from time import perf_counter
import numpy as np
import pandas as pd

def race(func, interval=[0,1], epsilon=0.01):
    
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
    
    print('\n===================================',
          f'\nBisection\nTime ran: {bi_time} sec\nIterations: {bi_guess[1]}\nGuess: {bi_guess[0]}',
          '\n===================================', 
          f'\nFalse Position\nTime ran: {fp_time} sec\nIterations: {fp_guess[1]}\nGuess: {fp_guess[0]}',
          '\n===================================', 
          f'\nNewton\nTime ran: {newton_time} sec\nIterations: {newton_guess[1]}\nGuess: {newton_guess[0]}')
    
    results = {'Bisection': [bi_time, bi_guess[1], bi_guess[0]],
               'False_Position': [fp_time, fp_guess[1], fp_guess[0]],
               'Newton': [newton_time, newton_guess[1], newton_guess[1]]}
    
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
    print(np.poly1d(rands))
    return np.poly1d(rands)


def random_interval():
    a = np.random.randint(-10,0)
    b = np.random.randint(1,10)
    interval = [a,b]
    print(interval)
    return interval


def score(func, results, scores):
    times = []
    iters = []
    guess = []
    methods = list(results.keys())
    
    for method in methods:
        result = results[method]
        
        times.append(result[0])
        iters.append(result[1])
        guess.append(result[2])
    #
    
    sorted_times = sorted(times)
    sorted_iters = sorted(iters)
    sorted_guess = sorted(guess)
    
    for method_iter in len(methods):
        for result_iter in len(results):
            
            if times[result_iter] == sorted_times[method_iter]:
                scores[methods[method_iter]][result_iter] += (method_iter+1)
                
            if iters[result_iter] == sorted_iters[method_iter]:
                scores[methods]
            
    
    pass


test_dict  = {'First': 1, 'Second': 2, 'Third': 3}
test_dict2 = {'Uno': [1.0, 1.1], 'Dos': [2.0, 2.2], 'Tres': [3.0, 3.3]}

test_dict['Third'] += 1

def competition(funcs, intervals, epsilon=0.01, n_results=100):
    
    i = 0
    
    scores = pd.DataFrame(np.zeros((n_results,6), dtype=np.int_), 
                          columns=['bisection_time', 'bisection_iters',
                                   'false_position_time', 'false_position_iters',
                                   'newton_time', 'newton_iters'])
    
    
    for func in funcs:
        results = race(func, intervals[i], epsilon)
        
        results
        
        if type(results)!=str:
            score(func, results, scores)
            
        
        
        
    pass










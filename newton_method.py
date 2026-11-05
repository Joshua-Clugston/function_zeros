
import numpy as np
from intermediate_value_theorem import ivt, func_4

def newton(function, interval=[0,1], dx=0.01, epsilon=0.01):
    """
    Approximates a zero of a function by means of linear approximation. 
    Developed by Isaac Newton.
    
    Parameters
    ----------
    function : a Python-defined function
    interval : a set of two numbers, either int or float
    dx : a float greater than zero
    epsilon : a float greater than zero

    Returns
    -------
    float : x-value that approximates the function's zero.
    None: returned only if a zero is not guarenteed on the interval.
    """
    init = ivt(function, interval)
    
    if type(init) in (int, float):
        print(f"FINAL GUESS: x={init}, y=0\nIterations: 0")
        return init
    
    elif init == False:
        return None
    
    else:
        guess = (interval[0]+interval[1]) / 2
        i = 1
        
        while abs(function(guess))>epsilon and i<250:
            dydx = derivative(function,guess,dx)
            guess = guess - (function(guess)/dydx)
            i+=1
        #
        
        print(f"FINAL GUESS: x={guess}, y={function(guess)}\nIterations: {i}")
        return guess
#


def derivative(function, x, dx=0.01):
    return (function(x+dx)-function(x))/dx
#

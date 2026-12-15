
import numpy as np

def ivt(function, interval=[0,1]):
    """"
    Use the Intermediate Value Theorem to determine if the given function
    contains at least one zero on the given interval.
    
    Inputs:
    function - a Python-defined function
    interval - a set of two numbers, either int or float
    """
    x1 = interval[0]
    x2 = interval[1]
    y1 = function(x1)
    y2 = function(x2)
    
    
    if y1==0:
        #print("x1 is 0")
        return x1
    elif y2==0:
        #print("x2 is 0")
        return x2
    elif y1/y2 < 0:
        return True
    else:
        return False
#

def split_interval(interval):
    x1 = interval[0]
    x2 = interval[1]
    return [x1, (x1+x2)/2], [(x1+x2)/2, x2]

def func_1(x):
    return x**2 - 4

def func_2(x):
    return (x+2)*(x-1)*(x-3)

def func_3(x):
    return np.sin(x)*np.e**(x)

def func_4(x):
    return (x-5.31)*(x-1.22)*(x+4.98)*(x+9.06)

#result = ivt_zeroes(func_1, [-2, 1])



def bisection(function, interval=[0,1], epsilon=0.01):
    
    init = ivt(function, interval) # See if IVT works
    
    guess_x = (interval[0]+interval[1])/2 # Set initial x guess
    guess_y = function(guess_x) # and then guess's corresponding y val
    
    i = 0
    
    if init == False: # If IVT fails, gives result
        return f"IVT cannot guarentee zeroes on the interval {interval}"
    
    elif init == True: # If IVT works, continue
        
        #print(f"INITIAL:\nInterval={interval} \t Guess={guess_x}, {guess_y}")
        
        while abs(guess_y) > epsilon and i<501:
            i+=1
            #print(f"i={i}\t{guess_y > epsilon}")
            sub_int_1, sub_int_2 = split_interval(interval)
            #print(f"Interval={interval} \t Guess={guess_x}, {guess_y}")
            check = ivt(function, sub_int_1)
            
            if check == True:
                #print("TRUE\tZero found in",sub_int_1)
                interval = sub_int_1
                #print(f"Splitting interval - Interval={interval}")
                guess_x = (interval[0]+interval[1])/2
                guess_y = function(guess_x)
            elif check == False:
                #print("FALSE\tZero found in",sub_int_2)
                interval = sub_int_2
                #print(f"Splitting interval - Interval={interval}")
                guess_x = (interval[0]+interval[1])/2
                guess_y = function(guess_x)
            else:
                return (check, i)
        #
        #print(f"FINAL GUESS: x={guess_x}, y={guess_y}\nIterations: {i}")
        
        if i>500:
            return (guess_x, 500)
        else:
            return (guess_x, i)
    
    else: # Endpoint yields a zero
       # print(f"FINAL GUESS: x={init}, y=0\nIterations: 0")
        return (init, i)
#

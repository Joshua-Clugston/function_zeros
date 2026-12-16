
import numpy as np
from intermediate_value_theorem import ivt, func_4
import matplotlib.pyplot as plt

np.random.seed(42) 

def false_position(func, interval=[0,1], epsilon=0.01):
    """
    

    Parameters
    ----------
    func : a Python-defined function
    interval :  a set of two numbers, either int or float.
    epsilon : a float greater than zero

    Returns
    -------
    tuple : x-value that approximates the function's zero and number of iterations

    """
    x1 = interval[0]
    x2 = interval[1]
    guess = (x1+x2)/2
    
    ivt_check = ivt(func, interval)
    i = 0
    #print(x1,x2,guess,ivt_check,'\n')
    
    if ivt_check == True:
        
        while abs(func(guess))>epsilon and i<501:
            x3 = x1 - (((x2-x1)*func(x1))/(func(x2)-func(x1)))
            
            ivt_check = ivt(func, [x1, x3])
            
            #print(x1,x2,x3,ivt_check, i)
            
            i += 1
            
            if ivt_check==True:    # If zero is in first interval
                x2=x3
                guess = x3
                
            elif ivt_check==False: # If zero is in second interval
                x1=x3
                guess = x3
                
            else:
                guess = ivt_check
                break
        #
        
        if i>=500:
            return (guess,500)
        else:
            return (guess, i)
        
    elif ivt_check == False:
        return f'Cannot guarantee zero on the interval {interval}'
    
    else:
        return (ivt_check, i)
    #
    

#

####################
#Trouble-shooting    

def track_false_position(func, interval=[0,1], epsilon=0.01):
    """
    Parameters
    ----------
    func : TYPE
        DESCRIPTION.
    interval : TYPE, optional
        DESCRIPTION. The default is [0,1].
    epsilon : TYPE, optional
        DESCRIPTION. The default is 0.01.

    Returns
    -------
    None.


    Parameters
    ----------
    func : a Python-defined function
    interval :  a set of two numbers, either int or float.
    epsilon : a float greater than zero

    Returns
    -------
    tuple : x-value that approximates the function's zero and number of iterations
    """

    x1 = interval[0]
    x2 = interval[1]
    guesses = []
    guess = (x1+x2)/2
    
    guesses.append(guess)
        
    ivt_check = ivt(func, interval)
    i = 0
    #print(x1,x2,guess,ivt_check,'\n')
    
    if ivt_check == True:
        
        while abs(func(guess))>epsilon and i<1001:
            x3 = x1 - (((x2-x1)*func(x1))/(func(x2)-func(x1)))
            
            ivt_check = ivt(func, [x1, x3])
            
            #print(x1,x2,x3,ivt_check, i)
            
            i += 1
            
            if ivt_check==True:    # If zero is in first interval
                x2=x3
                guess = x3
                
            elif ivt_check==False: # If zero is in second interval
                x1=x3
                guess = x3
                
            else:
                guess = ivt_check
                guesses.append(guess)
                break
            
            guesses.append(guess)
        #
        
        if i>=1001:
            return (guess, guesses, -1)
        else:
            return (guess, guesses, i)
        
    elif ivt_check == False:
        return f'Cannot guarantee zero on the interval {interval}'
    
    else:
        return (ivt_check, i)
    #
#




def test_func():
    return np.poly1d([-8, -10, -8, -6, 4, 3])


guess, guesses, i = track_false_position(test_func(), [-6,9])

y_vals = np.apply_along_axis(test_func(), 0, guesses)



x = np.linspace(-5, 3, 1000)
y = test_func()(x)

plt.plot(x, y)
plt.show()

fig = plt.figure()
plt.xlabel('x')
plt.ylabel('y')
#ax = fig.gca()

plt.plot(x, y)
plt.plot(guesses,y_vals, 'ro')


iters = np.array(range(0,len(guesses)))


plt.plot(iters, guesses)


# False Position does indeed converge. However, it may take a while for some
# functions, especially given what epsilon is.






























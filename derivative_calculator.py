import numpy as np

def power_rule(expression):
    num = str(expression).replace("x^", "")
    if int(num) == round(float(num)):
        new_num = int(num) - 1
    else:
        new_num = float(num) - 1
    
    return num+"x^"+str(new_num)
#


def trig_der(function):
    name = str(function)[0:3]
    
    if name == "sin":
        return "cos(x)"
    elif name == "cos":
        return '-sin(x)'
    elif name == "tan":
        return "sec(x)**2"
    elif name == "cot":
        return "-csc(x)**2"
    elif name == "sec":
        return "sec(x)*tan(x)"
    elif name == "csc":
        return "-csc(x)*cot(x)"
    else:
        raise ValueError("Function is not trigonometric")
#


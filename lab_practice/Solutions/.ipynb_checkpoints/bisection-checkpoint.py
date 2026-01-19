#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def bisection(f, a, b, delta=1e-6):
    """
    Function: bisection

    Description: Tries to find the root of the function x in the interval (a,b)

    Input: f - the function
           a - start of region of interest (RoI)
           b - end of RoI
           delta - stopping criteria when |f(c)| < delta
    """

    MAXITER = 1e6
    
    if f(a) * f(b) > 0:
        print("Poor starting condition - require f(a)f(b) < 0")
        return np.nan

    c = (a+b)/2
    
    iter = 0
    while np.abs(f(c)) > delta:
        if f(a)*f(c) > 0:
            a = c
        else:
            b = c

        c = (a+b)/2

        iter += 1

        if iter > MAXITER:
            print("MAXITER exceeded without finding solution")
            return np.nan

    # Otherwise f(c) < delta, so return the root
    return c


def f(x):
    """
    Function: f

    Description: Implements the function for which we wish to determine the root

    Inputs: x - function variable

    Returns: f(x)
    """
    fx = (16*np.power(x,4)) - (48*np.power(x,2)) + 12
    return fx

h = 0.01
x = np.arange(-2,2,h)
y = f(x)
plt.plot(x,y)
plt.grid()
#plt.ylim(-2,2)
plt.show()

a, b = 0.4, 0.75
root = bisection(f, a, b)
print("Root of f(x) between %.2f and %.2f is %.7f" % (a, b, root))

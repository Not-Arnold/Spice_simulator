#!/usr/bin/python

import numpy as np

def secant(f, x0, h=0.001):
    """
    Function: secant

    Description: Implements the secant equation to ascertain root of function

    Inputs: f - function for which root is to be found
            x0 - initial guess
            h - desired step size

    Returns: root - approximation to root or NaN if no root found within MAXITER
    """

    MAXITER = 1e6
    ABSTOL = 1e-6
    
    iter = 0
    xn = x0

    while iter < MAXITER:
        xn1 = xn - ((h*f(xn)) / (f(xn+h) - f(xn)))
        
        if np.abs(xn1-xn) < ABSTOL:
            root = xn1
            return xn1

        xn = xn1
        iter += 1
    
    # Got here due to MAXITER exceeded so
    return np.nan


def f(x):
    """
    Function: f

    Description: Implements the function for which we wish to determine the root

    Inputs: x - function variable

    Returns: f(x)
    """

    fx = np.power(x,2) - 11.3
    return fx

def g(x):
    """
    Function: f

    Description: Implements the function for which we wish to determine the root

    Inputs: x - function variable

    Returns: g(x)
    """

    gx = np.power(x,3) - (3 * np.power(x,2)) + (2 * x) + 6
    return gx



x0 = 3.0
root = secant(f, x0)
print("Root of f(x) close to 3.0 is: %.5f" % root)

x0 = -1.5
root = secant(g, x0)
print("Root of g(x) close to -1.5 is %.5f" % root)

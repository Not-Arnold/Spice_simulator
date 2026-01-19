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

def test_f(x):
    """
    Function: test_f()

    Description: Test function for testing secant method

    Input: x

    Returns: f(x)
    """
    fx = np.power(x,4) - (3 * np.power(x,2)) + (7 * x) + 5    
    return fx
    

if __name__ == "__main__":
    print("Testing code - running the module as a script")
    
    x0 = -2.0
    root = secant(test_f, x0)
    print("Root of f(x) close to -2.0 is: %.5f" % root)

#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def f(x):
    """
    Function: f(x)

    Description: Returns the value of the polynomial
                 f(x) = -(x+3)^3 * (x-1)^3

    Input: x

    Returns: f(x)
    """
    fx = -1.0 * np.power(x+3,3) * np.power(x-1,3)
    return fx


x = np.arange(-3.2,1.2,0.01)
fx = f(x)

plt.plot(x, fx)
plt.grid()
plt.xlim(-3.2,1.2)
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.savefig('./images/polynomial.jpg')

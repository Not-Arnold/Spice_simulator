#!/usr/bin/python

import numpy as np

def f(x):
    return (x+3) * np.power(x-2, 2) * np.power(x+1, 3)

def simpson(f, h):
    summation = 0
    summation = f[0] + f[-1] # end points
    
    for i in range(1, f.size-1):
        if i%2 == 1:
            summation = summation + 4*f[i]
        elif i%2 == 0:
            summation = summation + 2*f[i]
        else:
            print("Error")

    return (h/3) * summation

a, b = (-1.0, 2.0)
N = 16
h = (b-a)/N
x = np.arange(a, b+h, h)

integral = simpson(f(x), h)
print(integral)

# If N=1024, answer agrees with Wolfram 45.1286

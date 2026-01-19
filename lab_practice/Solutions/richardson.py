#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def find_index(x_arr, val):
    i = 0
    for x in x_arr:
        if x == val:
            return i

        i = i + 1
        
    return np.nan

def richardson(x, f, x0):
    h = x[1] - x[0]
    i = find_index(x, x0 ) 
    fpp = -1*f[i-2] + 16*f[i-1] - 30*f[i] + 16*f[i+1] - f[i+2]
    fpp = fpp / (12*np.power(h,2))
    
    return fpp

data = np.loadtxt('./scripts/diff_data.csv', delimiter=',')
x = data[:,0]
y = data[:,1]
x0 = 1.7

answer = richardson(x, y, x0)
print(answer)

# Ideal answer based on derivative
# f(x) = x^2 (x+2) (x-4)
# f''(x) = 12x^2 - 12x - 16
print(12*np.power(x0,2) -(12*x0) - 16)

#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def f(x,y):
    return x**2 + y

xstart, xend = (0, 2)
h = 0.01

x = np.arange(xstart, xend+h, h)
y = np.zeros(np.size(x))

# Set the initial condition
y[0] = 2

# Euler process
for n in range(0, np.size(y)-1):
    y[n+1] = y[n] + h*f(x[n],y[n])

plt.plot(x,y)
plt.show()

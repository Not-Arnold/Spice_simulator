#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def f(t, y):
    return np.cos(2*t) * np.sin(3*t) + y

def euler(f, t, y0):
    h = t[1] - t[0]
    y = np.zeros(t.size)
    y[0] = y0
    
    for i in range(0, t.size - 1):
        y[i+1] = y[i] + (h * f(t[i], y[i]))

    return y
    

h = 0.001
y0 = np.pi/4
tstart, tend = (0, 2*np.pi)
t = np.arange(tstart, tend + h, h)
y = euler(f, t, y0)
answer = y[-1]
print(answer)

# agrees with Wolfram Alpha
# Runge-Kutta method, dy/dx = cos(2*x) * sin(3*x) + y, y(0) = pi/4, from 0 to 2*pi, h = .001

plt.plot(t,y)
plt.show()

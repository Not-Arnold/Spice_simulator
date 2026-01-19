#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return np.power(x,2) * np.power(x+2,1) * np.power(x-4,1)

h = 0.01
x = np.arange(-2.5, 4.0+h, h)
y = f(x)

np.savetxt('./scripts/diff_data.csv', np.c_[x, y], \
           delimiter=',', fmt='%.4f, %.18e')

data = np.loadtxt('./scripts/diff_data.csv', delimiter=',')
x1 = data[:,0]
y1 = data[:,1]

plt.plot(x1,y1)
plt.show()

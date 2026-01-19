#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def y_anl(t):
    return -2/np.power(4*t -4 + 5*np.exp(-t),1/3)

x = np.arange(-8,8,0.5)
y = np.arange(-2.2,0,0.1)
X,Y = np.meshgrid(x,y)

# derivative
dy = (1/6)*(2*Y + (X*np.power(Y,4)))
dx = np.ones(dy.shape)
# Normalised arrows
dyu = dy/np.sqrt(dx**2 + dy**2)
dxu = dx/np.sqrt(dx**2 + dy**2)

plt.quiver(X,Y, dx, dy)

h = 0.1
t = np.arange(-8, 8+h, h)
y = y_anl(t)
plt.plot(t, y, 'b', label='Analytical')

plt.xlabel('x')
plt.ylabel(r'$\frac{dy}{dx}$')
plt.xlim(-8,8)
plt.ylim(-2.2,0)
plt.title(r'Direction Field for Bernoulli Non-Linear ODE')
plt.savefig('./images/bernoulli_direction.jpg')
#plt.show()

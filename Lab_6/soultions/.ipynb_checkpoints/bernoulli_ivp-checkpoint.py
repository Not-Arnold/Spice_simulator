#!/usr/bin/python

import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as sci

def f(t,y):
    return (1/6)*((2*y) + t*np.power(y,4))

def y_anl(t):
    return -2/np.power(4*t -4 + 5*np.exp(-t),1/3)


def euler(f, t, y0):
    h = t[1] - t[0]
    y = np.zeros(t.size)
    y[0] = y0
    
    for i in range(0, t.size - 1):
        y[i+1] = y[i] + (h * f(t[i], y[i]))


    return y
        
t_span = (-8.0, 8.0)
h = 0.1
t_eval = np.arange(t_span[0], t_span[1], h)
y0 = [-0.08, -0.081]

sol = sci.solve_ivp(fun=f, t_span=t_span, y0=y0, method='RK45', t_eval=t_eval)
# Numerical Solutions
plt.plot(sol.t, sol.y[0], 'r', label='RK45 IC=-0.080')
plt.plot(sol.t, sol.y[1], 'g', label='RK45 IC=-0.081')

y0 = -0.08
h = 0.1
t = np.arange(t_span[0], t_span[1]+h, h)
y = euler(f, t, y0)

plt.plot(t, y, 'k', label='Euler h=0.1')

y = y_anl(t)
plt.plot(t, y, 'b', label='Analytical')

plt.legend()
plt.xlabel('t')
plt.ylabel('y(t)')
plt.grid()
plt.xlim(t_span[0], t_span[1])
plt.title(r'Solutions for $6\frac{dy}{dt}-2y = ty^4$ for $y(t=-8)=-0.08$')
plt.savefig('./images/bernoulli_ivp.jpg')
#plt.show()

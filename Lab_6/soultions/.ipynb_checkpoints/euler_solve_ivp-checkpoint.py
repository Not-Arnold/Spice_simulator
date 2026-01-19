#!/usr/bin/python

import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as sci

def f(t,y):
    return -y*t + 13*np.sin(t)


def euler(f, t, y0):
    h = t[1] - t[0]
    y = np.zeros(t.size)
    y[0] = y0
    
    for i in range(0, t.size - 1):
        y[i+1] = y[i] + (h * f(t[i], y[i]))


    return y
        
t_span = (0.0, 10.0)
h = 0.1
t_eval = np.arange(t_span[0], t_span[1]+h, h)

y0 = [1.5]

sol = sci.solve_ivp(fun=f, t_span=t_span, y0=y0, method='RK45', t_eval=t_eval)
# Numerical Solutions
plt.plot(sol.t, sol.y[0], 'r', label='RK45 y0=1.5')

y0 = 1.5
h = 0.1
t = np.arange(t_span[0], t_span[1]+h, h)
y = euler(f, t, y0)

plt.plot(t, y, label='Euler h=0.1')

plt.legend()
plt.xlabel('t')
plt.ylabel('y(t)')
plt.grid()
plt.xlim(t_span[0], t_span[1])
plt.title(r'Solutions for $\frac{dy}{dt}=-yt + 13sin(t)$ for $y_0=1.5$')
plt.savefig('./images/euler_solve_ivp.jpg')
#plt.show()

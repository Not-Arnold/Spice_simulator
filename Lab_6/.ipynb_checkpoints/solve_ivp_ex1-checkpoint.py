#!/usr/bin/python

import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as sci

# Function dy/dt we are interested in - must be in the form f(t,y)
def f(t, y):
    return y

t_span = (0.0, 2.0)
h = 0.1
t_eval = np.arange(t_span[0], t_span[1]+h, h)

y0 = [2.5, 3.0, 3.5]

sol = sci.solve_ivp(fun=f, t_span=t_span, y0=y0, method='RK45', t_eval=t_eval)
# Numerical Solutions
plt.plot(sol.t, sol.y[0], 'r', label='RK45 y0=2.5')
plt.plot(sol.t, sol.y[1], 'g', label='RK45 y0=3.0')
plt.plot(sol.t, sol.y[2], 'b', label='RK45 y0=3.5')

# Analytical solution
y_a1 = 2.5*np.exp(t_eval)
plt.plot(t_eval, y_a1, 'ro', markerfacecolor='none', label='Anl y0=2.5')

plt.xlim(t_span[0], t_span[1])
plt.ylim(0, 30)
plt.grid()
plt.xlabel('t')
plt.ylabel('y(t)')
plt.legend()
plt.title(r'Solutions for $\frac{dy}{dt}=y$ for $y_0 \in [2.5, 3.0, 3.5]$')
plt.savefig('./images/solve_ivp_ex1.jpg')
#plt.show()

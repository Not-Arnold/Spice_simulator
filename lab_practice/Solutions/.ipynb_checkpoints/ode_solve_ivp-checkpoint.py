#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as sci

def dU_dt(t, U): # U(t) = (x(t), y(t))
    x = U[0]
    y = U[1]
    dx_dt = 0.4*x - 0.2*y
    dy_dt = 0.1*x + 0.1*y
    Unext = (dx_dt, dy_dt) 
    return Unext

x0 = 6000
y0 = 3500
U0 = (x0, y0)

t_span = (0.0, 3.0)
h = 0.01
t_eval = np.arange(t_span[0], t_span[1], h)

sol = sci.solve_ivp(fun=dU_dt, t_span=t_span, y0=U0, method='RK45', t_eval=t_eval)
#plt.plot(sol.t, sol.y[0], label='q(t)')
#plt.plot(sol.t, sol.y[0], 'r', label='RK45')
#plt.show()
answer = sol.y[0][-1]
print(answer)

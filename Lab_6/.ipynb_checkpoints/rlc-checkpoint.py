#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as sci

def v(t):
    if t > 0:
        return 6.0
    else:
        return 0.0

def dU_dt(t, U): # U(t) = (q(t), i(t)=q'(t))
    q = U[0]
    i = U[1]
    R = 4
    L = 1
    C = 1/13
    di_dt = 1/L*(v(t) - q/C - R*i)
    dq_dt = i
    Unext = (dq_dt, di_dt) 
    return Unext

q0 = 0
i0 = 0
U0 = (q0, i0)

t_span = (0, 3)
h = 0.01
t_eval = np.arange(t_span[0], t_span[1], h)
U0 = [0, 0]

sol = sci.solve_ivp(fun=dU_dt, t_span=t_span, y0=U0, method='RK45', t_eval=t_eval)
#plt.plot(sol.t, sol.y[0], label='q(t)')
plt.plot(sol.t, sol.y[1], 'r', label='RK45')

h = 0.1
t_eval = np.arange(t_span[0], t_span[1], h)
ia = 2*np.exp(-2*t_eval)*np.sin(3*t_eval)
plt.plot(t_eval, ia, 'go', markerfacecolor='none', label='Analytic')
plt.xlim(0,3)
plt.legend()
plt.xlabel('t')
plt.ylabel('i(t)')
plt.title('Current flowing in Series RLC circuit due to step voltage input')
plt.grid()
plt.savefig('./images/rlc.jpg')
#plt.show()

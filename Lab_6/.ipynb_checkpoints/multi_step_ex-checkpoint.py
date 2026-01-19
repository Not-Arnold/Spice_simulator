#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def f(t,y):
    return y - t**2 + 1

def f_t(t,y):
    return -2*t

def f_y(t,y):
    return 1

def taylor(ti, yi, h):
    yip1 = yi + (h * f(ti, yi)) + \
        ( h**2 / 2) * ( f_t(ti, yi) + ( f_y(ti, yi) * f(ti, yi)) )
    return yip1

def adams_bashforth(t, y):
    # t and y have 2 elements each
    h = t[1]-t[0]
    i = 1
    return y[i] + (3/2)*h*f( t[i], y[i] ) - (h/2)*f( t[i-1], y[i-1])

def adams_moulton(t, y):
    h = t[1] - t[0]
    i = 1
    return y[i] + (5*h/12)*f(t[i+1], y[i+1]) + (2*h/3)*f(t[i], y[i]) \
        - (h/12)*f(t[i-1], y[i-1])

# Simulation parameters
t0, tend, y0, h = 0, 2.0, 0.5, 0.5

t = np.arange(t0, tend+h, h)
y = np.zeros(t.size)    

# Seed the process
# be careful on bounds e.g. t[0:2] is t[0] and t[1]
print("Seeding")
y[0] = y0
print("Initial condition: t[0] = %.4f, y[0] = %.4f" % (t[0],y[0]))
y[1] = taylor(t[0], y[0], h)
print("Taylor step: t[1] = %.4f, y[1] = %.4f" % (t[1],y[1]))
y[2] = adams_bashforth(t[0:2], y[0:2])   # y[2] temporarily holds y*[2]
print("AB: t[2] = %.4f, y[2] = %.4f" % (t[2],y[2]))
y[2] = adams_moulton(t[0:3],y[0:3])      # now it holds the correct value
print("AM: t[2] = %.4f, y[2] = %.4f" % (t[2],y[2]))
print("Seeding complete")

# Cycle back and forth between AB and AM until tend
for i in range(3, t.size):
    y[i] = adams_bashforth(t[i-2:i], y[i-2:i])
    print("AB: t[%d] = %.4f, y[%d] = %.4f" % (i, t[i], i, y[i]))
    y[i] = adams_moulton(t[i-2:i+1], y[i-2:i+1]) 
    print("AM: t[%d] = %.4f, y[%d] = %.4f" % (i, t[i], i, y[i]))

yana = t**2 + 2*t - 0.5*np.exp(t) + 1

plt.plot(t, y, 'b', label='T/AB/AM')
plt.plot(t, yana, 'ro', mfc='none', label='Analytic')
plt.legend()
plt.grid()
plt.xlim(t0, tend)
plt.xlabel('t')
plt.ylabel(r'$y(t)$')
plt.title(r'IVP: $\frac{dy}{dt} = y - t^2 + 1$, $y(t=0)=0.5$, $h=0.1$')
#plt.savefig('./images/multi_step_ex.png')
#plt.show()

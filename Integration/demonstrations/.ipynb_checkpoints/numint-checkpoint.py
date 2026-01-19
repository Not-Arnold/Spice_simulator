#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def int_f(a,b):
   def I(x):
       return (-x**7)/7 - x**6 - (3*x**5)/5 + 7*x**4 + 3*x**3 - 27*x**2 + 27*x

   return I(b) - I(a)
   
def simpson_error(a, b, N):
    x = np.linspace(a, b, N)
    f4 = -360*x**2 - 720*x - 72
    max_f4 = np.max( np.abs( f4 ) )
    h = (b-a)/N
    error = max_f4 * h**4 * (b-a) / 180
    return error

def f_expand(x):
    return -x**6 - 6*x**5 - 3*x**4 + 28*x**3 + \
        9*x**2 - 54*x + 27

def f(x):
    return -1 * (x+3)**3 * (x-1)**3

def plotf():
    x = np.arange(-3,1,0.001)
    fx = f(x)
    fex = f_expand(x)
    plt.plot(x, fx, 'b')
    plt.plot(x[::100], fex[::100], 'go')
    plt.grid()
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.title(r'$f(x)=-(x+3)^3 (x-1)^3$')
    plt.show()

def rect(f, a, b, N):
    h = (b-a)/N
    x = np.arange( a + (h/2), b, h)
    fx = f(x)
    J = h * np.sum(fx)
    return J

def trap(f, a, b, N):
    h = (b-a)/N
    x = np.arange( a, b+h, h)
    fx = f(x)
    J = (h/2)*fx[0] + h*np.sum(fx[1:-1]) + (h/2)*fx[-1]
    return J

def simpson(f, a, b, N):
    if N%2 != 0:
        print("Error: N must be even")
        return
    
    h = (b-a)/N
    x = np.arange( a, b+h, h)
    fx = f(x)
    J = (h/3) * (fx[0] + 4*np.sum(fx[1:-1:2]) + 2*np.sum(fx[2:-2:2]) + fx[-1])
    return J

if __name__=="__main__":
    #plotf()
    a, b = (-3, 1)
    N = (1000)
    
    JR = rect(f, a, b, N)
    print("Rectangular quadrature   = %.20f" % JR)

    JT = trap(f, a, b, N)
    print("Trapezoidal quadrature   = %.20f" % JT)

    JS = simpson(f, a, b, N)
    print("Simpson quadrature       = %.20f" % JS)

    JS_expand = simpson(f_expand, a, b, N)
    print("Simpson quadrature expd  = %.20f" % JS_expand)
    S_error = simpson_error(a, b, N)
    print("Simpson error bound = %e" % S_error)

    I_f_analytic = int_f(a,b)
    print("Analytical integral = %.20f" % I_f_analytic)

    act_error = I_f_analytic - JS
    print("Actual error = %e" % act_error)

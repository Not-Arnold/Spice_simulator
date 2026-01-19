#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def first_deriv_cd(f, h):
    """
    Function: first_deriv_cd

    Description: Computes the first derivative using the central difference technique
    
    Input:
       f - the function data
       h - the step size

    Output:
       df - derivative of f: first and last values are NaN
    """
    
    N = f.size
    df = np.zeros(N)
    
    for i in range(1,N-1):
        df[i] = (f[i+1] - f[i-1])/(2*h)
    
    df[0] = np.nan
    df[-1] = np.nan
    
    return df

def second_deriv_cd(f, h):
    """
    Function: second_deriv_cd

    Description: Computes the second derivative using the central difference technique
    
    Input:
       f - the function data
       h - the step size

    Output:
       d2f - second derivative of f: first and last values are NaN
    """
    
    N = f.size
    d2f = np.zeros(N)


    for i in range(1,N-1):
        d2f[i] = (f[i+1] - (2*f[i]) + f[i-1])/(h * h)
    
    d2f[0] = np.nan
    d2f[-1] = np.nan
    
    return d2f

def second_deriv_richardson(f, h):
    """
    Function: second_deriv_richardson

    Description: Computes the second derivative using Richardson extrapolation
    
    Input:
       f - the function data
       h - the step size

    Output:
       d2f - second derivative of f: first and last values are NaN
    """
    
    N = f.size
    d2f = np.zeros(N)

    for i in range(2,N-2):
        d2f[i] = ((-1.0*f[i-2]) + (16*f[i-1]) - (30*f[i]) \
                  + (16*f[i+1]) - f[i+2]) / (12 * h * h)
    
    d2f[0] = np.nan
    d2f[1] = np.nan
    d2f[-2] = np.nan
    d2f[-1] = np.nan
    
    return d2f

x, y = np.loadtxt('./scripts/num_diff_data.csv', unpack=True, \
                        delimiter=',', comments='#')
h = x[1] - x[0]

dy_dx_cd = first_deriv_cd( y, h )
d2y_dx2_cd = second_deriv_cd( y, h )
d2y_dx2_richardson = second_deriv_richardson( y, h )

plt.figure(0)
plt.plot(x,y,label='f(x)')
plt.plot(x, dy_dx_cd, label=r'$f^{(1)}(x)$ C.D.')
plt.plot(x, d2y_dx2_cd, label=r'$f^{(2)}(x)$ C.D.')
plt.plot(x, d2y_dx2_richardson, label=r'$f^{(2)}(x)$ Rich.')
plt.grid()
plt.legend()
plt.ylim(-3e4,3e4)
plt.xlabel('x')
plt.ylabel("f(x), f'(x), f''(x)")
plt.tight_layout()
plt.savefig('./images/num_diff_plots.png')

np.savetxt('./scripts/num_diff_sol.csv',
           np.c_[x, y, dy_dx_cd, d2y_dx2_cd,
                 d2y_dx2_richardson], \
           newline='\n', delimiter=',', \
           header='x, y, dy_dx_cd, d2y_dx2_cd, d2y_dx2_richardson')
# np.c_ needed to save in column format

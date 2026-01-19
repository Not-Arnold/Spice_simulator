#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

def fwd_deriv(f, h):
    """
    Function: fwd_deriv

    Description: Calculate the derivative using the forward difference scheme

    Input:
       f - f(x) data from which derivative is to be calculated
       h - step size

    Returns:
       forward derivative - last value will be NaN
    
    Note:
        np.diff returns out[i] = in[i+1] - in[i]
        so there will be one less value in the returned array
        as last value is NaN (not a number)
    """

    forward_diff = np.diff(f) / h
    forward_diff = np.append(forward_diff, np.nan)
    
    return forward_diff

def central_deriv(f, h):
    """
    Function: central_deriv

    Description: Calculate the derivative using the central difference scheme

    Input:
       f - f(x) data from which derivative is to be calculated
       h - step size

    Returns:
        derivative via central difference
    
    Note:
        The returned array is 2 samller than the original array due to the way
        the central difference indexes the data i.e. first and last values are NaN
    """

    N = f.size
    central_diff = np.zeros(N)
    
    for i in range(1, N-1):
        central_diff[i] = (f[i+1] - f[i-1]) / (2*h) 

    central_diff[0] = np.nan
    central_diff[-1] = np.nan
        
    return central_diff

t, y, v, a = np.loadtxt('./scripts/theory.csv', unpack=True, \
                        delimiter=',', comments='#')
h = t[1] - t[0]

# Velocity from displacment:
# Forward and Central Differences and Errors
v_fwd = fwd_deriv(y, h)
v_cd = central_deriv(y, h)
err_v_fwd = v - v_fwd
err_v_cd = v - v_cd

# Acceleration from velocity
# Forward and Central Differences and Errors
a_fwd = fwd_deriv(v_fwd, h)
a_cd = central_deriv(v_cd, h)
err_a_fwd = a - a_fwd
err_a_cd = a - a_cd

fig0, (ax1, ax2) = plt.subplots(2,1,sharex=True)
ax1.plot(t, v, 'k-', label='Theory')
ax1.plot(t, v_fwd, 'r.', label='Forward Difference')
ax1.plot(t, v_cd, 'gx', label='Central Difference')

ax1.grid()
ax1.set_xlim(0,3)
ax1.legend()
ax1.set_ylabel('Velocity [m/s]')
ax1.title.set_text('Velocity vs Time (Theory, Forward and Central Difference)')
ax2.plot(t, err_v_fwd, 'r.', label='Forward Difference Error')
ax2.plot(t, err_v_cd, 'gx', label='Central Difference Error')
ax2.set_xlabel('Time [s]')
ax2.set_ylabel('Error')
ax2.grid()
ax2.legend()
ax2.title.set_text('Error: Forward and Central Difference')
fig0.savefig('./images/velocity_fwd_cd_diff.png')
#plt.show()

fig1, (ax3, ax4) = plt.subplots(2,1,sharex=True)
ax3.plot(t, a, label='Theory')
ax3.plot(t, a_fwd, '.', label='Forward Difference')
ax3.plot(t, a_cd, 'x', label='Central Difference')
ax3.grid()
ax3.set_xlim(0,3)
ax3.legend()
ax4.set_xlabel('Time [s]')
ax3.set_ylabel('Acceleration [m/s^2]')
ax3.title.set_text('Acceleration vs. Time (Theory, Forward and Central Difference)')
ax4.plot(t, err_a_fwd, 'r.', label='Forward Difference Error')
ax4.plot(t, err_a_cd, 'gx', label='Central Difference Error')
ax4.grid()
ax4.legend()
ax4.title.set_text('Error: Forward and Central Difference')
fig1.savefig('./images/acceleration_fwd_cd_diff.png')
#plt.show()

#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt

m = 0.115                      # mass [kg]
D = 0.07                       # diameter [m]
gamma = 0.25                   # drag parameter [Ns^2/m^4]
g = 9.8                        # acceleration due to gravity [m/s^2]

c = gamma * D * D              # drag coefficient

v_ter = np.sqrt( m * g / c)    # terminal velocity
print("Terminal velocity = %.3f m/s" % v_ter)

h = 0.05
t = np.arange(0, 3, h)

y = ( (v_ter * v_ter) / g ) * \
    np.log( np.cosh( g * t / v_ter) ) # distance from drop [m]
v = v_ter * np.tanh( g * t / v_ter )  # velocity [m/s]
a = g * (1 - ( (v * v) / (v_ter * v_ter) ) )

plt.figure(0)
plt.plot(t,y,'o')
plt.grid(visible=True)
plt.xlim(0,3)
plt.xlabel('Time [s]')
plt.ylabel('Distance fallen y(t) [m]')
plt.title('Distance fallen vs time')
plt.savefig('./images/distance.png')

plt.figure(1)
plt.plot(t,v,'x')
plt.grid(visible=True)
plt.xlim(0,3)
plt.xlabel('Time [s]')
plt.ylabel('Velocity [m/s]')
plt.title('Velocity vs time')
plt.savefig('./images/velocity.png')

plt.figure(2)
plt.plot(t,a,'*')
plt.grid(visible=True)
plt.xlim(0,3)
plt.xlabel('Time [s]')
plt.ylabel('Acceleration [m/s^2]')
plt.title('Acceleration vs time')
plt.savefig('./images/acceleration.png')

# Save the data for comparison to numerical estimates
# Remeber to change the pathnames on Windows
np.savetxt('./scripts/theory.csv', np.c_[t, y, v, a], \
           newline='\n', delimiter=',', header='t, y, v, a')   
# np.c_ needed to save in column format

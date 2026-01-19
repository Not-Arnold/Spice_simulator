#!/usr/bin/env python

import numpy as np
import matplotlib.pyplot as plt

tstart, tend = (0.0, 2*np.pi)  # tuple
tstep = (tend - tstart)/1000.0

t = np.arange(tstart, tend, tstep) # numpy array
y = np.sin(t) # numpy array

plt.plot(t, y, label="sin")
plt.title("Sinusoidal example")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude [a.u.]")
plt.xlim(tstart, tend)
plt.legend()
plt.grid()
plt.savefig("./images/basic-numpy.png")
# plt.show() # uncomment to run interactive

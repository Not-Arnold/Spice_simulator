#!/usr/bin/env python

import numpy as np
import matplotlib.pyplot as plt

tstart, tend = (0.0, 2*np.pi)  # tuple
tstep = (tend - tstart)/1000.0

t = np.arange(tstart, tend, tstep) # numpy array
n = np.random.normal(loc=0.0, scale=0.1, size=np.size(t))
y = n + np.cos(10*t) # numpy array

plt.plot(t, y, label="sin")
plt.title("Cosinusoidal example")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude [a.u.]")
plt.xlim(tstart, tend)
plt.legend()
plt.grid()
plt.savefig("./solutions/noisy-cos.png")
# plt.show() # uncomment to run interactive

np.savetxt("./solutions/noisy-cos.csv", np.c_[t,y], delimiter=',')

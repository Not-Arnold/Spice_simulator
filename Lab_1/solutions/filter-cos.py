#!/usr/bin/env python

import numpy as np
import matplotlib.pyplot as plt

def filterSignal(signal, noTaps):
    f_signal = np.array([])

    for i in range(0, np.size(signal)):
        if i < noTaps:
            f_signal = np.append(f_signal, 0.0)
            continue
    
        sampleSum = 0.0
    
        for j in range(0, noTaps):
            sampleSum = sampleSum + signal[i-j]

        filteredSample = sampleSum / noTaps
        f_signal = np.append(f_signal, filteredSample)

    return f_signal
        
fileData = np.loadtxt("./solutions/noisy-cos.csv", delimiter=',')
t, noisySignal = fileData[:,0], fileData[:,1]
tstart, tend = t[0], t[-1]
filteredData10 = filterSignal(noisySignal, 10)
filteredData20 = filterSignal(noisySignal, 20)

plt.plot(t, noisySignal, label="Noisy Data")
plt.plot(t, filteredData10, label="Filtered Data - 10 taps")
plt.plot(t, filteredData20, label="Filtered Data - 20 taps")
plt.title("Filtered  Noisy Signal Example")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude [a.u.]")
plt.xlim(tstart, tend)
plt.legend()
plt.grid()
plt.savefig("./solutions/filtered-noisy.png")
#plt.show() # uncomment to run interactive

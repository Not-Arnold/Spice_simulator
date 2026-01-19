#!/usr/bin/python

import numpy as np
import matplotlib.pyplot as plt


def H7(x):
    """
    Generates the Hermite polynomial H7
    """

    return (128 * np.power(x,7)) - (1344 * np.power(x,5)) + \
        (3360 * np.power(x,3)) - (1680 * x)
    
x = np.arange(-2.75,2.75,0.01)
y = H7(x)
#plt.plot(x, y)
#plot.show()

np.savetxt('./scripts/num_diff_data.csv', np.c_[x, y], \
           newline='\n', delimiter=',', header='x, y')
# np.c_ needed to save in column format

#!/usr/bin/python

import een1027 as ee
import numpy as np

def f(x):
    fx = np.power(x,2) - 11.3
    return fx

x0 = 3.0
root = ee.secant(f, x0)
print("Root of f(x) close to 3.0 is: %.5f" % root)

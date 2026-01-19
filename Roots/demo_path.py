#!/usr/bin/python

import numpy as np
import sys
sys.path.insert(0, '/home/lowneyd/teaching/ee317_een1027/lectures_labs/lab_004/scripts/')

import een1027 as ee

def f(x):
    fx = np.power(x,2) - 11.3
    return fx

x0 = 3.0
root = ee.secant(f, x0)
print("Root of f(x) close to 3.0 is: %.5f" % root)

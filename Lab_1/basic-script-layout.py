#!/usr/bin/env python

import numpy as np
from scipy.integrate import odeint   # discuss differences

def addNumbers(a, b):
    """Basic function to add two numbers"""
    c = a + b
    return c

if __name__ == "__main__":
    result = addNumbers(3, 2)  # assign returned value to result
    print("3 + 2 = ", result)
    print("7 + 9 = ", addNumbers(7, 9))

#!/usr/bin/python

import numpy as np

A = np.array([[10, 1, -1], \
              [3, 25, 6], \
              [-4, 5, 10]])

b = np.array([5, 3, 2]).T

# Contains the initial guess of solution i.e. x^{(0)}
x = np.array([0, 0, 0]).T

ABS_TOL = 1e-15
MAX_ITER = 1000

print("Numerical solution:")
print(" %d \t %.14f \t %.14f \t %.14f " % (0, x[0], x[1], x[2]) )

# We want convergence within MAX_ITER otherwise there is a danger
# of an infinite loop
iter = 1
while iter < MAX_ITER: 
    x0_kp1 = (1/A[0,0]) * ( b[0] - ((A[0,1] * x[1]) + (A[0,2] * x[2])) )
    x1_kp1 = (1/A[1,1]) * ( b[1] - ((A[1,0] * x[0]) + (A[1,2] * x[2])) )
    x2_kp1 = (1/A[2,2]) * ( b[2] - ((A[2,0] * x[0]) + (A[2,1] * x[1])) )

    # See if difference between iterations k+1 and k is less than ABS_TOL
    # need to ensure all values are within the tolerance
    if ( ( np.absolute((x0_kp1 - x[0])) < ABS_TOL ) and \
         ( np.absolute((x1_kp1 - x[1])) < ABS_TOL ) and \
         ( np.absolute((x2_kp1 - x[2])) < ABS_TOL ) ):
        break

    x =  np.array([x0_kp1, x1_kp1, x2_kp1]).T

    iter += 1

print(" %d \t %.14f \t %.14f \t %.14f " % (iter, x[0], x[1], x[2]) )
    
# Now use numpys own tools to solve the matrix equation x = A^{-1} * b
# using numpy matrix inversion and multiplication 
x = np.matmul( np.linalg.inv(A), b )

print()
print("Numpy's 'exact' solution:")
print(" \t %.14f \t %.14f \t %.14f " % (x[0], x[1], x[2]) )

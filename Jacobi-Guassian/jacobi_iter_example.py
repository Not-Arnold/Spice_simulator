#!/usr/bin/python

import numpy as np

A = np.array([[10, 1, -1], \
              [3, 25, 6], \
              [-4, 5, 10]])

b = np.array([5, 3, 2]).T

# Contains the initial guess of solution i.e. x^{(0)}
x = np.array([0, 0, 0]).T

NO_ITER = 16

print("Numerical solution:")
print(" %d \t %.14f \t %.14f \t %.14f " % (0, x[0], x[1], x[2]) )

# BEWARE of the indices
# numpy arrays go from 0 to N-1 whereas the mathematical equations go from 1 to N
# so, for example, the numpy element A[0,0] corresponds to equation term a_{1,1}, and
# the numpy element b[2] corresponds to the equation term b_3 and so forth
for iter in range(1, NO_ITER+1):
    x0_kp1 = (1/A[0,0]) * ( b[0] - ((A[0,1] * x[1]) + (A[0,2] * x[2])) )
    x1_kp1 = (1/A[1,1]) * ( b[1] - ((A[1,0] * x[0]) + (A[1,2] * x[2])) )
    x2_kp1 = (1/A[2,2]) * ( b[2] - ((A[2,0] * x[0]) + (A[2,1] * x[1])) )
    x =  np.array([x0_kp1, x1_kp1, x2_kp1]).T
    print(" %d \t %.14f \t %.14f \t %.14f " % (iter, x[0], x[1], x[2]) )

# Now use numpys own tools to solve the matrix equation x = A^{-1} * b
# using numpy matrix inversion and multiplication 
x = np.matmul( np.linalg.inv(A), b )

print()
print("Numpy's 'exact' solution:")
print(" \t %.14f \t %.14f \t %.14f " % (x[0], x[1], x[2]) )

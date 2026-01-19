#!/usr/bin/python

import numpy as np

import numpy as np

def jacobi(A, b, ABS_TOL=1e-15, MAX_ITER=1000):
    """
    Function: jacobi_iteration
    
    Description: Solves and N * N system of linear equations
                 using Jacobi's iterative technique i.e. Ax=b
    Inputs:
           A : N * N matrix
           b : N * 1 matrix
           ABS_TOL : absolute tolerance at convergence
           MAX_ITER : maximum number of iterations by which
                      convergence must be achieved

    Returns:
            x : N * 1 matrix (solution)
    """

    N = np.size( b )
    x = np.zeros( N )    # initial guess
    x_kp1 = np.zeros( N )

    iter = 0
    while iter < MAX_ITER:

        # Calculate x_i^{kp1} for all i 
        for i in range(0, N ):

            # Calculate the summation term, for all i neq j
            sum_j_neq_i = 0
        
            for j in range(0, N):
                if j == i:
                    continue
                else:
                    sum_j_neq_i += A[i,j] * x[j]
                    
            x_kp1[i] = (1/A[i,i]) * (b[i,0] - sum_j_neq_i)

        # Test for convergence
        # See if difference between iterations k+1 and k is less than ABS_TOL
        # need to ensure all values are within the tolerance
        convergenceAchieved = False
        for i in range(0, N):
            if (np.absolute( x_kp1[i] - x[i] ) < ABS_TOL ):
                convergenceAchieved = True
            else:
                convergenceAchieved = False
                break

        x = np.copy( x_kp1 )
        iter += 1
            
        if convergenceAchieved == True:
            break
        
    if (iter == MAX_ITER):
        print("Warning: Solution did not converge")
        x = np.zeros(N)
        x[:] = np.nan

    return x


A = np.array([[2.135, 1.002, -0.458, 0.402],\
              [-0.002, -5.214, -0.854, 0.420],\
              [1.235, 0.201, -5.165, 0.809],\
              [0.314, -2.690, -0.011, -4.125]])
b = np.array([[1.000],\
              [1.002],\
              [-0.584],\
              [0.402]])

x = jacobi( A, b )
answer=np.sum(x)

x_check = np.matmul( np.linalg.inv(A), b)
answer_check = np.sum(x_check) 

print(answer)
print(answer_check)

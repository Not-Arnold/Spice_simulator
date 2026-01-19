#!/usr/bin/python

import numpy as np
import sys

def gauss_siedel_iteration(A, b, ABS_TOL=1e-15, MAX_ITER=1000):
    """
    Function: jacobi_iteration
    
    Description: Solves and N * N system of linear equations
                 using Gauss-Sidel iterative technique i.e. Ax=b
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
                if j < i :
                    sum_j_neq_i += A[i,j] * x_kp1[j]
                elif j == i:
                    continue
                else: #  j > i
                    sum_j_neq_i += A[i,j] * x[j]
                    
            x_kp1[i] = (1/A[i,i]) * (b[i] - sum_j_neq_i)

        # Test for convergence
        # See if difference between iterations k+1 and k is less than ABS_TOL
        # need to ensure all values are within the tolerance
        convergenceAchieved = False
        for i in range(0, N):
            # Uncomment these lines if you want to see the non-convergence case 'explode'
            # and wind up in an overflow condition
            # print(np.absolute( x_kp1[i] - x[i] ))
            # if np.isnan(np.absolute( x_kp1[i] - x[i] )):
            #    sys.exit()
                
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

def basic_test():
    print("Basic Test - using Example Data")
    print("-------------------------------")
    print()
    
    A = np.array([[10, 1, -1], \
                  [3, 25, 6], \
                  [-4, 5, 10]])

    b = np.array([5, 3, 2]).T
    x = gauss_siedel_iteration( A, b )        
    print("Numerical solution:")
    print(" \t %.14f \t %.14f \t %.14f " % ( x[0], x[1], x[2]) )


    x = np.matmul( np.linalg.inv(A), b )

    print()
    print("Numpys 'exact' solution:")
    print(" \t %.14f \t %.14f \t %.14f " % (x[0], x[1], x[2]) )
    print()

def non_convergence():
    print("Non-convergence - A is not diagonally dominant")
    print("----------------------------------------------")
    print()
    print("Note: this will throw a runtime overflow warning")
    print()
    
    A = np.array([[0.5, 1, -1], \
                  [3, 4, 6], \
                  [-4, 5, 10]])

    b = np.array([5, 3, 2]).T
    x = gauss_siedel_iteration( A, b )        
    print("Numerical solution:")
    print(" \t %.14f \t %.14f \t %.14f " % ( x[0], x[1], x[2]) )


    x = np.matmul( np.linalg.inv(A), b )

    print()
    print("Numpys 'exact' solution:")
    print(" \t %.14f \t %.14f \t %.14f " % (x[0], x[1], x[2]) )
    print()
    

def gen_SDDM(N=3):
    """
    Function: gen_SDDM

    Description: generate a strictly dominant diagonal matrix

    Input:
       N : size of matrix N*N

    Return:
       A : Strictly dominant diagonal matrix
    """
    
    A = np.random.normal(0,1,size=(N,N))

    # Make the diagonal elements of the matrix equal to the sum
    # of the absolute values of the corresponding row of the original
    # matrix. We use a margin of 1.1 to ensure strictly condition is achieved
    for i in range(0, N):
        A[i,i] = np.sum( np.absolute(A[i]) ) * 1.1
        
    return(A)
    
def automated_test(N=3, ABS_TOL=1e-14):
    """
    Function: automated_test

    Description: generate an automated test for an N*N sytem of equations
       First, produce a strictly diagonally dominant matrix A (N*N)
       Then generate a random matrix x_rand (N*1)
       Determine b = A * x_rand
       Then using A and b, determine x using our Jacobi iteration method
       Make sure the answers are in agreement within ABS_TOL

    Input:
       N = size of system N * N
       ABS_TOL = absolute tolerance between iterative solutions k+1 and k

    Return:
       Whether the solutions are in agreement or not
    """

    print("Automated Test")
    print("--------------")
    print()
    
    A = gen_SDDM(N)
    x_rand = np.random.normal(0,1,size=N)
    b = np.matmul(A, x_rand)

    x = gauss_siedel_iteration( A, b )
    diff = x - x_rand
    for elem in diff:
        if np.absolute(elem) > ABS_TOL:
            print("Solutions NOT in agreement")
            break

    np.set_printoptions(precision=14)
    print("Solutions in agreement")
    print("A = ")
    print(A)
    print()
    print("b = ")
    print(b)
    print()
    print("x_rand = ")
    print(x_rand)
    print()
    print("x = ")
    print(x)
    print()

if __name__ == "__main__":
    basic_test()
    automated_test(N=4)
    non_convergence()

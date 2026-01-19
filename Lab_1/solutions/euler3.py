#!/usr/bin/env python

import numpy as np

def isPrime(n):
    """
    Test to see if a number n is prime by examining every number between
    2 and sqrt{n}
    """
    sqrt_n = np.ceil( np.sqrt(n) ).astype(int)
    
    for i in range(2, sqrt_n + 1):
        if (n % i == 0):
            return False

    return True

def main():
    """
    Let N = 600851475143
    Find the prime numbers between 2 and sqrt{N}
    See if they are factors of N
    The largest such factor is the largest prime factor
    """

    N = 600851475143
    
    sqrt_N = np.ceil( np.sqrt(N) ).astype(int)

    largestPrimeFactor = 1

    for i in range(2, sqrt_N):
        if (isPrime(i)):
            if( N % i == 0):
                largestPrimeFactor = i

    print("Euler 3 answer = ", largestPrimeFactor)        
    
if __name__ == "__main__":
    main()

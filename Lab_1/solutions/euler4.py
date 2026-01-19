#!/usr/bin/env python

import numpy as np

def isPalindrome(n):
    """
    Returns True if n is a palindromic number
    """

    strn = str(n)
    lenn = len(strn)

    # Even case e.g. 1221
    if (lenn % 2 == 0):
        mid = np.rint(lenn/2).astype(int)
        for i in range(0, mid):
            if( strn[i] == strn[lenn - i - 1]):
                continue
            else:
                return False

    # Odd case e.g. 12321
    if (lenn % 2 == 1):
        stop = np.rint((lenn-1)/2).astype(int)
        for i in range(0, stop + 1):
            if( strn[i] == strn[lenn - i - 1]):
                continue
            else:
                return False            

    # If we get to here it must be a pallindrome   
    return True
                
def main():
    """
    Using two loops we generate all products of 3 digit numbers
    """

    largestPallindrome = 0
    
    for i in range(100, 1000):
        for j in range(100, 1000):
            testVal = i*j
            if (isPalindrome( testVal )):
                if (testVal > largestPallindrome):
                    largestPallindrome = testVal

    print("Euler 4 answer = ", largestPallindrome)

if __name__ == "__main__":
    main()

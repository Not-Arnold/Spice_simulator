#!/usr/bin/env python

def isMult3(a):
    """Returns True if a is a multiple of 3"""
    if( (a % 3) == 0):
        return True
    else:
        return False

def isMult5(a):
    """Returns True if a is a multiple of 5"""
    if( (a % 5) == 0):
        return True
    else:
        return False

def main():
    """
    Goes through numbers from 0 to 1000, sees if they
    are multiple of 3 or 5 and adds them to a list.
    Sums the resulting list and outputs the number.
    """
       
    mult3or5List = []
    
    for i in range(0,1000):
        if( isMult3(i) or isMult5(i)):
            mult3or5List.append(i)
        else:
            continue

    total = 0
    
    for val in mult3or5List:
        total += val

    print("Euler 1 answer is = ", total)

if __name__ == "__main__":
    main()

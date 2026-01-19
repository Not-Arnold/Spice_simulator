#!/usr/bin/env python

def fibonnaci(fn1, fn2):
    """
    Generates the next number in a Fibonnaci sequence:
    fn = fn1 + fn2
    e.g. 3 = 2 + 1
         5 = 3 + 2
    """
    return fn1 + fn2

def main():
    """
    Generates a list of Fibonnaci numbers less than fibMax = 4e6.
    Then adds the even numbers in the list
    """
    fibMax = 4e6
    
    fn1, fn2 = 2, 1
    fibList = []
    fibList.append(fn2)
    fibList.append(fn1)

    while True:
        fn = fibonnaci(fn1, fn2)

        if (fn < 4e6):
            fibList.append(fn)
            fn2 = fn1
            fn1 = fn
        else:
            break

    fibEvenSum = 0
    
    for val in fibList:
        if (val % 2 == 0):
            fibEvenSum += val

    print("Euler 2 answer = ", fibEvenSum)
        
if __name__ == "__main__":
    main()

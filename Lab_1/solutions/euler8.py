#!/usr/bin/env python

def product(arr):
    """Get product of elements in arr"""
    prodval = 1
    for val in arr:
        prodval = prodval * val

    return prodval

with open('./scripts/onethousand.txt', 'r') as f:
    thoudigitstr = f.readline()

thoudigits = list(thoudigitstr)
    
digitFilter = [0,0,0,0,0,0,0,0,0,0,0,0,0]
maxDigitFilter = [0,0,0,0,0,0,0,0,0,0,0,0,0]

for i in range(0, len(thoudigits) - len(digitFilter)):
    for j in range(0, len(digitFilter)):
        digitFilter[j] = int(thoudigits[i + j])
        
    if (product(digitFilter) > product(maxDigitFilter)):
        for k in range(0, len(digitFilter)):
            maxDigitFilter[k] = digitFilter[k]

filterProd = product(maxDigitFilter)

print("Euler 8 answer = ", filterProd)

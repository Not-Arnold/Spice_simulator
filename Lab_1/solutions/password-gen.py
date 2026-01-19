#!/usr/bin/env python

import numpy as np
import time

def randomNumberGenerator( seed, quantity ):
    """Generates a quantity of random numbers using LCG algorithm"""

    a, c, m = 1664525, 1013904223, np.power(2,32)

    randomNumbers = []
    Xn = seed
    
    for i in range(0, quantity):
        Xn1 = ((a*Xn) + c) % m
        randomNumbers.append( Xn1 )
        Xn = Xn1

    if quantity == 1:
        return randomNumbers[0]
    else:
        return randomNumbers

def userInput():
    """
    Queries the users constraints on the passwords
    Returns a tuple with the (numPasswords, numCharacters, allowedASCIIcodes
    """
    numCharacters = int(input("How many characters should the password have: "))
    cases = input("Use upper [u/U], lower [l/L] or both [b/B] case letters: ")
    numbers = input("Use numbers [y/Y/n/N]: ")
    specials = input("Use special characters [y/Y/n/N]: ")
    numPasswords = int(input("How many passwords to be generated [int]: "))
    
    allowedASCIIcodes = set()  # if all options chosen dictionary will have 33 to 122 inclusive

    if (cases == 'l') or (cases == 'L'):
        allowedASCIIcodes.update(np.arange(97,123))

    if (cases == 'u') or (cases == 'U'):
        allowedASCIIcodes.update(np.arange(65,91))

    if (cases == 'b') or (cases == 'B'):
        allowedASCIIcodes.update(np.arange(97,123))
        allowedASCIIcodes.update(np.arange(65,91))
       
    if (numbers == 'y') or (numbers == 'Y'):
        allowedASCIIcodes.update(np.arange(48,58))

    if (specials == 'y') or (specials == 'Y'):
        allowedASCIIcodes.update(np.arange(33,48))
        allowedASCIIcodes.update(np.arange(58,64))

    return (numPasswords, numCharacters, allowedASCIIcodes)

def generatePassword( numCharacters, allowedASCIIcodes, seed ):
    """generates a password of numCharacters long and ensures it only contains allowedASCIIcodes"""
    
    passwordCharList = []

    seedOffset = 0  # need to offset the seed locally each call to ensure unique rng
    
    for i in range(0, numCharacters):

        passwordVal = 0
        
        while passwordVal not in allowedASCIIcodes:
            randomNumber = randomNumberGenerator( seed + seedOffset, 1)
            passwordVal = randomNumber % 122
            seedOffset = seedOffset + 1
            
        passwordChar = chr(passwordVal)
        passwordCharList.append(passwordChar)


    password = ''.join(passwordCharList)
        
    return password

def main():
    """main function to call all others"""

    (numPasswords, numCharacters, allowedASCIIcodes) = userInput()

    passwordList = []
    
    for i in range(0, numPasswords):
        tics = int(time.time()) # tics since Epoch
        seed = tics * (i+1)  # ensures the raw seed is sufficiently different each call
        nextPassword = generatePassword( numCharacters, allowedASCIIcodes, seed )
        passwordList.append( nextPassword )

    for password in passwordList:
        print(password)

       
if __name__ == "__main__":
    main()

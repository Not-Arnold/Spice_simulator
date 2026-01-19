#!/usr/bin/env python

file = open('./scripts/anna-karenina.txt', 'r')
book = file.readlines()
file.close()

annaDict = {}

for line in book:
    lineUpper = line.upper()
    sLine = lineUpper.split(' ')

    for word in sLine:
        if annaDict.get(word) == None:
            annaDict[word] = 1
        else:
            annaDict[word] = annaDict[word] + 1

maxVal = 0
maxKey = None

for key in annaDict:
    if annaDict[key] > maxVal:
        maxKey = key
        maxVal = annaDict[key]

print(maxKey, " occurs ", annaDict.get(maxKey), " times in Anna Kerinina")

#!/usr/bin/env python

fileOrig = open('./scripts/anna-karenina.txt', 'r')
book = fileOrig.readlines()
fileOrig.close()

fileMod = open('./solutions/anna-karenina-and.txt', 'w')

for line in book:
    outLine = line.replace("and", "agus")
    outLine = outLine.replace("And", "Agus")
    fileMod.write(outLine)
            
fileMod.close()

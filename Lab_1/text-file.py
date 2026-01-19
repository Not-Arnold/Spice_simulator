#!/usr/bin/env python

file = open('./scripts/anna-karenina.txt', 'r')

for i in range(0, 100):
    line = file.readline()
    if i == 99:
        sLine = line.split(' ')
        print(line)
        print(sLine)

file.close()

#!/usr/bin/env python

x, xend = 1, 100
while x < xend:
    if x != 27:
        x = x + 1
        continue
    else:
        print("Found 27. Exiting!")
        break

myList = ["apples", "oranges", "pears"]
for item in myList:
    print(item)

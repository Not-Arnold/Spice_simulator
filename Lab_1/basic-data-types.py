#!/usr/bin/env python

# array / list
cars = ["Ford", "BMW", "Land Rover"]
cars.append("Bugatti")
print("cars[1] = %s, cars[-1] = %s" % (cars[1], cars[-1]))

# dictionary
telephoneBook = { "nolan, thomas" : "067-27598",
                  "smyth, acquinas" : "087-2598723",
                  "claws, samuel" : "023-232315" }
print("thomas nolan number = ", telephoneBook["nolan, thomas"])

# tuple - ordered and immutable (cannot change)
colors = ("red", "green", "blue", "maroon", "pink", "black")
print(colors[2])
print(len(colors))

# set
children = {"peter", "paul", "martha", "agatha"}
print("peter" in children)
print("sinead" in children)

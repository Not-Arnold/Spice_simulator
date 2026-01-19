#!/usr/bin/env python

car0 = { "make" : "Ford",
         "model" : "Escort",
         "registration" : "191-CW-45693" }
car1 = { "make" : "Renault",
         "model" : "Megane",
         "registration" : "15-LK-6378" }
car2 = { "make" : "Volkswagen",
         "model" : "Polo",
         "registration" : "231-C-1" }

carsDatabase = [car0, car1, car2]

print(carsDatabase[1]["registration"])

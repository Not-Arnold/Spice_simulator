#!/usr/bin/env python

def eStop(carSpeed, radarStatus):
    breakCondition = {"GRANNY_CROSSING", "CHILD_CROSSING"}
    maxSpeed = 120
    
    if carSpeed > maxSpeed:
        return "STOP"
    elif radarStatus in breakCondition:
        return "STOP"

    return "FULL STEAM AHEAD"

# Different function call techniques, by name, by reference 
print("100, CLEAR : ", eStop(carSpeed = 100, radarStatus="CLEAR"))
print("130, CLEAR : ", eStop(radarStatus = "CLEAR", carSpeed = 130))
print("120, GRANNY : ", eStop(120, "GRANNY_CROSSING"))
print("100, GRANDAD : ", eStop(100, "GRANDAD_CROSSING"), " (ouch)")

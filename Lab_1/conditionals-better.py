#!/usr/bin/env python

def eStop(carSpeed, radarStatus):
    breakCondition = {"GRANNY_CROSSING", "CHILD_CROSSING"}
    maxSpeed = 120
    stopStaus = "FULL STEAM AHEAD" # set default values
    
    if carSpeed > maxSpeed:
        stopStatus = "STOP"
    elif radarStatus in breakCondition:
        stopStatus = "STOP"
    else:
        stopStatus = "STOP"

    return stopStatus

print("120, GRANNY : ", eStop(120, "GRANNY_CROSSING"))
print("100, GRANDAD : ", eStop(100, "GRANDAD_CROSSING"), " (phew)")

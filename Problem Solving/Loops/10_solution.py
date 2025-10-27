
import time

max_tries=5
atttempts=1
delayTime=1

while atttempts<=5:
    print("Attempt No : {} Time = {} ".format(atttempts,delayTime))
    atttempts+=1
    delayTime*=2

    time.sleep(delayTime)

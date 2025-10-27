
import sys
InputNumber=int(input("Please Enter the number to check for Prime Number : "))

if InputNumber>1:
    for i in range(2,InputNumber):
        if InputNumber%i==0:
          print("Not a Prime Number")
          sys.exit(0)
    

print("It is a Prime Number!!")
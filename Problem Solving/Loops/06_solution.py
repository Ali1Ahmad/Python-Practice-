
Number=int(input("Please Enter the Number to calculate Factorial : "))

fact=1

i=1
while i<=Number:
    fact*=i
    i+=1

print("Factorial of the number : {} is {} ".format(Number,fact))
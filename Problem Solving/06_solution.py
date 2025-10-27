
distance=float(input("Please Enter the Distance : "))
mode="Walk"

if distance<=0:
    print("Invalid distance! Please try again!!")
    exit()
    
if distance<3:
    mode="walk"
elif distance<=15:
    mode="Bike"
else:
    mode="Car"


print(mode)

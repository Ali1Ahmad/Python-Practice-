
cl=input("Please enter the colour of your Banana : ")
status="unripe"

colour=["Green","Yellow","Brown"]

if cl not in colour:
    print("Please verrify your colour")
    exit()

if cl=="Green":
    status="unripe"
elif cl=="Yellow":
    status="ripe"
elif cl=="Brown":
    status="overripe"


print(status)



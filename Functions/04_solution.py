
import math

def Circle_Stats(radius):
    area=(math.pi)*((radius)**2)
    circumference=(2.0)*(math.pi)*(radius)
    return(area,circumference)

area,circum=(Circle_Stats(float(input("Please enter radius : "))))

# area=math.trunc(area)
# circum=math.trunc(circum)

area=round(area,2)
circum=round(circum,2)

print("Area = ",area)
print("Circumference = ",circum)
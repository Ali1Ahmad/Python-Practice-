
marks=int(input("Please enter your marks : "))

grade="A"

if marks>=101:
    print("Please verrify your marks")
    exit()
if marks>=90:
    grade="A"
elif marks>=80:
    grade="B"
elif marks>=70:
    grade="C"
elif marks>=60:
    grade="D"
else:
    grade="F"  

print(grade)      

    

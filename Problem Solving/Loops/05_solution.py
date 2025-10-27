
InputString=input("Please enter the string : ")

for char in InputString:
    if InputString.count(char)==1:
        print(char)
        break
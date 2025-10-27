
############  Simple way of doing it without 'yield' #################

# EvenNumbers=[]

# EvenNumbers=[i for i in range(2,18) if i%2==0]

# print(EvenNumbers)


##################### With 'yield' keyword :  keeps the function and its state in the memory but returns the instance

def Generate_EvenNumbers(limit):
    for i in range(2,limit+1,2):
        yield i

for num in Generate_EvenNumbers(10):
    print(num)
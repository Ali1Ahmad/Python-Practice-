
given_number=int(input("Please enter the number to print the table : "))

for iteration in range(1,11):
    
    if iteration!=5:
        print("Iteration {} : ".format(iteration), given_number*iteration)
    else:
        continue   
    
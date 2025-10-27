
#############   Taking Varriable number of arguments to a Function ( *args) ##############
###### Simple ###############3

# def Sum_all(*args):
#     return sum(args)

# print(Sum_all(1,2))
# print(Sum_all(1,2,3))
# print(Sum_all(1,2,3,4))
# print(Sum_all(1,2,3,4,5,6,7))


################   We get all arguments passed into the funciton via args and we can do any thing with it ##########

def Square_all(*args):
    
    for val in args:
        print(val,"  :  ", val**2)
        

Square_all(1,2,4,5,6,7)

print("\n")

Square_all(1,2,4)

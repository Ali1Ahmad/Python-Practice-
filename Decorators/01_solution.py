
import time

# time is just imported for calclating time. it is not related to the "decorators" Donot confuse it !!!!
# decorator is used in the top of a function's defintiton and it acts as a "barrier" before executing it


# Question : Lets say i want to calculate time of execution of a function using decorator

# Step#1: define a function that will be used as a decorator
# Step#2: define a nested function that is returened and it calculates the time and execute the function 
# passed in the wrapper function

def timer(func):

    def wrapper(*args,**kwargs):

        start_time=time.time()
        result=func(*args,**kwargs)
        end_time=time.time()
        
        print(f"Funtion {func.__name__} has been executed in {end_time-start_time} \n")
        return result
    
    return wrapper

@timer
def TestFunc(n):
    time.sleep(n)

TestFunc(3)



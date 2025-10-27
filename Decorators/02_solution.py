

def debugger(func):

    def print_name_and_arguments(*args,**kwargs):

        name=func.__name__

        # return in the form of tuples
        # arguments1=args
        # arguments2=kwargs
        # return in the form of string

        allargs=", ".join(str(args) for args in args)   # ", " .joint(...) is for adding spacer between each ellement getting from list
        allargs2=", ".join(f"{key} = {value}"for key,value in kwargs.items())

        result=func(*args,**kwargs)

       # print(f"Name of the function : {name} , arguments passed {arguments1} and {arguments2} \n")
        print(f"Name of the function : {name} , arguments passed {allargs} , key value arguments passed : {allargs2} \n")

        return result
    return print_name_and_arguments

@debugger
def addition(n,m,a=1):
    return (n+m)

@debugger
def subtraction(n,m,b=2):
    return (n-m) if n>m else "Error"

@debugger
def multiplication(n,m,c=3):
    return (n*m)


r1=addition(2,3,a=10)
print(r1)
r2=subtraction(4,5,b=20)
print(r2)
r3=multiplication(6,7,c=30)
print(r3)
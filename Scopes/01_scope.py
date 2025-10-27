
# username="Ali Ahmad"

# def func():
#     # username="Ali"
#     print(username)

# print(username)

# func()

# print(username)

####################### Use of Global ################

# x=19

# def fun():
#     global x
#     x=20

# fun()
# print(x)

#############3 Nested Functions Simple way ###########

# x=99

# def fun1():

#     x=88

#     def fun2():
        
#         print(x)

#     fun2()

# fun1()

###################   Closure Property ###############################

# def func1():

#     x=100
#     y=200

#     def func2():
#         print(x)
#         y=300
#         print(y)
    
#     print("Executed Function 1")
#     return func2




# Func2_Will_Be_Baged_here = func1()                 #  Because the func2 is returned not executed there, Now new function will have all the varriables associated with the function that was returned
# Func2_Will_Be_Baged_here()



def chaicoder(num):

    def actual(x):
        return x**num
    
    def actual2(x):
        return x**num
    
    return actual,actual2

f,g = chaicoder(2)
result1 = f(3)
result2 = g(4)
print(result1)
print(result2)
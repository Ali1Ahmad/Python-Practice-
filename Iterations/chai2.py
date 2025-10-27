

# f= open("chai.py")
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())

# f=open("chai.py")

# print(f.__next__())
# print(f.__next__())
# print(f.__next__())
# print(f.__next__())
# # f.__next__()

########## Other way ########

# for line in open("chai.py"):
#     print(line)

######## Using While Loop #############

# f=open("chai.py")

# while True:
#     line=f.readline()
#     if not line:
#         break
#     print(line)


# test = "Ali"
# test2=""

# if not test:
#     print("Chai")

# if not test2:
#     print("Chai")


# myList=[1,2,3,4]

# I=iter(myList)
# print(I)
# print(I.__next__())
# print(I)
# print(I.__next__())
# print(I.__next__())
# print(I.__next__())
# print(I.__next__())

f=open("chai.py")

# lines=f.readlines()

# print(lines)

# Lines_string=str(lines)

# print(Lines_string)

################## Clean Way ##############
# content=f.read()

# print(content)

# iter() using on a list

# mylist=[1,2,3,4]

# print(iter(mylist))
# I=iter(mylist)

# print(I.__next__())
# print(I.__next__())
# print(I.__next__())
# print(I.__next__())
# print(I.__next__())


# iter() using on a Dictionary

D={'a':1,'b':2}

### Only Keys ###
# for key in D:
    # print(key)

### Keys along with value

# for key in D:
    # print(key,D[key])

######## iter() ##########

# I=iter(D)
# print(I.__next__())    
# print(I.__next__())    

# iter() using on a range(a,b)

R=range(0,5)

print(R)

I=iter(R)
# print(I)

print(I.__next__())
print(I.__next__())
print(I.__next__())
print(I.__next__())
print(I.__next__())
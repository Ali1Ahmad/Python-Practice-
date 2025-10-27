# Immutable list 

tea_types=("Black","Green","oolong")

# print(tea_types)

# print(tea_types[0])
# print(tea_types[1])
# print(tea_types[2])
# print(tea_types[-1])

# Since it is immutable, the existing data cannot be changed
# Rest of the operations can be used
more_tea=("Herbal","Earl Grey")
# print(more_tea)

all_tea=tea_types+more_tea
# print(all_tea)


# if "Green" in all_tea:
#     print("Yes! I have the green tea")
# else:
#     print("No! I donot have the green tea")

# print(more_tea.count("Herbal"))


print(tea_types)

# Tuples to the varriables

(val1,val2,val3)=tea_types

# print(val1)
# print(val2)
# print(val3)

print(type(tea_types))
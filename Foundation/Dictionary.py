
chai_types={"Masala":"Spicy","Ginger":"Zesty","Green":"Mild"}

# print(chai_types["Masala"])

# print(chai_types["Green"])

# print(chai_types.get("Ginger"))

# chai_types["Green"]="Fresh"

# print(chai_types)


# Iterations over the Dictionary

# for chai in chai_types:
#     print(chai, chai_types[chai])


# for key,value in chai_types.items():
#     print(key,value)

# if "Masala" in chai_types.keys():
#     print("Yes it is there")
# else:
#     print("No, It is not there")     


# print(len(chai_types))

# print(chai_types)

# chai_types["Earl Grey"]="Citrrus"

# print(chai_types)

# chai_types.pop("Ginger")

# print(chai_types)

# chai_types.popitem()
# print(chai_types)

# del chai_types["Green"]
# print(chai_types)


# chai_types_copy=chai_types.copy()
# print(chai_types_copy)
# print(chai_types)


tea_chop = {
    "Chai" : {"Masala":"Spicy" , "Ginger" : "Zesty"} ,
    "Tea" : {"Green" : "Mild", "Black" : "Strong" }
}

# print(tea_chop)


# print(tea_chop["Chai"])
# print(tea_chop["Chai"]["Ginger"])


# squared_num={x:x**2 for x in range(6)}

# print(squared_num)

# squared_num.clear()
# print(squared_num)


keys=["Masala", "Ginger","Lemon"]
value=["Spicy","Zesty","Light"]
default_value=["Diliciouse"]
new_Dict = dict.fromkeys(keys,default_value)

print(new_Dict)
import sys

items = ["apple", "banana", "orange", "apple", "mango"]

seen = set()

for item in items:
    if item in seen:
        print("Duplicate Found !!! and the item is : ",item)
        break
    else:
        seen.add(item)
        
    
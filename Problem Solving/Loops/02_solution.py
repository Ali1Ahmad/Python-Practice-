
given_number=10

total=0

for num in range(1,given_number+1):
    if num%2==0:
        total+=num


print("The sum of even numbers till {} is {} ".format(given_number,total))
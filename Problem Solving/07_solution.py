
order_size = input("Please Enter the order size : ")

extra_shot=input("Extra shot ? : " )
check_shot=True if extra_shot=="yes" else False

if check_shot==True:
    order=order_size+" With extra shot"
else:
    order=order_size+" Without extra shot"

print(order)
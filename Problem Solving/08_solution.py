
password=input("Please enter your Password  :  ")

if len(password) < 6:
    strength="Weak"
elif len(password) <= 10:
    strength="Medium"
else:
    strength="Strong"

print("Password Strenth  : " + strength)


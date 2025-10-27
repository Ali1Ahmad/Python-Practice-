

weather=input("Please enter the weather : ")

weather_list=("Sunny","Rainy","Snowy")

if weather not in weather_list:
    print("Please verrify your weather")
    exit()

if weather == "Sunny":
    print("Go for a walk")
elif weather == "Rainy":
    print("Read a book")
elif weather == "Snowy":
    print("Make a Snow man")    
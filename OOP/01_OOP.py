
# class Car:

#     def __init__(self,brand,model):   # contructor

#         self.brand=brand
#         self.model=model
    
#     def full_name(self):
#         return f"Brand : {self.brand}    Model : {self.model}"


# my_car=Car("Toyota","Corola")

# # print(my_car.brand)
# # print(my_car.model)

# print(my_car.full_name())

# print("\n")

# my_new_car=Car("Tata","Safari")
# # print(my_new_car.brand)
# # print(my_new_car.model)

# print(my_new_car.full_name())


##################  Inheritance ###################


# class Electric_Car(Car):

#     def __init__(self,brand,model,batterysize):

#         super().__init__(brand,model)
#         self.batterysize=batterysize


# my_tesla=Electric_Car("Tesla","Model S","85 KWH")

# print(my_tesla.brand,"\n")
# print(my_tesla.model,"\n")
# print(my_tesla.batterysize,"\n")
# print(my_tesla.full_name())


#############  Encapsulation ###############

# class Car:

#     def __init__(self,brand,model):
#         self.__brand=brand   # "__" made this attribute "brand" in accesible directly via the object
#         self.model=model
    
#     def full_name(self):
#         return f"Brand : {self.__brand},  Model : {self.model} "
    
#     def get_brand(self):
#         return self.__brand + " !"
    
#     def set_model(self,newmodel):
#         self.model=newmodel
#         print(f"model changed for Car {self.__brand}")
    
# # my_car=Car("Honda","Civic")

# # print(my_car.model)
# # # print(my_car.__brand)     # in accesible with this methode

# # print(my_car.get_brand())    # can be accesed via this way (getter method)


# second_car=Car("BYD","Shark")
# third_car=Car("Toyota","Camrey")

# print("Initial Attributes Car 2 \n")

# fullname=second_car.full_name()
# print(fullname,"\n")

# # direct_brand=second_car.get_brand()
# # print(direct_brand,"\n")

# # print(second_car.__brand)   # can not be accessed

# print("Initial Attributes Car 3 \n")

# third_Car_fullname=third_car.full_name()
# print(third_Car_fullname,"\n")

# # third_Car_brand=third_car.get_brand()
# # print(third_Car_brand,"\n")

# print("Changing happening in Car 2 \n")

# second_car.set_model("Seal")

# print("Update attributes CAR 2 ")

# updated_attributes=second_car.full_name()
# print(updated_attributes,"\n")


# print("Update attributes CAR 3 ")

# updated_attributes_third_car=third_car.full_name()
# print(updated_attributes_third_car)


#####################   Polymorphism ####################

# class Car:

#     __total_cars_created =0
#     __total_fuel_cars=0

#     def __init__(self,brand,model,is_electric=False):
#         Car.__total_cars_created+=1
#         if not is_electric:
#           Car.__total_fuel_cars +=1
#         self.__brand=brand   # "__" made this attribute "brand" in accesible directly via the object
#         self.model=model
    
#     @classmethod
#     def get_total_cars(cls):
#         if cls==Car:
#             return Car.__total_cars_created
#         else:
#             print("access Denied !!!")
#     @classmethod
#     def get_total_fuel_cars(cls):
#         if cls==Car:
#             return Car.__total_fuel_cars
#         else:
#             print("access Denied !!!")
        
#     def full_name(self):
#         return f"Brand : {self.__brand},  Model : {self.model} "
    
#     def get_brand(self):
#         return self.__brand + " !"
    
#     def set_model(self,newmodel):
#         self.model=newmodel
#         print(f"model changed for Car {self.__brand}")


#     def fuel_type(self):
#         print("Function called From Car Class !!!!!  I use Petrol to run !!! \n")

# class Electric_Car(Car):

#     total_electric_cars=0

#     def __init__(self,brand,model,batterysize,is_electric=True):

#         super().__init__(brand,model,is_electric)
#         Electric_Car.total_electric_cars+=1

#         self.batterysize=batterysize
    
#     def fuel_type(self):
#         print("Funciton calling from Electric Car Class !!!!!!!!  I use electricity to run !!! \n")
    

# # F_car=Car("Honda","City")

# # E_car=Electric_Car("Tesla","Model X","50KWH")


# # F_car.fuel_type()

# # E_car.fuel_type()


# ######################################################################################################

# car1=Car("brand","model")
# car2=Car("brand","model")
# car3=Car("brand","model")
# car4=Car("brand","model")
# car5=Car("brand","model")
# car6=Car("brand","model")
# car7=Car("brand","model")
# car8=Electric_Car("brand","model","Electirc")
# car9=Electric_Car("brand","model","Electirc")

# total_cars=Car.get_total_cars()
# fuel_cars=Car.get_total_fuel_cars()
# elec_cars=Electric_Car.total_electric_cars

# print("Cars created uptill now : ", total_cars)
# print("Fuel Cars created uptill now : ", fuel_cars)
# print("Electric Cars created uptill now : ", elec_cars)

# print("Now testing the access !!!!! \n")

# print("What if electric class tries to access Car class attribute : \n")

# a=Electric_Car.get_total_cars()
# print(a,"\n")
# b=Electric_Car.get_total_fuel_cars()
# print(b,"\n")


# @classmethod is writen on the top of a fucntion that passes (cls) as a parameter (cls) is the class name that
# is calling and we can restrict cretain classes of choice to access

###########################    STATIC METHODS  #########################

# @staticmethod is writen on the top of a funciton that can accessed by both class and instances of both class
# and the subclass also

# class Animal:

#     def __init__(self,name,breed):
#         self.name=name
#         self.breed=breed
    
#     @staticmethod
#     def generalinfo():
#         print("Animals are butifull !!!!")
    
# class Dog(Animal):

#     def __init__(self,name,breed,canBark):
#         super().__init__(name,breed)
#         self.canBark=canBark

#     def isDog(self):
#         if self.canBark:
#             print("It is a dog for sure!!!")
#         else:
#             print("Not a dog")

# print("Case of animal !!!! \n")

# animal=Animal("Tomy","Cat")
# animal.generalinfo()
# Animal.generalinfo()

# print("\n Case of Dog \n")

# dog=Dog("Oscar","Husky",True)
# dog.generalinfo()
# Dog.generalinfo()


###################################   READ ONLY Decorators ##########################

# read only is the "model" attribute

# class Car:

#     def __init__(self,brand,model):
#         self.__brand=brand
#         self.__model=model
    
#     def Full_Name(self):
#         print(f"Brand : {self.__brand}  ,  Model : {self.__model} ")
    
#     def get_brand(self):
#         return self.__brand + " !"
    
#     def set_brand(self,newbrand):
#         self.__brand=newbrand
    
#     @property
#     def model(self):
#         return self.__model
    
# class ElectricCar(Car):

#     def __init__ (self,brand,model,batterysize):
#         super().__init__(brand,model)
#         self.batterysize=batterysize
    

# petrolcar=Car("Honda","Civic")
# # print("Initial name of the petrol car \n")
# # petrolcar.Full_Name()

# # petrol_brand=petrolcar.get_brand()
# # print(petrol_brand)

# # petrolcar.set_brand("Toyota")
# # print("Fuel Car brand has been changed ! \n")

# # petrolcar.Full_Name()


# electriccar=ElectricCar("Tesla","Model S","50 KWH")
# # print("Inital name of the electric car \n")
# # electriccar.Full_Name()
# # electricbrand=electriccar.get_brand()
# # print(electricbrand)

# # electriccar.set_brand("BYD")
# # print("Electric Car brand has been changed ! \n")

# # electriccar.Full_Name()

# print("\n Now i want to make the model attribute read only + cannot be over writen \n")

# print("Initial Petrol car's model \n")

# # print(petrolcar.__model) # now because of @property it cannot be used
# print(petrolcar.model)  # this is the right way

# try:
#     petrolcar.model = "BMW"
# except:
#     print("Read only because of @property !!!!!")

# print("Want to change the model\n")

# print("After update Petrol car's model \n")

# print(petrolcar.model)

################################  Check for is instance() ############################

class Car:

    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    
    def return_properties(self):
        return f"brand=  {self.brand} , model= {self.model} "

class ElectricCar(Car):
    def __init__(self,brand,model,batterypack):
        super().__init__(brand,model)
        self.batterypack=batterypack
    def return_properties(self):
        concat=super().return_properties()
        return concat+f", battery pack : {self.batterypack}"

normal_car=Car("Honda","Civic")

props1=normal_car.return_properties()
# print(props1)

electriccar=ElectricCar("BYD","Shark","50 KWH")

props2=electriccar.return_properties()
# print(props2)

########### Now check for instance #################

# print(isinstance(normal_car,Car))
# print(isinstance(normal_car,ElectricCar))

# print(isinstance(electriccar,Car))
# print(isinstance(electriccar,ElectricCar))

# print(issubclass(ElectricCar,(Car,ElectricCar)))
# print(issubclass(Car,ElectricCar))

########################### Multiple Inheritance #########################

class Battery:
    
    def battery_info(self):
        return "This is battery \n"
    
class Engine:

    def engine_info(self):
        return "This is engine \n"

class ElectricCar2(Battery,Engine,Car):
    pass

my_new_electric_car=ElectricCar2("Tesla","Model X")

print("This funciton is inherited from the Car class !! \n")
prop=my_new_electric_car.return_properties()
print(prop)

print("This funciton is inherited from the Batter class !! \n")

bat=my_new_electric_car.battery_info()
print(bat)

print("This funciton is inherited from the Engine class !! \n")

eng=my_new_electric_car.engine_info()
print(eng)
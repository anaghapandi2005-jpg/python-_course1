"""class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.odometer = 0

    def describe_car(self):
        return f"{self.year} {self.brand} {self.model}"

    def drive(self, km):
        self.odometer += km
        print(f"Driving {km} km... Odometer: {self.odometer}")
class Battery:
    def __init__(self, size=70):
        self.size = size
    def describe_battery(self):
        print(f"Battery size: {self.size}-kWh")
    def get_range(self):
        if self.size == 70:
            range_km = 350
        elif self.size == 85:
            range_km = 450
        print(f"This car can go about {range_km} km on a full charge.")
my_ev=ElectricCar("Tesla", "Model S", 2024)
my_ev.battery.describe_battery()
my_ev.battery.get_range()


class ElectricCar(Car):
     def __init__(self, brand, model, year):
         super().__init__(brand,model,year)
     def drive(self,km):
         self.odometer+=km
         print(f"odometer {self.odometer}")
self.battery= Battery
my_ElectricCar =ElectricCar("Tesla","Ev",2000)
my_ElectricCar.describe_car()
my_ElectricCar.drive(1000)
my_ElectricCar.battery(69)
my_ElectricCar.drive(800)"""

#pqs
"""class Animal:
    def speak(self):
        return "Animal makes a sound"

class Dog(Animal):
    def speak(self):       # overriding
        return "Dog barks!"

class Cat(Animal):
    def speak(self):       # overriding
        return "Cat meows!"
d = Dog()
c = Cat()

print(d.speak())   # Output: Dog barks!
print(c.speak())   # Output: Cat meows!
"""
#test it your self
"""class Restaurant():
    def __init__(self, name, cuisine_type):
        self.name = name.title()
        self.cuisine_type = cuisine_type
        self.number_served = 0
class flavors():
    def __init(self,flavors"):
        self.flavor= flavor
    def ice(self):
        print("\nWe have the following flavors available:")
        for flavor in self.flavors:
            print(f"- {flavor}")

        
class IceCreamStand(Restaurant):
   def __init__(self, name, cuisine_type='ice_cream'):
        super().__init__(name, cuisine_type)
        self.flavors= ()
my_Flavour = IceCreamStand("Juicy")
my_Flavour.Flavour =("Chocolate")
"""
class User:
    def _init_(self, first_name, last_name, username, email, location):
        self.first_name=first_name
        self.last_name=last_name
        self.username=username
        self.email=email
        self.location=location
    def describe_user(self):
        print(f"name={self.first_name} {self.last_name} \nusername={self.username} \nemail={self.email}\nlocation={self.location}")
    def greet(self):
        print(f"good morning {self.first_name}")
class Admin(User):

    def __init__(self, first_name, last_name, username, email, location):
        super().__init__(first_name, last_name, username, email, location)
        self.privileges = []

    def show_privileges(self):
        print("\nPrivileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")
            
my_admin=Admin("anagha","s kumar","__ahgana","anagha@123","calicut")
my_admin.describe_user()
my_admin.show_privileges()











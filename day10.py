#6
# Parent class
class Restaurant:
    def __init__(self, name, cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Restaurant Name: {self.name}")
        print(f"Cuisine Type: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"{self.name} is now open!")


# Child class
class IceCreamStand(Restaurant):
    def _init_(self, name, cuisine_type, flavors):
        super()._init_(name, cuisine_type)   # call parent constructor
        self.flavors = flavors                 # new attribute

    def show_flavors(self):
        print("Available ice cream flavors:")
        for flavor in self.flavors:
            print(f"- {flavor}")
shop = IceCreamStand("Sweet Scoops", "Desserts", ["Vanilla", "Chocolate", "Strawberry", "Mango"])
shop.describe_restaurant()
shop.open_restaurant()
shop.show_flavors()
#9
class Car:
    def _init_(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def get_descriptive_name(self):
        return f"{self.year} {self.brand} {self.model}"


class Battery:
    def _init_(self, battery_size=75):
        self.battery_size = battery_size

    def describe_battery(self):
        print(f"Battery size: {self.battery_size}-kWh")

class ElectricCar(Car):
    def _init_(self, brand, model, year, battery_size=75):
        super()._init_(brand, model, year)     # Car constructor
        self.battery = Battery(battery_size)     # Has-a relationship (composition)


my_tesla = ElectricCar("Tesla","Model S",2025,100)
print(my_tesla.get_descriptive_name())
my_tesla.battery.describe_battery()

# Parent Class
class User:
    def _init_(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def describe_user(self):
        print(f"User: {self.first_name} {self.last_name}, Age: {self.age}")

    def greet_user(self):
        print(f"Hello {self.first_name}, welcome back!")
        

#7
class Admin(User):
    def _init_(self, first_name, last_name, age, privileges):
        super()._init_(first_name, last_name, age)
        self.privileges = privileges     # new attribute

    def show_privileges(self):
        print("Admin Privileges:")
        for p in self.privileges:
            print(f"- {p}")
admin_user = Admin(
    "Aarav", "Sharma", 30,
    ["can add post", "can delete post", "can ban user", "can reset passwords"]
)

admin_user.describe_user()
admin_user.show_privileges()
#3
class User:
    def _init_(self, first_name, last_name, email, location):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.location = location

    def describe_user(self):
        print("User Information:")
        print(f"Name     : {self.first_name} {self.last_name}")
        print(f"Email    : {self.email}")
        print(f"Location : {self.location}")

    def greet_user(self):
        print(f"Hello {self.first_name}, welcome back!")
user1 = User("Anagha", "Ammu", "anagha@example.com", "Kochi")

user1.describe_user()
user1.greet_user()





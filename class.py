class Dog:
    pass

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def bark(self):
        print(f"{self.name} is barking")
    def sit(self):
        print(f"{self.name} is sitting")
    def roll_over(self):
        print(f"{self.name} is roll's over ")
my_dog=Dog("Nima",3)
print (my_dog.name)
print (my_dog.age)
print(my_dog.bark())
print(my_dog.sit())
print(my_dog.roll_over())

class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
    def start(self):
        print(f"{self.brand} start easily")
    def stop(self):
        print(f"{self.brand} stops smoothly")
my_car=Car("Tesla","Ev")
my_car.start()
my_car.stop()

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def grade(self):
        if self.marks >= 90:
            grade="A"
        elif self.marks >= 75:
            grade="B"
        else:
            grade="C"
        print(grade)
my_grade=Student("Anagha",80)
my_grade.grade()     

class Restaurant:
    def __init__(self,name,cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type
    def open_restaurant(self):
        print(f"{self.name} is {self.cuisine_type}")
    def describe_restaurant(self):
        print(f"{self.name} is {self.cuisine_type}")
my_restaurant=Restaurant("Paragon","Indian")
    
        
"""class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.balance =balance
    def deposite(self,amount):
        print(f"{self.name} is deposite {amount}")
        bal=self.bal+amount
    def withdraw(self,amount):
        print(f"{self.name} is withdraw {amount}")
        bal=self.bal-amount
        print(bal)
        
my_bal=BankAccount("Anagha",20000)
my_bal.deposite()
my_bal.withdraw()"""

class Restaurant:
    """A class representing a restaurant."""

    def __init__(self, name, cuisine_type):
        """Initialize the restaurant."""
        self.name = name.title()
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Display a summary of the restaurant."""
        msg = f"{self.name} serves wonderful {self.cuisine_type}."
        print(f"\n{msg}")

    def open_restaurant(self):
        """Display a message that the restaurant is open."""
        msg = f"{self.name} is open. Come on in!"
        print(f"\n{msg}")

restaurant = Restaurant('the mean queen', 'pizza')
print(restaurant.name)
print(restaurant.cuisine_type)
restaurant.describe_restaurant()
restaurant.open_restaurant()
restaurant = Restaurant('Paragon', 'biriyani')
restaurant.describe_restaurant()
restaurant.open_restaurant()
restaurant = Restaurant('Tastym', 'Burger')
restaurant.describe_restaurant()
restaurant.open_restaurant()


class User:
    def __init__(self,first_name,last_name,username,email,location):
        self.first_name = first_name
        self.last_name = last_name
        self.username= username
        self.email= email
        self.location= location
    def describe_user(self) :
        print(f"{self.first_name} {self.last_name}")
        print(f" username: {self.username}")
        print(f" email: {self.email}")
        print(f" location: {self.location}")
    def greet_user(self):
        print(f"Welcome {self.username} !")
info=User("John","Mathews","John_mathews","john@gmail.com","Japan")
info.describe_user()
info.greet_user()

class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
        self.odometer = 0 #default
    def start(self):
        print(f"{self.brand} start easily")
    def stop(self):
        print(f"{self.brand} stops smoothly")
    def update_odometer(self,Km):
        if Km > self.odometer:
            self.odometer=Km
        else:
            print("you cannot rolled back")
    def drive(self,Km):
        if Km > 0:
            self.odometer+=Km
        else:
            print("you cannot rolled back")
        
my_car=Car("Tesla","Ev")
my_car.start()
my_car.stop()
print(my_car.odometer)
my_car.odometer=25
print(my_car.odometer)
my_car.update_odometer(100)
print(my_car.odometer)
my_car.drive(1000)
print(my_car.odometer)

#pqs1
class Bike:
    def __init__(self,brand,cc):
        self.brand =brand
        self.cc = cc
        self.mileage = 0
    def update_mileage(self,new_mileage):
        self.mileage += new_mileage
    def ride(self,Km):
        self.mileage+=Km
    
b1=Bike("KTM",250)
b1.ride(50)
print(b1.mileage)
b1. update_mileage(200)
print(b1.mileage)
b1.ride(30)
print(b1.mileage)

#2
class Phone:
    def __init__(self,brand):
        self.brand=brand
        self.battery=100
    def charge(self,percent):
        self.battery+=percent
        if self.battery > 100:
            self.battery=100
        print("battery full")
    def use(self,percent):
        self.battery -= percent
        if self.battery < 0:
            self.battery=0
            print({self.battery})

    def show_battery(self):
        print(f"battery:{self.battery}")
p=Phone("realme")
p.charge(70)
p.use(25)
p.show_battery()

#3
class Student:
    def __init__(self,name):
        self.name=name
        self.mark=0
    def update_marks(self,new_marks):
        self.mark = new_marks
    def add_bonus(self,bonus):
        self.mark +=bonus
my_student = Student("Anagha")
my_student.update_marks(80)
my_student.add_bonus(10)
print("Student Name:",my_student.name)
print("Total Marks:",my_student.mark)

class Restaurant():
    def __init__(self, name, cuisine_type):
        self.name = name.title()
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        msg = f"{self.name} serves wonderful {self.cuisine_type}."
        print(f"\n{msg}")

    def open_restaurant(self):
        msg = f"{self.name} is open"
        print(f"{msg}")
    def set_number_served(self, number_served):
        self.number_served = number_served

    def increment_number_served(self, additional_served):
        self.number_served += additional_served
restaurant = Restaurant('Paragon', 'biriyani')
restaurant.describe_restaurant()
print(f"\nNumber served: {restaurant.number_served}")
restaurant = Restaurant('tastym', 'pizza')
restaurant.describe_restaurant()

print(f"\nNumber served: {restaurant.number_served}")
restaurant.number_served = 430
print(f"Number served: {restaurant.number_served}")

restaurant.set_number_served(1257)
print(f"Number served: {restaurant.number_served}")

restaurant.increment_number_served(239)
print(f"Number served: {restaurant.number_served}")





    








       
        
        
        




        
        
        
        
        
        


       
        












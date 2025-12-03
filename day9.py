"""1
def greet_user():
    name="Anagha"
    print(f"Hello {name}")
greet_user()

#2
def fav_movies(title):
    print(f"One of my fav movie is {title}")
fav_movies("CIA")

#3
def make_coffee(type,size):
    print(f"you are ordered a {size} {type} coffee")
make_coffee("Cappuccino","Large")

#4
def make_coffee(type="Cappuccino",size="large"):
    print(f"you are ordered a {size} {type} coffee")
make_coffee()
#5
def des_animal(animal,habital="forest"):
    print(f"The {animal} lives in the {habital}")
des_animal("lion")
des_animal("tiger")
des_animal("penguin","Antartica")

#6
def capital_country(capital,country):
    return f" {capital} in {country}"
print(capital_country("Delhi","India"))
print(capital_country("Tokyo","Japan"))

#7
def make_book(author, title, pages=None):
    book = {
        "author": author,
        "title": title
    }
    if pages is not None:   # Only add pages if provided
        book["pages"] = pages
    return book
book1 = make_book("J.K. Rowling", "Harry Potter", 450)
book2 = make_book("Chetan Bhagat", "2 States")
book3 = make_book("APJ Abdul Kalam", "Wings of Fire", 180)
print(book1)
print(book2)
print(book3)
#8
    
    
#9    
notifications = ["update available", "new message", "system restart needed"]

def show_notifications(list):
    for note in list:
        print(note)

show_notifications(notifications)

#12
def make_pizza(*toppings):
    print("Pizza with the following toppings:")
    for item in toppings:
        print(f"- {item}")
    print()  
make_pizza("cheese", "olives")
make_pizza("paneer", "capsicum", "sweet corn")
make_pizza("mushroom")

#14
def plan_trip(name, *cities):
    print(f"\nTraveler: {name}")
    print("Cities to visit:")
    for city in cities:
        print(f"- {city}")
plan_trip("Anagha", "Delhi", "Mumbai")
plan_trip("Ammu", "Paris", "London", "Rome")
plan_trip("Arya", "Kochi", "Goa", "Bangalore", "Hyderabad")"""
#15
"""def add(a, b):
    print("Sum:", a + b)

def multiply(a, b):
    print("Product:", a * b)
    
import math_tools:

math_tools.add(10, 5)
math_tools.multiply(10, 5)"""









"""def greet():
    print("Hello, welcome!")

greet()

def greet(name):  # 'name' is a parameter
    print("Hello", name)

greet("Lybu")  # "Lybu" is an argument

def add(a, b):
    print(a + b)

add(5, 10)

def display_message():
    message=" I am learing python"
    print(message)
display_message()

def favourite_book(title):
    print(f" {title} is my fav book")
favourite_book("The Alchemist")

#passing arguments
def greet(name):
    print("Hello", name)

greet("Lybu")     # ← "Lybu" is an argument

#positional
def describe(name, age):
    print(name, "is", age, "years old.")

describe("Aisha", 20)
#multiple
def add(a, b):
    print(a + b)

add(10, 20)
add(100, 200)
add(2, 3)

#keyword
def describe(name, age):
    print(name, "is", age, "years old.")

describe(name="Aisha", age=20)

def fav(name,languages):
    print(f"{name}'s fav language is {languages}")
fav("fadhil","python")
fav(name="anagha",languages="C")
fav(languages="C++",name="Minni")

#default

def greet(name="Guest"):
    print("Hello", name)

greet()            # uses default → Guest
greet("Lybu")      # uses argument → Lybu

#equivelnt
def make_shirt(size="L", text="Python Rocks"):
    print(f"Size: {size}, Message: {text}")

make_shirt()                              # uses both defaults
make_shirt(size="L")                      # text uses default
make_shirt(text="Python Rocks")           # size uses default
make_shirt("L", "Python Rocks")           # positional
make_shirt(text="Python Rocks", size="L") # keyword, any order
make_shirt(size="xl",text="javascript rocks")
make_shirt("xl","Javascript rocks")


def power(base, exponent):
    print(base ** exponent)

power(2, 3)                  # positional → 8
power(exponent=3, base=2)    # keyword → 8
power(4,5)
power(exponent=5, base=4) 

def login(user, role="member"):
    print(user, "logged in as", role)

login("Lybu")           # role = default
login("AdminUser", "admin")

def book(title, author, price):
    print(title, "-", author, "-", price)

book("Atomic Habits", author="James Clear", price=499)

def names(name,country):
    print(f"{name} is from {country}")
names("anagha","India")

def movies(name,year):
    print(f"Movie: {name} in year: {year}")
movies(name="ARM",year=2024)

def welcome(name="Friend"):
    print("Welcome,", name)

welcome()
welcome("Anagha")

def phone(brand="Samsung", model="S21"):
    print(brand, model)

phone()
phone("Samsung","S21")
phone(model="S21")
phone(brand="Samsung", model="S21")

def area(length, width):
    print("Area:", length * width)

area(2, 4)
area(9, 4)
area(width=5, length=5)

def t_shirt(size,message):
    print(f" {size} : {message}")
t_shirt("L","Python rocks")
t_shirt(message="Javascript rocks",size="M")

def describe_city(name,country="India"):
    print(f"{name} is in  {country}")
describe_city("Kerala")
describe_city("Kerala","America")
describe_city("Tamil Nadu")

def add(a, b):
    return a + b
result = add(5, 10)
print(result)    # → 15

def square(n):
    return n * n

print(square(6))     # 36

def greet(name="Guest"):
    return "Hello " + name

print(greet())          # Hello Guest
print(greet("Lybu"))    # Hello Lybu


def build_user(name, age):
    return {
        "name": name,
        "age": age
    }

user = build_user("Anagha",20)
print(user)


""""""def double(number):
    return number*2
while True:
    num=input("Enter the number:(no)")
    if num == "no":
        break
    num=int(num)
    value=double(num)
    print(value)"""
    
def dict(name,age,grade):
    return{
           "name":name,
           "age":age,
           "grade":grade
    }
result=dict("Anagha",20,"A")
print(result)

def check(number):
    if number % 2 == 0:
        return "number is even"
    else:
        return "number is odd"
    
    
while True:
    num=input("Enter a number(no to quit)")
    if num == "no":
        break
    num=int(num)
    result=check(num)
    print(result)
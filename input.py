"""name = input("Enter your name: ")
print("Hello", name)

age =int(input("Enter your age: "))
print(age + 1)

salary = float(input("Enter your salary: "))
print(salary * 1.10)

print(10 % 3)   # 1
print(25 % 5)   # 0
print(7 % 2)    # 1   (odd number)

num = int(input("Enter a number: "))

if num % 2==0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")

if num % 5 == 0:
    print("Multiple of 5")"""

"""for i in range(1, 21):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is not even")"""
"""for num in range(1, 50):
    if num % 2 == 0 and num % 3 == 0:
        print(num)
"""
"""numbers = [12, 7, 9, 20, 33, 44]

for n in numbers:
    if n % 2 == 0:
        print(n, "even")
    else:
        print(n, " odd")"""

"""for num in range(1,31):
    if num % 3 ==0 and num % 5 ==0:
        print("FizzBuzz")
    elif num % 3 ==0:
        print("Fizz")
    elif num % 5 ==0:
        print("Buzz")
    else:
        print(num)"""

"""num=int(input("Enter the number:"))
if num % 7 ==0:
    print("number is divisible")
else:
    print("number is not divisible")"""

"""for num in range(1,101):
    if num % 4 == 1:
        print(num)"""""
"""count=0
for num in range(1,51):
    if num % 3 ==0:
        count+=1
print(count)

cars=input("What kind of car would you like")
print(f"Let me see if I can find you a {cars.title()}")

#resturant seating
party = input("How many people are in your dinner party tonight")
party = int(party)
if party > 8:
    print("You'll have to wait for a table")
else:
    print("Your table is ready")
#multiple of 10
num=int(input("enter the number:"))
if num % 10 == 0:
    print(f"{num} is a multiple of 10")
else:
    print(f"{num} is not a multiple of 10")"""

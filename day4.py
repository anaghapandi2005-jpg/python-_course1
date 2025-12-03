#1
weather="rainy"
if weather=="sunny":
    print("its a sunny day")
elif weather=="rainy":
    print("its rainy day")
elif weather=="cloudy":
    print("its cloudy day")
else:
    print("no weather here")

#2
age=10
if age<5:
    print("ticket is free")
elif age>5:
    print("ticket price is 50")
elif age>10:
    print("ticket price is 100")
elif age>18:
    print("ticket price is 150")
else:
    print("ticket charge is 80")
#3
fav_colors=["red","blue","yellow"]
if "red" in fav_colors:
    print("red is in the list")
if "green" in fav_colors:
    print("green is not in the list")
if "yellow"in fav_colors:
    print("yellow in the list")
if"brown" in fav_colors:
    print("brown is in the list")
#4
score=70
if score>=90:
    print("Grade is A")
elif score>=75:
    print("Grade is B")
elif score>=50:
    print("Grade is C")
elif score>=35:
    print("Grade is D")
else:
    print("Failed")
#5
usernames=["admin","guest","anu","juvi"]
for user in usernames:
    if user=="admin":
        print("Hello Admin!,How are you")
    elif user=="guest":
        print("Hello Guest Welcome")
    else:
        print(f"{user} Thankyou for the login")
#6
lists=[]
if lists:
    for lis in lists:
        print(lis)
else:
    print("there is no notification")
#7
avail_fruits=["grape","mango","orange","watermelon","apple"]
req_fruits=["garpe","watermelon","cherry"]
for fruit in req_fruits:
    if fruit in avail_fruits:
        print(f"{fruit} is available")
    else:
        print(f"{fruit} is not available")
#8
regi_emails=["anu@gmail.com","aadi@gmail.com","ak@gmail.com","ammu@gmail.com"]
new_emails=["Anu@gmail.com","ak@gmail.com","shalu@123@gmail.com"]
for emails in new_emails:
    if emails.lower() in regi_emails:
        print(f"{emails} is already registerd")
    else:
        regi_emails.append(new_emails)
        print(f"{emails} is now registred")
        print(emails)
    #9
marks=[80,50,30]
for m in marks:
    if m >=35:
        print("passed")
    else:
        print("failed")
#10
numbers=list(range(1,16))
for num in numbers:
    if num%3 and num%5:
        print("FizzBuzz")
    elif num%3:
        print("Fizz")
    elif num%5:
        print("Buzz")
    else:
        print("num")
#11
cars = ["BMW", "Tesla", "Verna", "Honda"]

if "BMW" in cars:
    print("BMW: A perfect performance and luxury.")

if "Tesla" in cars:
    print("Tesla: The future of electric vehicles!")

if "verna" in cars:
    print("verna: Reliable and fuel efficient.")

if "Audi" in cars:
    print("Audi: Smooth and stylish.")

if "Honda" in cars:
    print("Honda: Affordable.")
#12
temp = 30

if temp < 20:
    print("It's cold")
elif temp >= 20 and temp <= 30:
    print("The weather is warm")
else:
    print("It's hot ")
#13
marks = 82 

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print(" Failed")

#14
role = "employee" 

if role == "manager":
    print("Full access to system and reports")
elif role == "employee":
    print(" access to work-related ")
elif role == "visitor":
    print(" access to public information")
else:
    print(" no worrk")

#15
games = ["gta","pubg","freefire"]
for game in games:
    if game=="gta":
        print(f"{game} is available")
    if game=="minimiltia":
        print(f"{game} is not available")
    if game=="pubg":
        print(f"{game} is available")

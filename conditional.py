print("apple" == "apple")
print("Apple" == "apple")
print("banana" != "grape")
print("python" != "Python")


print("Python".lower() == "python")
print("HELLO".lower() != "hello")
print(25 == 25)
print(15 != 10)
print(10 > 5)
print(7 < 3)
print(20 >= 20)
print(9 <= 8)
age = 25
print(age > 18 and age < 30)
score = 40
print(score >= 50 and score <= 100)
color = "blue"
print(color == "red" or color == "blue")
num = 15
print(num == 10 or num == 20)
#in
fruits = ["apple", "mango", "banana"]
con="apple" in fruits
print(con)
i="grape" in fruits
print(i)
j="grape" not in fruits
print(j)
k="mango" not in fruits
print(k)

#if
age = 18

if age >= 18:
    print("You are an adult!")

#if else
age = 15

if age >= 18:
    print("You can vote.")
else:
    print("You are too young to vote.")
#if_elif_else
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D") 

age = 20
has_id = True

if age >= 18 and has_id:
    print("Entry allowed.")
temperature=90
if (temperature>30):
    print("It's hot!")

score=70
if score > 50:
    print("Passed")
score=60
if score > 50:
    print("Passed")

num = 7

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

username = "admin"

if username == "admin":
    print("Access granted")
else:
    print("Access denied")

#alien colors 1
alien_color = 'green'

if alien_color == 'green':
    print("You just earned 5 points!")

alien_color = 'red'

if alien_color == 'green':
    print("You just earned 5 points!")

#alien colors 2
alien_color = 'green'

if alien_color == 'green':
    print("You just earned 5 points!")
else:
    print("You just earned 10 points!")

alien_color = 'yellow'

if alien_color == 'green':
    print("You just earned 5 points!")
else:
    print("You just earned 10 points!")
#alien3
alien_color = 'red'

if alien_color == 'green':
    print("You just earned 5 points!")
elif alien_color == 'yellow':
    print("You just earned 10 points!")
else:
    print("You just earned 15 points!")

#stages of life
age = 17

if age < 2:
    print("You're a baby!")
elif age < 4:
    print("You're a toddler!")
elif age < 13:
    print("You're a kid!")
elif age < 20:
    print("You're a teenager!")
elif age < 65:
    print("You're an adult!")
else:
    print("You're an elder!")
#fav fruit

favorite_fruits = ['blueberries', 'salmonberries', 'peaches']

if 'bananas' in favorite_fruits:
    print("You really like bananas!")
if 'apples' in favorite_fruits:
    print("You really like apples!")
if 'blueberries' in favorite_fruits:
    print("You really like blueberries!")
if 'kiwis' in favorite_fruits:
    print("You really like kiwis!")
if 'peaches' in favorite_fruits:
    print("You really like peaches!")
#mini coding actvty
scores = [45, 78, 89, 55, 92, 66, 72, 81]
scores.sort(reverse=True)
print(scores[:3])
for i in scores:
    if i>70:
        print(i)
copy=scores[:]
print(copy)

#pizza
favorite_pizzas = ['pepperoni', 'hawaiian', 'veggie']
copy=favorite_pizzas[:]
print(copy)
favorite_pizzas.append("bbq chicken")
print(favorite_pizzas)
copy.append("mashroom")
print(copy)
for n in favorite_pizzas:
    print(f"my favourite pizza is {n}")
for m in copy:
    print(f" friends fav pizza is {m}")

#buffet
basic_fd=("biriyani","sandwich","pizza","shawaya","shawarma")
for n in basic_fd:
    print(n)
basic_fd=("puffs","chilly chicken","alfam","shawaya","shawarma")
for i in basic_fd:
    print(i)



requested_toppings = ['mushrooms', 'olives', 'paneer']

if 'paneer' in requested_toppings:
    print("Add extra paneer to the pizza!")

fruits=[]
if fruits:
        print("the list is not empty")
else:
        print("the list is empty")


names=["ramu","raju","suji"]
for n in names:
    if n=="suji":
        print(f"hello how are you {n}")
    else:
        print(f"hello {n}")


fruits=["apple","orange","grape"]
for fruit in fruits:
    if fruit=="grape":
        print(f" i like {fruit} fruit")
    else:
        print(fruit)

available_toppings = ['mushrooms', 'corn', 'olives', 'paneer', 'tomato']
requested_toppings = ['olives', 'chicken', 'corn']

for topping in requested_toppings:
    if topping in available_toppings:
        print(f"Adding {topping}...")
    else:
        print(f"Sorry, {topping} is not available.")

avail_bikes=["mt","vespa","honda","ktm","duke","ns"]
req_bikes=["mt","honda","ether"]
for bikes in req_bikes:
    if bikes in avail_bikes:
        print(f"{bikes} is available")
    else:
        print(f"sorry {bikes} not available")

available_items = ['burger', 'fries', 'pizza', 'sandwich', 'pasta']
favs=['burger','pizza','biriyani']
for item in favs:
    if item in available_items:
        if item=="pizza":
            print(f"{item} is good")
            print(f"{item} is avilable here")
    else:
        print(f"{item} is  not avilable here")
    if available_items==0:
        print("empty")
print("order completed")


names=["anu","arjun","amrutha","akshay","arathi"]
n="arathi"
if n in names:
    print(f"{n} is my best friend")
else:
    print(f"{n} is not my frnd")



























alien_0 = {
    "color": "green",
    "points": 5,
    "x_position": 0,
    "y_position": 25
}

print(alien_0["color"])
print(alien_0["points"])

alien_0["speed"] = "fast"
alien_0["power"] = 80
print(alien_0)


alien_1 = {}  # empty dictionary

alien_1["color"] = "yellow"
alien_1["points"] = 10
alien_1["x_position"] = 10
alien_1["y_position"] = 20

print(alien_1)

alien_0["color"] = "red"        # changing the color
alien_0["points"] = 10         # updating points
print(alien_0)

del alien_0["power"]
print(alien_0)

removed_value = alien_0.pop("speed")
print(removed_value)     # shows removed value

#1
student={
            "name":"Athul",
            "age":20 ,
            "grade":"A"}
print(student["name"])
print(student["age"])
print(student["grade"])
#2 add new details
car = {"brand": "Tesla"}

car["model"]="Model 3"
car["year"]=2023
print(car)
#3
player = {"name": "Lybu", "score": 20}
player["score"]=35
print(player)
#4
movie = {"title": "Interstellar", "rating": 9}

print(movie["title"])
print(movie["rating"])
#5
profile={}
profile["username"]="ammmmz__"
profile["email"]="ammu@gmail.com"
profile["country"]="India"
print(profile)
#6
book = {
    "title": "Atomic Habits",
    "author": "James Clear",
    "price": 499,
    "discount": 10
}
del book["discount"]
print(book)
#7
settings = {
    "volume": 70,
    "brightness": 50,
    "mode": "dark"
}

rem_value=settings.pop("brightness")
print("removed",rem_value)
print(settings)

#9
character={}
character["name"]="John"
character["level"]=1
character["health"]=100
character["inventory"]=[]
character["inventory"].append("sword")
character["inventory"].append("shield")
character["level"]=character["level"]+1
remove=character.pop("health")
print(character)
print(remove)
#project1
#step1
player={ 
          "name":"Mario",
          "level":4,
          "health":100,
          "inventory":[]
        }
#step2
player["inventory"].append("Bow")
player["inventory"].append({"Arrows",10})
player["inventory"].append("Healing Potion")
#step3
player["level"]=player["level"]+1
#step4
player["mana"]=30
#step5
player["health"]=85
#step6
del player["mana"]
#step7
player["inventory"].pop(2) #else remove["Healing potion"]
#step8
print(player)

#project2
#step1
user={
       "username":"__ahgana",
       "email":"aanagha@gmail.com",
       "is_active":True,
       "skills":[]

    }
#step2
user["skills"].append("Python")
user["skills"].append("Html")
user["skills"].append("Css")
#step3
user["last_login"]="2025-01-23"
user["plan"]="free"
#step4
user["plan"]="pro"
#step5
del user["is_active"]
#step6
user["skills"].remove("Css")
#step7
user.pop("last_login")
#step8
print(user)

fav_languages = {
    "arun": "python",
    "diya": "javascript",
    "ravi": "c++",
    "meena": "java"
}

for name,language in fav_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}.")

alien={
         "color":"blue",
         "points":15,
         "x_position":5,
         "y_position":10
         
       }
alien["speed"]="medium"
print(alien)
print(alien.get("weapon","no weapon assigned"))
fav_languages={ "Anu":"Python",
               "Atul":"C++",
               "Akshay":"Java",
               "Amrutha":"Dart",
               "Arjun":"Javascript" 
               }
for num1,num2 in fav_languages.items():
    print(num1,num2)

person={
        "First_name":"John",
        "Second_name":"Mathews",
        "Age":21,
        "City":"Kochi"
}
print(person["First_name"])
print(person["Second_name"])
print(person["Age"])
print(person["City"])
#fav numbers
fav_num={
         "Shalu":37,
         "Minni":42,
         "Atul":40,
         "Akshay":4,
         "Abhi":2
          
        }
n=fav_num["Shalu"]
print(f"Shalu's fav number is {n}")
n=fav_num["Minni"]
print(f"Minni's fav number is {n}")
n=fav_num["Atul"]
print(f"Atul's fav number is {n}")
n=fav_num["Akshay"]
print(f"Akshay's fav number is {n}")
n=fav_num["Abhi"]
print(f"Abhi's fav number is {n}")

"""print(f"anagha's favorite number is {fav_num["Shalu"]}")
print(f"minni's favorite number is {fav_num["minni"]}")
print(f"sha's favorite number is {fav_num["sha"]}")
print(f"fadhi's favorite number is {fav_num["fadhi"]}")
print(f"lybu's favorite number is {fav_num["lybu"]}")
"""
#glossary
python={
        "variables":"store information",
        "strings":"set of characters",
        "loops":"used to repeat a block of code multiple times",
        "lists":" Collection used to store multiple items",
        "dictionary":"to store key value pairs"
    }
for key,value in python.items():
    print(f"{key.title()} : {value}")


fav_languages={ "Minni":"Python",
               "John":"C++",
               "Akshay":"Java",
               "Babi":"Dart",
               "Shalu":"Javascript"}
for key in sorted(fav_languages.keys()):
    print(key)
sets={"anu","anu","atul","shalu","minni"}
print(sets)

fav_languages={ "Minni":"Python",
               "John":"C++",
               "Akshay":"Java",
               "Babi":"Dart",
               "Shalu":"Javascript",
               "John":"Python"
            }
for key in set(fav_languages.keys()):
    print(key)























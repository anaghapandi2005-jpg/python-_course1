#1
book={ 
        "title":"Wings of fire",
        "author":"A.P.J. Abdul Kalam",
        "year":1999,
        "genre":"autobiography" 
    }
for key,value in book.items():
    print(f"{key.title()} is {value}")

"""else this step
print("Title:",book["title"])
print("author:",book["author"])
print("year:",book["year"])
print("genre:",book["genre"])"""
#2
fav_foods={
            "Ponnu":"Alfam",
            "Chinnu":"Pasta",
            "Minnu":"Maggie",
            "Sachu":"Shawarma",
            "Sandra":"Sandwich"
        }
for key,value in fav_foods.items():
    print(f"{key} likes {value} very much!")
#3
glossary = {
    "Variable": "A name that stores a value.",
    "List": "A collection of multiple items stored in a single variable.",
    "Tuple": "An ordered collection like list but immutable.",
    "Dictionary": "A collection of key–value pairs.",
    "Function": "A block of code that performs a specific task.",
    "Loop": "Used to repeat a block of code multiple times.",
    "Module": "A file containing Python code that can be imported and reused.",
    "Class": "A blueprint for creating objects in object-oriented programming.",
    "Boolean": "A data type that represents True or False values.",
    "String": "A sequence of characters enclosed in quotes."
}
for key,value in glossary.items():
    print(f"{key} : {value}")
#4
mountains = {
    "Mount Everest": "Nepal",
    "K2": "Pakistan",
    "Kangchenjunga": "India",
    "Matterhorn": "Switzerland",
    "Mount Kilimanjaro": "Tanzania"
}
for key,value in mountains.items():
    print(f"{key} is situated in {value}")
for key in mountains.keys():
    print(key)
for value in mountains.values():
    print(value)
#5
fav_games={
            "anu":"gta",
            "ammu":"pubg",
            "ponnu":"free fire",
            "chinnu":"pess"
        }
list=["anu","ammu","fahi","ponnu","arjun"]
for lis in list:
    if lis in fav_games:
        print(f" Thank you {lis} for taking the poll")
    else:
        print(f"{lis} ,you are invited to take the poll about your fav games")
#6
friends=[
    {"name": "Anu", "age": 20, "city": "Kochi"},
    {"name": "Ravi", "age": 22, "city": "Chennai"},
    {"name": "Meera", "age": 21, "city": "Bangalore"}
    ]
for friend in friends:
    print("Name:",friend["name"])
    print("Age:",friend["age"])
    print("City:",friend["city"])
    print()
#7
cars = [
    {"brand": "Toyota", "model": "Innova", "owner": "Arun"},
    {"brand": "Honda", "model": "City", "owner": "Lekha"},
    {"brand": "Suzuki", "model": "Swift", "owner": "Ravi"}
]
for car in cars:
    print("Brand:",car["brand"])
    print("Model:",car["model"])
    print("Owner:",car["owner"])
    print() #blank line to seperates dictionaries in list
#8
favorite_sports = {
    "Arun": ["Cricket", "Football"],
    "Meera": ["Badminton", "Tennis", "Hockey"],
    "Ravi": ["Kabaddi", "Cricket"],
    "Sneha": ["Basketball", "Volleyball"]
}
for key,value in favorite_sports.items():
    print(f"{key}'s favorite sports are {value}")
#9
favorite_books = {
    "Anagha": ["Harry Potter", "The Alchemist", "Wings of Fire"],
    "Ammu": ["Pride and Prejudice", "Little Women", "Jane Eyre"],
    "Rahul": ["The Hobbit", "Rich Dad Poor Dad", "Atomic Habits"]
}

for name, books in favorite_books.items():
    print(f"{name}'s favourite books is {books}")
    print()

#10
countries = {
    "India": {"population": "1.4B", "capital": "New Delhi", "continent": "Asia"},
    "USA": {"population": "331M", "capital": "Washington DC", "continent": "North America"},
    "Japan": {"population": "125M", "capital": "Tokyo", "continent": "Asia"}
}

for country, info in countries.items():
    print(f"{country}:{info}")

print("\n")
#11
students = {
    "minni": {"Maths": 90, "Science": 88},
    "shalu": {"Maths": 95, "Science": 91},
    "anagha": {"Maths": 85, "Science": 89}
}

for student, marks in students.items():
    print(f"{student}:{marks}")

print("\n")
#12
animals = {
    "Dog": {"type": "Mammal", "lifespan": 13, "diet": "Omnivore"},
    "Elephant": {"type": "Mammal", "lifespan": 60, "diet": "Herbivore"},
    "Lion": {"type": "Mammal", "lifespan": 15, "diet": "Carnivore"},
    "Parrot": {"type": "Bird", "lifespan": 50, "diet": "Herbivore"},
    "Snake": {"type": "Reptile", "lifespan": 20, "diet": "Carnivore"}
}

for animal, info in animals.items():
    print(f"{animal}:{info}")


print("\n")
#13
languages = {
    "shalu": ["English", "Malayalam"],
    "anagha": ["Hindi", "English"],
    "minni": ["Tamil", "Malayalam"]
}

for person, lang in languages.items():
    print(f"{person} speaks {lang}")

print("\n")
#14
movies = [
    {"name":"shalu","movie":"sumathivalavu,lokah"},
    {"name":"anagha","movie":"akashadhooth,arm"},
    {"name":"minni","movie":"echo,premalu"}
]
for movie in movies:
    print(movie)

print("\n")
#15
tourist_info = {
    "Kochi": {"landmark": "Marine Drive", "best season": "Winter"},
    "Delhi": {"landmark": "Red Fort", "best season": "Winter"},
    "Mumbai": {"landmark": "Gateway of India", "best season": "Monsoon"}
}

for city, details in tourist_info.items():
    print(f"{city}:{details}")
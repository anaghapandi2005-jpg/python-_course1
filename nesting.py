players = [
    {"name": "Archer", "health": 85, "level": 3},
    {"name": "Knight", "health": 100, "level": 4},
    {"name": "Mage", "health": 60, "level": 5}
]
for play in players:
    print(play["name"])
    print(play["health"])
    print(play["level"])
for player in players:
    print(player.keys())
    print(player.values())
#example1
employees = [
    {"name": "Riya", "role": "Developer", "salary": 60000},
    {"name": "Aman", "role": "Designer", "salary": 50000},
    {"name": "Neha", "role": "Manager", "salary": 75000}
]
for emp in employees:
    print(f"{emp["name"]} is a {emp["role"]} earns {emp["salary"]}")

#example2
products = [
    {"name": "Laptop", "price": 55000, "quantity": 4},
    {"name": "Keyboard", "price": 1200, "quantity": 10},
    {"name": "Headset", "price": 3000, "quantity": 6}
]
for item in products:
    total=item["price"]*item["quantity"]
    print(f"{item["name"]} price is {total}")
#example3
books = [
    {"title": "Python Basics", "author": "Eric Matthes", "year": 2015},
    {"title": "C Programming", "author": "Dennis Ritchie", "year": 1988},
    {"title": "AI Revolution", "author": "Nick Bostrom", "year": 2012}
]
for book in books:
    if book["year"] > 2010:
        print(book["title"])

#example4
movies = [
    {"title": "Inception", "rating": 9, "genre": "Sci-Fi"},
    {"title": "Avengers", "rating": 8, "genre": "Action"},
    {"title": "Cars 3", "rating": 7, "genre": "Animation"}
]
for movie in movies:
    if movie["rating"] >= 8:
        print(movie["title"])

#example5
students = [
    {"name": "Arjun", "present": True},
    {"name": "Meera", "present": False},
    {"name": "Karan", "present": True}
]
count=0
for student in students:
    if student["present"]==True:
        count=count+1
print("total student present:",count)
#example6
transactions = [
    {"type": "deposit", "amount": 5000},
    {"type": "withdraw", "amount": 1500},
    {"type": "deposit", "amount": 2000}
]
balance=0
for tran in transactions:
    if tran["type"]=="deposit":
        balance=balance+tran["amount"]
    else:
    #if tran["type"]=="withdraw":
        balance=balance-tran["amount"]
print(f"final amount= {balance}")

#list of dictionaries
car1 = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2018
}

car2 = {
    "brand": "Honda",
    "model": "Civic",
    "year": 2020
}

car3 = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 2022
}
cars = [car1, car2, car3]
for car in cars:
    print(car)








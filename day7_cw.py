student1={
            "name":"Minnika",
            "marks":{
                      "math":95,
                      "science":90,
                      "english":85
                    }
        }
student2={
             "name":"Sahala",
             "marks":{
                       "math":40,
                       "science":60,
                       "english":50
                    }
        }
student3={
            "name":"Anu",
            "marks":{
                        "math":80,
                        "science":70,
                        "english":89
                    }
        }
students=[student1,student2,student3]
for student in students:
    print(f"Students name:{student["name"]}")
    marks=student["marks"]
    total_mark=marks["math"]+marks["science"]+marks["english"]
    print(f"Total marks={total_mark}")
    if total_mark >=240:
        print("Grade:A")
    elif total_mark >=180:
        print("Grade:B")
    else:
        print("Grade:C")

student = {
    "name": "Arjun",
    "skills": ["Python", "React", "MongoDB"],
    "scores": [88, 76, 92]
}
print(student["skills"])
print(student["skills"][0])
print(student["skills"][1])
print(student["skills"][2])
#problem1
course = {
    "title": "Full-Stack Development",
    "modules": ["HTML", "CSS", "JavaScript", "React"]
}

print(course["modules"][2])
#problem2
player = {
    "name": "Ronaldo",
    "goals": [1, 2, 0, 3, 1]
}
print(player["goals"][0]+player["goals"][1]+player["goals"][2]+player["goals"][3]+player["goals"][4])
#problem3
order = {
    "items": ["Pizza", "Pasta", "Coke"],
    "prices": [250, 180, 40]
}

sum=order["prices"][0]+order["prices"][1]+order["prices"][2]
print(sum)
 #list in a dictionary
 #problem1
favorites = {
    "John": ["Apple", "Banana"],
    "Anna": ["Mango", "Orange"],
    "Peter": ["Kiwi"]
}
print(favorites["John"])
favorites["Anna"].append("Grape")
print(favorites)
print(len(favorites["Peter"]))
#problem2
classroom = {
    "7A": ["Math", "English"],
    "7B": ["Science"],
    "7C": ["History", "Geography"]
}
print("Subjects in 7 C:",classroom["7C"])
classroom["7B"].append("Physics")
print(classroom)
print("Total number of classeses :",len(classroom))
#problem3
store = {
    "Electronics": ["Laptop", "Mobile"],
    "Clothing": ["Shirt"],
    "Books": ["Novel", "Comics"]
}
print(store["Electronics"])
store["Electronics"]+=["Tablet"]
print(store["Electronics"])
total=(len(store["Electronics"])+len(store["Clothing"])+len(store["Books"]))
print("Total items:",total)
#problem4
friends = {
    "Alex": ["Chess", "Football"],
    "Bella": ["Painting"],
    "Chris": ["Coding", "Gaming", "Cycling"]
}
print(friends["Chris"][1])
friends["Bella"][0]="Drawing"
friends["Bella"].append("Writing")
print(friends["Bella"])
for key,value in friends.items():
    print(f"{key}'s {value}")
#problem5
movies = {
    "Action": ["Avengers", "Mad Max"],
    "Comedy": ["Mr. Bean"],
    "Drama": ["Titanic", "Joker"]
}
print(movies["Drama"])
movies["Action"].remove("Mad Max")
print(movies)
movies["Drama"].append("Mad Max")
print(movies)
total_movies=len((movies["Action"])+(movies["Comedy"])+(movies["Drama"])))
print(total_movies)

















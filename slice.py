languages = ["Python", "Java", "C++", "JavaScript", "Go", "Rust"]

l=(languages[:3])
print(l)
print(languages[:])
print(languages[-1:])
print(languages[-3:])
print(languages[0:5:2])
lang=languages[:]
print(lang)
print(languages)
l=lang[:3]
for n in l:
    print(n)
#1
cities = ["Delhi", "Mumbai", "Kochi", "Chennai", "Bangalore", "Hyderabad", "Goa"]
n=cities[:3]
for i in n:
    print(i)
n=cities[2:]
for i in n:
    print(i)
n=cities[-2:]
for i in n:
    print(i)
n=cities[1:5]
for i in n:
    print(i)
#2
n=cities[0: :2]
for i in n:
    print(i)
n=cities[: :-1]
for i in n:
    print(i)
#fav food 3

foods=["biriyani","mandi","shawarma","shawaya","alfam","pizza","fried rice","meals"]
print(foods)
n=foods[2:5]
for i in n:
    print(i)
n=foods[:4]
for i in n:
    print(i)
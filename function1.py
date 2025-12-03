"""def make_profile(name,city="Unknown"):
    return{
            "name":name,
            "city":city
        }
while True:
    name = input("Enter the name(quit to stop):")
    if name == "quit":
        break  
    city=input("Enter a city(or no to stop)")  
    if city == "no":
         profile=make_profile(name)
    else:
        profile=make_profile(name,city)    
    for key,value in profile.items():
        print(key,':', value)  """
        
        
        
"""def city_country(city, country):
    return f"{city.title()}, {country.title()}"

city = city_country('santiago', 'chile')
print(city)

city = city_country('ushuaia', 'argentina')
print(city)

city = city_country('longyearbyen', 'svalbard')
print(city)"""

"""def make_album(artist,album="unknown"):
    return{
        "artist":artist,
        """   
        
        
"""def show_items(lists):
    for value in lists:
        print(value)
    list=["fadi","anagha","minni","shalu"]
    show_items(list)
"""


def item(names):
    names.append("Self Stack")
students=["fadi","anu","shalu","minni"]
item(students)
print(students)


def item(names):
    names.append("Self Stack")
students=["fadi","anu","shalu","minni"]
stud=students[:]
name=item(stud)
print(students)
print(name)


def items(list):
    list.pop()
    return list
name=["python","java","javacript","C++"]
print (items(name[:]))
print(name)



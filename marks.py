marks=[89,76,92,85]
marks.append(80)
print(marks)

tasks=["study","practice python","exersise"]
tasks.append("in")
tasks.append("self stack")
print(tasks)
tasks.remove("study")
print(tasks)



name=["fadi","anagha","shalu","minni"]
print(name[0])
print(name[3])

lists=["anu","arun","varun","lovely","nikin"]
print(f"{lists[0]} welcome to home")
print(f"{lists[1]} welcome to home")
print(f"{lists[2]} welcome to home")
a=lists.pop(0)
print(a)

print(f"{a} can't come")
del(lists[1])
lists.insert(0,"fahi")
print(f"{lists[0]} welcome to home")
lists.insert(2,"suka")
print(lists)
lists.append("vysh")
print(lists)

print(f"{lists[0]} welcome to dinner")
print(f"{lists[1]} welcome to dinner")
print(f"{lists[2]} welcome to dinner")
print(f"{lists[3]} welcome to dinner")
print(f"{lists[4]} welcome to dinner")
print(f"{lists[5]} welcome to dinner")

a=lists.pop(0)
print(a)
print(f"{a} you can't invite them")
b=lists.pop(1)
print(b)
print(f"{b} you can't invite them")
c=lists.pop(3)
print(c)
print(f"{c} you can't invite them")
print(f"{lists[0]} you're still invited")
print(f"{lists[1]} you're still invited")

#day2 practice qs

coworkers=["atul","akshay","abay","ajay"]
print(coworkers[0])
print(coworkers[1])
print(coworkers[2])
print(coworkers[3])

#2
print(f"you're doing great,{coworkers[0]}")
print(f"you're doing great,{coworkers[1]}")
print(f"you're doing great,{coworkers[2]}")
print(f"you're doing great,{coworkers[3]}")

#3
fav_sports=["football","cricket","kho kho"]
print(f"{fav_sports[0]} is exciting sports in the world ")
print(f"{fav_sports[1]} is popular bat and ball sport")
print(f"{fav_sports[2]} is running chasing sport")

#4
bike_brands=["duke","mt","vespa","honda"]
print(f" i would love to ride a {bike_brands[0]} bike")
print(f" i would love to ride a {bike_brands[1]} bike")
print(f" i would love to ride a {bike_brands[2]} bike")
print(f" i would love to ride a {bike_brands[3]} bike")

#5
app=["whatsapp","instagram","youtube"]
print(f"i can't start my day without {app[0]}")
print(f"i can't start my day without {app[1]}")
print(f"i can't start my day without {app[2]}")

#6
a=app.pop(0)
print(f"{a} is removed")
app.insert(0,"purple")
print(app)

#7
animals=["cat","dog","lion","zebra","cow"]
print(animals)
print(f"{animals[0]} is my fav")
animals.insert(0,"horse")
print(animals)
animals.insert(3,"goat")
print(animals)
animals.append("elephant")
print(animals)

#8
print("only three animals can stay")
animals.pop(0)







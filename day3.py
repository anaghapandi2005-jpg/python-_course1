#day pqs
#1
ice_cream=["vanila","chocolate","butterscotch"]
for p in ice_cream:
    print(p)
for p in ice_cream:
    print(f"i really like {p}")
print(f"i like very much")

#2
sports=["football","cricket","kho kho","volley ball"]
for s in sports:
    print(s)
for s in sports:
    print(f"I enjoy playing {s}!")

#3
for num in range(1,31):
    print(num)

#4
for num in range(2,41,2):
    print(num)

#5
num=list(range(1,10001))
print("min:",min(num))
print("max:",max(num))
print("total:",sum(num))

#6
for num in range(5,51,5):
    print(num)

#7
lists=[]
for num in range(1,16):
    print(num)
    lists=num**3
    print(f"cube of {num} is {lists}")

#8
lists=[num**3 for num in range(1,16)]
print(lists)

#9
lis=["bag","book","pen","pencil","eraser","sharpner","box","compass"]
print(lis[:3])
print(lis[3:6])
print(lis[-3:])

#10
favmovies=["vikramadithyan","cid moosa","kochi rajav"]
copy=favmovies
print(copy)
favmovies.append("solo")
copy.append("charlie")
for i in favmovies:
    print("favmovies:",i)
for j in copy:
    print("copy:",j)

#11
dinner=["chicken","biriyani","mandi","shawarma","shawaya"]
for d in dinner:
    print(d)

#12
animals=["cat","dog","cow"]
for a in animals:
    print(a)
    print(f"{a} is a great pet")
print("all are good")

#13
for num in range(20,0,-1):
    print(num)

#14
odd_numbers=list(range(1,26,2))
for number in odd_numbers:
    print(number)

#15
numbers=list(range(1,13))
for num in numbers:
    print(num**2)   


threes = list(range(3, 31, 3))

for number in threes:
    print(number)

cubes = []
for number in range(1, 11):
    cube = number**3
    cubes.append(cube)

for cube in cubes:
    print(cube)

cubes = [number**3 for number in range(1,11)]

for cube in cubes:
    print(cube)



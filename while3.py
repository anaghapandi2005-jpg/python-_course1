"""i=0
word=input("enter a word(type quit if you want to exit):")
vowels="aeiouAEIOU"
while i <= len(word):
    if word[i] in vowels:
        i+=1
        continue
    print(word[i])
    i+=1"""
"""#pizza
while True:
    pizza_toppings=input("enter the pizza toppings(exit):")
    if pizza"""
 
"""name=["fadil","anagha","shalu","minni"]
while name:
    current=name.pop()
    print(f" deleted name is {current}")"""
    
"""students = {"a": 10, "b": 20, "c": 30}

while students:
    key, value = students.popitem()
    print("Removed:", key, value)"""
    
"""current_user=["user1","user2","user3"]
confirmed=[]
while current_user:
    current=current_user.pop()
    confirmed.append(current)
    print(confirmed)
"""
"""pets=["cat","dog","rabbit","cat"]
while "cat" in pets:
    pets.remove("cat")
print(pets)"""

r"""esponse={}
active=True
while active:
    name=input("enter a name:")
    fav_languages=input("enter the languges:")
    response[name]=fav_languages
    more=input("yes or no:")
    if more =="no":
        active=False
print(response)"""

#problm1
dictonary={}
active=True
while active:
    user_names=input("Enter a username:")
    password=input("Enter password:")
    dictonary[user_names]=password
    more=input("yes or no")
    if more=="no":
        active=False
print(dictonary)   
 
        
    
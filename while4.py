"""#problm1
dictonary={}
active=True
while active:
    user_names=input("Enter a username:")
    password=input("Enter password:")
    dictonary[user_names]=password
    more=input("yes or no")
    if more=="no":
        active=False
print(dictonary)  """

"""#problem2
books={}
active=True
while active:
    book=input("Enter the book name :")
    author=input("Enter the author name:")
    books[book]=author
    msg=input("yes or no:")
    if msg == "no":
        active=False
print(books)"""
#deli
sandwich_orders = ['veggie', 'grilled cheese', 'turkey', 'roast beef']
finished_sandwiches = []

while sandwich_orders:
    sandwich = sandwich_orders.pop()
    print(f"I'm making your {sandwich} sandwich.")
    finished_sandwiches.append(sandwich)
for sandwichs in finished_sandwiches:
    print(f"I made a {sandwichs} sandwich.")
    
#no pastrami
sandwich_orders = [
    'pastrami', 'veggie', 'grilled cheese', 'pastrami',
    'turkey', 'roast beef', 'pastrami']
finished_sandwiches = []
print("Deli has run out of pastrami!")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')
while sandwich_orders:
    list=sandwich_orders.pop()    
    print(f"Im working  your {list} sandwich")
    finished_sandwiches.append(list)
for sandwich in finished_sandwiches:
    print(f"I made a {sandwich} sandwich")
    
#dream  vacation
name_prompt = "\nWhat's your name? "
place_prompt = "If you could visit one place in the world, where would it be? "
continue_prompt = "\nWould you like to let someone else respond? (yes/no) "
responses = {}

while True:
    name = input(name_prompt)
    place = input(place_prompt)
    responses[name] = place
    repeat = input(continue_prompt)
    if repeat != 'yes':
        break
print("\n--- Results ---")
for name, place in responses.items():
    print(f"{name.title()} would like to visit {place.title()}.")
    
    



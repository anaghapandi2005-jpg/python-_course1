#3
"""names=["rOn","TylER","DANI"]
for name in names:
    normalised=[name.title()]
for name in normalised:
    print(f"Hello {name}")


#4
guests=["John","Alice","Scarlet","Charlie","James"]
guests[1]="Juvin"
guests[3]="Mario"
print(guests)
guests.insert(0,"Jack")
print(guests[0])
guests.insert(2,"Belle")
print(guests[2])
guests.insert(4,"Amrick")
print(guests[4])
for guest in guests:
    guest.pop(0)
    guest.pop(1)
    print(guest)"""
#6
multiples_of_7 = list(range(7, 7001, 7))
total_count = len(multiples_of_7)
first_five = multiples_of_7[:5]
last_five = multiples_of_7[-5:]
total_sum = sum(multiples_of_7)
print("Total count:", total_count)
print("First 5 numbers:", first_five)
print("Last 5 numbers:", last_five)
print("Sum of all numbers:", total_sum)
    
#7
cubes = [x**3 for x in range(1, 51)]
print("All cubes:", cubes)
divisible_cubes = [cube for cube in cubes if cube % 4 == 0 and cube % 5 == 0]
print("Cubes divisible by 4 and 5:", divisible_cubes)

#10
for n in range(1, 31):
    if n % 13 == 0:
        print(f"Stopping at {n} (divisible by 13)")
        break
    if n % 4 == 0:
        continue
    print(n)
    
    
#12
import random
alien_color = random.choice(['green', 'yellow', 'red'])
print("Alien color:", alien_color)

if alien_color == 'green':
    print("You earned 5 points!")
elif alien_color == 'yellow':
    print("You earned 10 points!")
elif alien_color == 'red':
    print("You earned 20 points!")
else:
    print("0 points (unexpected color)")
    
#14
fruits = ['apple', 'banana', 'mango']

user_input = input("Enter your favorite fruits (separated by commas): ")
user_favorites = [fruit.strip().lower() for fruit in user_input.split(',')]
for fruit in user_favorites:
    if fruit in fruits:
        print(f"You love {fruit}! That's one of the available fruits.")
    else:
        print(f"{fruit} is not in our list of fruits.")
#15
current_users = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]
new_users = ["bob", "Eve", "charlie", "Frank", "ALICE"]

current_lower = [user.lower() for user in current_users]

for user in new_users:
    if user.lower() in current_lower:
        print(f"Username '{user}' is already taken.")
    else:
        print(f"Username '{user}' is available.")
#16
for n in range(1, 151):
    if 10 < n % 100 < 14:
        suffix = "th"
    else:
        last_digit = n % 10
        if last_digit == 1:
            suffix = "st"
        elif last_digit == 2:
            suffix = "nd"
        elif last_digit == 3:
            suffix = "rd"
        else:
            suffix = "th"
    
    print(f"{n}{suffix}")
    
#17
numbers = [10, -3, 0, 7, -15, 22, -8, 5, 0, 13, -6, 20, 9, -2, 4, -10, 0, 18, -7, 15]

positive_count = sum(1 for n in numbers if n > 0)
negative_count = sum(1 for n in numbers if n <0)
div_by_5_count = sum(1 for n in numbers if n % 5 == 0)
unique_count = len(set(numbers))
print("List of numbers:", numbers)
print("Positive numbers:", positive_count)
print("Negative numbers:", negative_count)
print("Numbers divisible by 5:", div_by_5_count)
print("Unique numbers:", unique_count)
    
#19
countries = [
    "India", "USA", "Canada", "Australia", "Brazil",
    "Japan", "China", "Germany", "France", "Italy"
]

# slicing
print("First 3 countries:", countries[:3])
print("Last 3 countries:", countries[-3:])
print("Middle 4 countries:", countries[3:7])
print("Every second country:", countries[::2])
print("Reversed list:", countries[::-1])


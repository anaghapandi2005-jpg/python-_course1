"""flag=True
while flag:
    food=input("Enter the food items:")
    if food == "pizza":
        flag=False
    else:
        print(food)
    """

"""flag=True
while flag:
    age=int(input("Enter your age:"))
    if age==0:
        flag=False
    else:
        print(age)"""

"""while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    print("You entered:", num)"""

"""while True:
    name=input("Enter the name(done)")
    if name=="done":
        break
    print(name)
"""
"""while True:
    num=int(input("Enter the number:"))
    if num < 0:
        break
    else:
        print(num)"""

#continue
"""num = 0
while num < 10:
    num += 1
    if num % 2 == 0:     # even number → skip
        continue
    print(num)

"""
"""num=1
while num <30:
    num +=1
    if num%3==0:
        continue
    print(num)"""

i=0
word=input("Enter a word(type quit to stop)")
vowels="aeiouAEIOU"
while i <= len(word):
    if word[i] in vowels:
        i+=1
        continue
    print(word[i])
    i+=1

    



    
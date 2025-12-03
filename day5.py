bill=4000
if bill >=3000:
    print("discount=30%")
    discount=bill*0.3

elif bill >=1500:
    print("discount=15%")
    discount=bill*0.5

else:
    print("no discount")
final_amt= bill-discount
print(final_amt)   

usernames = ['eric', 'willie', 'admin', 'erin', 'ever']
usernames.clear()
if usernames:
  for username in usernames:
    if username == 'admin':
        print("Hello admin, would you like to see a status report?")
    else:
        print(f"Hello {username}, thank you for loggin in again!")
        
else:
    print("we need to find some user")

current_users=["anu","arun","varun","akshay","abay"]
new_users=["Arun","megha","Akshay","ajay","arathi"]
#new_users_lower=[user.lower() for user in new_users] 
current_user_lower=[user.lower() for user in current_users]
for user in new_users:
    if user.lower() in current_user_lower:
        print(f"{user} this name is used")
    else:
        print(f"{user} this name is available")

numbers=list(range(1,10))
for n in numbers:
    if n==1:
        print("1st")
    elif n==2:
        print("2nd")
    elif n==3:
        print("3rd")
    else:
        print(f"{n}th")





"""def process_orders(new_orders,completed_orders):
    while new_orders:
        item=new_orders.pop()
        completed_orders.append(item)
def preview_orders(new_orders):
    print(new_orders)
new_orders = ["burger", "pizza", "pasta"]
completed_orders = []
for 
preview_orders(new_orders)
process_orders(new_orders, completed_orders)"""

def make_pizza(*toppings):
    print("You ordered a pizza with:")
    for top in toppings:
        print("-", top)

make_pizza("mushroom", "corn", "olives")

def make_pizza(size, *toppings):
    print(f"\nMaking a {size}-inch pizza with toppings:")
    for t in toppings:
        print("-", t)

make_pizza(12, "cheese", "corn", "paneer")

def build_profile(**info):
    return info

user = build_profile(name="Rahul", age=20, city="Mumbai")
print(user)

def order_item(item_name, *extras, **details):
    print(f"Item: {item_name}")

    print("Extras:")
    for e in extras:
        print("-", e)

    print("Details:")
    for k, v in details.items():
        print(k, ":", v)

order_item("Burger", "cheese", "fries", size="large", spicy=True)

def order_item(item_name, *extras, **details):
    print(f"Item: {item_name}")

    print("Extras:")
    for e in extras:
        print("-", e)

    print("Details:")
    for k, v in details.items():
        print(k, ":", v)

order_item("Burger", "cheese", "fries", size="large", spicy=True)




    
    



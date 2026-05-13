food = ["Apple", "Milk", "Bread"]

item = input("What item would you like?")

if item.lower() == "apple":
    print("Apples are £0.50")
    price = 0.50
    
elif item.lower() == "milk":
    print("Milk is £1.60")
    price = 1.60

elif item.lower() == "bread":
    print("Bread is £1.10")
    price = 1.10

else:
    print("We do not have this in stock")
    price = 0

amount = int(input("How many?"))

sum = price * amount

print(f"The total cost is £{sum:.2f}")

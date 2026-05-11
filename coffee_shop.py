menu = {
    "Espresso": 50,
    "Latte": 70,
    "Cappuccino": 80,
    "Mocha": 90
}

cart = []
total = 0

print("☕ Welcome to Yassin Coffee Shop ☕")

for coffee, price in menu.items():
    print(f"{coffee}: {price} EGP")

while True:
    choice = input("Enter coffee name (or 'done'): ")

    if choice.lower() == "done":
        break

    if choice in menu:
        cart.append(choice)
        total += menu[choice]
        print(f"{choice} added!")
    else:
        print("Coffee not available.")

print("\n===== RECEIPT =====")

for item in cart:
    print(f"{item}: {menu[item]} EGP")

print(f"\nTotal = {total} EGP")
print("Thank you ☕")
# **1.**
# \<p>Write 'hardware_inventory.py' with a dictionary \`stock\` for a fictional hardware shop holding 6 items
#  (item name as key, units in stock between 5 and 80 as value), and print every item and its units, one per
#  line and lined up with \`\t\`, using a for loop on \`stock.items()\`.\</p>
# **2.**
# \<p>Add a dictionary \`prices\` with the same 6 keys (₹ per unit) to 'hardware_inventory.py', and a 
# while-loop menu with Sale and Exit. For a sale, ask for an item and quantity, check \`if item in stock\`,
#  reduce the stock and print the bill. Print 'Not available' or 'Not enough stock' otherwise. Hint: Update
#  with \`stock[item] = stock[item] - quantity\`. Constraint: Do not use try/except.\</p>
# **3.**
# \<p>Add a Restock option to the menu of 'hardware_inventory.py' that asks for an item and units. If the
#  item exists, add the units to its stock; if not, ask for its price and create the new key in both \`stock\`
#  and \`prices\`. Print the updated units after each restock.\</p>
# **4.**
# \<p>Finish 'hardware_inventory.py' by adding a Report option that prints the items with fewer than 10 units
#  using \`stock.items()\`, the total units using \`stock.values()\`, and all item names in one line using \
# `stock.keys()\`. Run it: sell 5 units of one item, try to sell 500, restock a new 'Door Hinge' with 40 units
#  at ₹35, then show the report. Paste the output as a comment at the end of the file.\</p>

stock = {
    "Hammer": 30,
    "Nails": 8,
    "Screwdriver": 25,
    "Drill": 15,
    "Wrench": 40,
    "Paint": 20
}

prices = {
    "Hammer": 250,
    "Nails": 5,
    "Screwdriver": 150,
    "Drill": 2000,
    "Wrench": 300,
    "Paint": 500
}

print("Item\t\tUnits")
for item, units in stock.items():
    print(item, "\t\t", units)

while True:
    print("\n----- HARDWARE MENU -----")
    print("1. Sale")
    print("2. Restock")
    print("3. Report")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        item = input("Enter item: ")
        quantity = int(input("Enter quantity: "))

        if item in stock:
            if quantity > 0 and quantity <= stock[item]:
                stock[item] = stock[item] - quantity
                bill = quantity * prices[item]
                print("Total Bill: Rs.", bill)
                print("Remaining Stock:", stock[item])
            else:
                print("Not enough stock or invalid quantity")
        else:
            print("Not available")

    elif choice == "2":
        item = input("Enter item: ")
        units = int(input("Enter units: "))

        if units > 0:
            if item in stock:
                stock[item] = stock[item] + units
            else:
                price = int(input("Enter price: "))
                stock[item] = units
                prices[item] = price

            print("Updated Units:", stock[item])
        else:
            print("Invalid units")

    elif choice == "3":
        print("\nItems with less than 10 units:")

        for item, units in stock.items():
            if units < 10:
                print(item, "-", units)

        total = 0
        for units in stock.values():
            total += units

        print("Total Units:", total)
        print("All Items:", ", ".join(stock.keys()))

    elif choice == "4":
        print("Exiting Hardware Inventory")
        break

    else:
        print("Invalid choice")


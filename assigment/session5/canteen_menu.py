#1.<p>Write 'canteen_menu.py' with a list of 8 dish names for a fictional college canteen and use a for loop
#  with a counter variable to print the menu as '1. Veg Sandwich', '2. Masala Dosa' and so on. Hint: Set 
# `count = 0` before the loop and add 1 inside it; join text with `str(count)`. Constraint: Do not use list 
# indexing or `enumerate()`.</p>
#2.<p>Add a second list of 8 prices in ₹ (each between 15 and 120) to 'canteen_menu.py' and use a for loop to
#  add up all the prices and count how many dishes cost more than ₹60, then print both numbers. Hint: Create
#  `total = 0` and `costly_count = 0` before the loop.</p>
#3.<p>Add a for loop with `range()` to 'canteen_menu.py' that prints a weekly offer slip for 6 days, such as 
# 'Day 1: ₹10 off', where the discount starts at ₹10 and rises by ₹5 each day, ending with 'Day 6: ₹35 off'.
#  Hint: `range(1, 7)` gives the numbers 1 to 6.</p>
#4.<p>Finish 'canteen_menu.py' with a for loop over a canteen board name you invent (at least 15 characters,
#  with spaces) that counts the vowels and the spaces, and prints both counts. Run the whole program and 
# paste its output as a comment at the end of the file. Hint: Test each letter with `if letter in "aeiouAEIOU"
# :`.</p>

dishes = [
    "Veg Sandwich",
    "Masala Dosa",
    "Samosa",
    "Veg Burger",
    "Pizza",
    "Pav Bhaji",
    "French Fries",
    "Cold Coffee"
]

count = 0

print("----- COLLEGE CANTEEN MENU -----")

for dish in dishes:
    count = count + 1
    print(str(count) + ". " + dish)


# Question 2 - Price Calculation

prices = [40, 60, 15, 70, 120, 80, 65, 50]

total = 0
costly_count = 0

for price in prices:
    total = total + price

    if price > 60:
        costly_count = costly_count + 1

print("\nTotal Price: ₹" + str(total))
print("Dishes Above ₹60: " + str(costly_count))


# Question 3 - Weekly Offers

print("\n----- WEEKLY OFFERS -----")

for day in range(1, 7):
    discount = 10 + (day - 1) * 5
    print("Day " + str(day) + ": ₹" + str(discount) + " off")


# Question 4 - Count Vowels and Spaces

board_name = "Sunrise College Canteen"

vowels = 0
spaces = 0

for letter in board_name:
    if letter in "aeiouAEIOU":
        vowels = vowels + 1

    if letter == " ":
        spaces = spaces + 1

print("\nBoard Name: " + board_name)
print("Vowels: " + str(vowels))
print("Spaces: " + str(spaces))

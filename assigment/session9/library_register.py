# **1.**
# \<p>Write 'library_register.py' that starts with a list \`shelf\` of 8 fictional book titles and runs a 
# while-loop menu with Show shelf, Issue a book and Exit. Issuing removes the typed title with \`remove()\`,
#  and the program prints a message if the title is not on the shelf. Hint: \`remove()\` fails for a missing
#  item, so check \`if title in shelf:\` first. Constraint: Do not use try/except.\</p>
# **2.**
# \<p>Add an 'Add book' option to 'library_register.py' that asks for a title and a position: typing 0 puts
#  the title at the top of the shelf using \`insert(0, title)\`, and any other number puts it at the end 
# using \`append()\`. Show the shelf after the change.\</p>
# **3.**
# \<p>Add a 'Remove last title' option to 'library_register.py' that uses \`pop()\` to take the last book off
#  the shelf and prints its title, or prints 'Shelf is empty' when there is nothing to remove. Hint: \`pop()
# \` on an empty list gives an error, so check that the list has items first.\</p>
# **4.**
# \<p>Finish 'library_register.py' with a 'Sort shelf' option that first prints the titles from Z to A using
#  \`sorted(shelf, reverse=True)\` without changing the shelf, then rearranges the stored shelf A to Z using
#  \`shelf.sort()\`. Run one session using every option and paste the output as a comment at the end of the 
# file. Hint: \`sort()\` returns None, so never write \`shelf = shelf.sort()\`.\</p>


# library_register.py

shelf = [
    "Magic Forest",
    "Blue Moon",
    "Lost Island",
    "Golden Star",
    "Secret Garden",
    "Dream World",
    "Happy Days",
    "Dark Night"
]

while True:
    print("\n----- LIBRARY MENU -----")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Add book")
    print("4. Remove last title")
    print("5. Sort shelf")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Books:", shelf)

    elif choice == "2":
        title = input("Enter book title: ")

        if title in shelf:
            shelf.remove(title)
            print("Book issued:", title)
        else:
            print("Book not found")

    elif choice == "3":
        title = input("Enter book title: ")
        position = input("Enter position (0 for top): ")

        if position == "0":
            shelf.insert(0, title)
        else:
            shelf.append(title)

        print("Updated shelf:", shelf)

    elif choice == "4":
        if len(shelf) > 0:
            title = shelf.pop()
            print("Removed book:", title)
        else:
            print("Shelf is empty")

    elif choice == "5":
        print("Z to A:", sorted(shelf, reverse=True))
   




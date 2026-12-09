# 1.<p>Write 'password_checker.py' that asks for a password and prints its length with \`len()\`, its first 
# character, its last character using index -1, and the password written backwards using slicing. Test with 
# 'Tops@2026'. Hint: The slice \`text[::-1]\` reverses a string.\</p>
# 2.<p>Extend 'password_checker.py' with a for loop over the password that counts digits, uppercase letters,
#  lowercase letters and special characters (anything else), using \`isdigit()\`, \`isupper()\` and \`islower
# ()\`. For 'Tops@2026' the counts must be 4, 1, 3 and 1. Print all four counts.\</p>
# 3.<p>Add a strength rating to 'password_checker.py' using if-elif-else: 'Strong' if the length is 8 or more
#  and every one of the four counts is at least 1, 'Medium' if the length is 6 or more with at least one digit
#  and one letter, otherwise 'Weak'. Test with 'Tops@2026', 'tops2026' and 'abcde'.\</p>
# 4.<p>Finish 'password_checker.py' by printing a masked version that keeps the first 2 and last 2 characters
#  and replaces the middle with stars, so 'Tops@2026' shows as 'To\*\*\*\*\*26'. Run the program for 
# 'Tops@2026', 'tops2026' and 'abcde', and paste the outputs as a comment at the end of the file. Hint:
#  Repeat a star with \`"\*" \* 5\`; use slices for the first and last 2 characters.\</p>



password = input("Enter password: ")

print("Length:", len(password))
print("First character:", password[0])
print("Last character:", password[-1])
print("Reverse:", password[::-1])

digits = 0
uppercase = 0
lowercase = 0
special = 0

for ch in password:
    if ch.isdigit():
        digits += 1
    elif ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    else:
        special += 1

print("Digits:", digits)
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Special:", special)

if (len(password) >= 8 and digits >= 1
    and uppercase >= 1 and lowercase >= 1
    and special >= 1):
    print("Strength: Strong")
elif len(password) >= 6 and digits >= 1 and (uppercase + lowercase) >= 1:
    print("Strength: Medium")
else:
    print("Strength: Weak")

masked = password[:2] + "*" * (len(password) - 4) + password[-2:]
print("Masked:", masked)
#1.<p>Write 'railway_fare.py' that asks for the journey distance in km and the travel class (SL, 3A or 2A)
#  and prints the fare using one if-elif-else chain: SL at ₹0.80 per km, 3A at ₹2.10 per km and 2A at ₹3.00
#  per km. Print an error message for any other class. Hint: Convert the distance with `float()` before 
# multiplying. Constraint: Do not use loops.</p>
#2.<p>Extend 'railway_fare.py' to ask for the passenger's age and add a nested if inside the SL branch: age
#  60 or above gets 40 percent off, age below 12 gets 50 percent off, everyone else pays the full fare. 3A
#  and 2A have no concession. Print the base fare, the concession amount and the final fare.</p>
#3.<p>Make 'railway_fare.py' reject bad input by printing a clear error message instead of a fare when the 
# distance is zero or negative, the distance is above 3000 km, or the age is below 1 or above 120. Constraint:
#  Use only if/elif/else; do not use try/except.</p>
#4.<p>Finish 'railway_fare.py' so it prints a neat ticket showing class, distance, age, base fare, concession
#  and final fare in ₹. Run it for (SL, 250 km, age 65), (SL, 100 km, age 8), (3A, 400 km, age 35), (2A, -50 
# km, age 30) and (AC, 200 km, age 40), and paste all five outputs as a comment at the end of the file.</p>

distance = float(input("Enter distance in km: "))
travel_class = input("Enter class (SL/3A/2A): ")
age = int(input("Enter passenger age: "))

if distance <= 0:
    print("Error: Distance must be positive.")

elif distance > 3000:
    print("Error: Distance cannot exceed 3000 km.")

elif age < 1 or age > 120:
    print("Error: Age must be between 1 and 120.")

elif travel_class == "SL":
    base_fare = distance * 0.80

    if age >= 60:
        concession = base_fare * 40 / 100
    elif age < 12:
        concession = base_fare * 50 / 100
    else:
        concession = 0

    final_fare = base_fare - concession

    print("\n----- RAILWAY TICKET -----")
    print("Class: SL")
    print("Distance:", distance, "km")
    print("Age:", age)
    print("Base Fare: ₹", base_fare)
    print("Concession: ₹", concession)
    print("Final Fare: ₹", final_fare)

elif travel_class == "3A":
    base_fare = distance * 2.10
    concession = 0
    final_fare = base_fare

    print("\n----- RAILWAY TICKET -----")
    print("Class: 3A")
    print("Distance:", distance, "km")
    print("Age:", age)
    print("Base Fare: ₹", base_fare)
    print("Concession: ₹", concession)
    print("Final Fare: ₹", final_fare)

elif travel_class == "2A":
    base_fare = distance * 3.00
    concession = 0
    final_fare = base_fare

    print("\n----- RAILWAY TICKET -----")
    print("Class: 2A")
    print("Distance:", distance, "km")
    print("Age:", age)
    print("Base Fare: ₹", base_fare)
    print("Concession: ₹", concession)
    print("Final Fare: ₹", final_fare)

else:
    print("Error: Invalid travel class.")
















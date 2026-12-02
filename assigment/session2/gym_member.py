#QUESTION-1 <p>Write 'gym_member.py' that creates at least 6 variables for one fictional gym member, including
#  a str, an int, a float and a bool value (for example name, age, monthly_fee, plan_months, city, is_active),
#  and prints each as a label followed by its value. Constraint: Assign all values in the code; do not use 
# `input()`.</p>

#QUESTION-2 <p>Extend 'gym_member.py' to calculate `total_fee` (monthly fee times plan months), add a one-time 
# `registration_fee` of ₹500, and store the result in `amount_payable`, then print all three. Use a monthly
#  fee of ₹1200 and a 6-month plan, so the amount payable is ₹7700. Hint: Write numbers without commas in 
# code, for example 1200.</p>


name = "Kiran"
age = 22
monthly_fee = 1200.0
plan_months = 6
city = "Surat"
is_active = True

print("Name:", name)
print("Age:", age)
print("Monthly Fee:", monthly_fee)
print("Plan Months:", plan_months)
print("City:", city)
print("Active Member:", is_active)

total_fee = monthly_fee * plan_months
registration_fee = 500
amount_payable = total_fee + registration_fee

print("Total Fee:", total_fee)
print("Registration Fee:", registration_fee)
print("Amount Payable:", amount_payable)

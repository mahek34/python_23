#QUESTION-4 <p>Write 'type_id_check.py' that stores a fee (int), a rate (float), a gym name (str), an open 
# flag (bool), a list of 3 workouts and a dictionary with a trainer's name and age, then prints the `type()`
# of each with a label. Then set `fee_copy = fee`, print `id(fee)` and `id(fee_copy)`, change `fee_copy` to
# a new value and print both ids again.</p>


fee = 1200
rate = 5.5
gym_name = "Fitness Gym"
is_open = True

workouts = ["Yoga", "Cardio", "Zumba"]

trainer = {
    "name": "Rahul",
    "age": 28
}

print("Fee Type:", type(fee))
print("Rate Type:", type(rate))
print("Gym Name Type:", type(gym_name))
print("Open Type:", type(is_open))
print("Workouts Type:", type(workouts))
print("Trainer Type:", type(trainer))

fee_copy = fee

print("Original Fee ID:", id(fee))
print("Copied Fee ID:", id(fee_copy))

fee_copy = 1500

print("New Original Fee ID:", id(fee))
print("New Copied Fee ID:", id(fee_copy))

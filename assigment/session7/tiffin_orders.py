# 1.<p>Write 'tiffin_orders.py' that uses `while True` to keep taking orders for a fictional tiffin service 
# (customer name, then number of tiffins) and uses `break` to stop when the customer name is typed as 'stop'
# . Print the total tiffins ordered at the end. Hint: Check for 'stop' straight after the name is typed,
#  before asking for the number of tiffins.</p>
# 2.<p>Extend 'tiffin_orders.py' to ask for a plan number for each order: 1 Regular ₹60, 2 Jain ₹70, 3 Special
#  ₹90. If the plan number is anything else, print an error and use `continue` so the order is not counted or
#  billed. Keep a running bill and print it at the end.</p>
# 3.<p>Add a kitchen capacity limit of 20 tiffins to 'tiffin_orders.py': as soon as the running total of 
# tiffins reaches or goes above 20, print 'Kitchen full' and leave the loop with `break`. Test with three
#  orders of 8, 7 and 9 tiffins on plan 1.</p>
# 4.<p>Finish 'tiffin_orders.py' by adding a bulk-discount branch `if tiffins >= 10:` whose body is only 
# `pass` with the comment '# bulk discount to be added later'. Then run it with Asha (plan 1, 3 tiffins),
#  Ravi (plan 9), Mehul (plan 2, 12 tiffins) and 'stop', and paste the output as a comment at the end of
#  the file.</p>


# Question 1, 2, 3 and 4

total_tiffins = 0
total_bill = 0

while True:
    customer = input("Enter customer name (stop to exit): ")

    if customer == "stop":
        break

    tiffins = int(input("Enter number of tiffins: "))

    print("1. Regular - Rs.60")
    print("2. Jain - Rs.70")
    print("3. Special - Rs.90")

    plan = int(input("Enter plan number: "))

    if plan == 1:
        price = 60
    elif plan == 2:
        price = 70
    elif plan == 3:
        price = 90
    else:
        print("Invalid plan number")
        continue

    if tiffins >= 10:
        pass  # bulk discount to be added later

    amount = tiffins * price

    total_tiffins = total_tiffins + tiffins
    total_bill = total_bill + amount

    print("Order Amount: Rs.", amount)

    if total_tiffins >= 20:
        print("Kitchen full")
        break

print("\nTotal Tiffins:", total_tiffins)
print("Total Bill: Rs.", total_bill)
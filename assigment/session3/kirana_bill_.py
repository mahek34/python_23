#QUESTION-1 <p>Write 'kirana_bill.py' that asks for a customer name, an item name, the quantity bought and the price per
#unit, and prints one line with the customer, item and quantity. Store the quantity using `int()` and the price
#using `float()`. Hint: `input()` always returns text, so convert before doing any arithmetic. Constraint: Do
#not use if/else; it is not taught yet.<P>

#QUESTION-2 <p>Extend 'kirana_bill.py' to calculate the item amount (quantity times price), GST at a fixed 5 percent,
# and the final total, and print each on its own line, for example 'GST (5%): ₹9.1', joining text and numbers
# with `str()` and the + sign. Test with 4 units at ₹45.50. Hint: Calculate GST as `amount * 5 / 100`.</p>

#QUESTION-3 <p>Format the bill in 'kirana_bill.py' using escape characters: print your made-up shop name
# inside double quotes using `\"`, put a blank line between the customer details and the amounts using `\n`,
# and line up every label and amount using `\t`. Constraint: Use only print() with escape characters; do not
# use f-strings or `format()`.</p>

#QUESTON-4 <p>Finish 'kirana_bill.py' by printing the final total again as whole rupees, converted with `int()`.
#Then run it for 4 units at ₹45.50 and for 2 units at ₹150, and paste both bills as a comment at the end of
#the file. Hint: `int(191.1)` gives 191; it cuts the decimal part and does not round.</p>

customer = input("Enter customer name: ")
item = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))

# Bill Calculation
amount = quantity * price
gst = amount * 5 / 100
total = amount + gst

# Print Bill
print("\n\" kirana store\"")
print("---------------------------")
print("Customer:\t" + customer)
print("Item:\t\t" + item)
print("Quantity:\t" + str(quantity))
print("Price:\t\t₹" + str(price))

print("\n----- BILL DETAILS -----")
print("Amount:\t\t₹" + str(amount))
print("GST (5%):\t₹" + str(gst))
print("Final Total:\t₹" + str(total))
print("Whole Rupees:\t₹" + str(int(total)))
print("---------------------------")

# number = 372
# temp = number
# sum = 0
# while number!=0:
#     rem = number%10
#     sum+=(pow(rem,3))
#     number=number//10

# if sum==temp:
#     print("arestrong")
# else:
#     print("not arestrong")


# Find all 3 digit Armstrong numbers

for num in range(100, 1000):
    temp = num
    total = 0

    while temp > 0:
        digit = temp % 10
        total = total + digit ** 3
        temp = temp // 10

    if total == num:
        print(num)
